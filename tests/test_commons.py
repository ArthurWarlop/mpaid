"""Tests for mpaid.data.commons, on hand-made API replies (no network)."""

from __future__ import annotations

import urllib.error
import urllib.parse
from email.message import Message

import pytest

from mpaid.data import commons as cm
from mpaid.data import download as dl


def _page(
    *,
    title: str = "File:Street.jpg",
    mime: str = "image/jpeg",
    size: tuple[int, int] = (4032, 3024),
    make: str = "Apple",
    model: str = "iPhone 16 Pro",
    software: str = "18.1.1",
    taken: str = "2025:07:03 18:30:38",
    license_name: str = "CC BY-SA 4.0",
    artist: str = '<a href="//commons.wikimedia.org/wiki/User:Someone">Some&nbsp;One</a>',
    categories: tuple[str, ...] = ("Category:Streets in Warsaw",),
    user: str = "Someone",
) -> dict[str, object]:
    exif: list[dict[str, object]] = [
        {"name": "Make", "value": make},
        {"name": "Model", "value": model},
        {"name": "Software", "value": software},
        {"name": "DateTimeOriginal", "value": taken},
        {"name": "MakerNote", "value": [{"name": "x", "value": 1}]},
    ]
    return {
        "title": title,
        "categories": [{"ns": 14, "title": c} for c in categories],
        "imageinfo": [
            {
                "mime": mime,
                "width": size[0],
                "height": size[1],
                "size": 1234,
                "sha1": "ab" * 20,
                "url": "https://upload.wikimedia.org/wikipedia/commons/a/ab/Street.jpg?utm_source=x",
                "user": user,
                "metadata": exif,
                "extmetadata": {
                    "LicenseShortName": {"value": license_name},
                    "LicenseUrl": {"value": "https://creativecommons.org/licenses/by-sa/4.0"},
                    "Artist": {"value": artist},
                },
            }
        ],
    }


def test_a_camera_original_is_kept_with_its_attribution() -> None:
    photo = cm.check(_page(), "apple")
    assert isinstance(photo, cm.Photo)
    assert photo.author == "Some One"
    assert photo.path == f"apple/{'ab' * 20}.jpg"
    assert photo.url == "https://upload.wikimedia.org/wikipedia/commons/a/ab/Street.jpg"
    cells = photo.row().split("\t")
    assert len(cells) == len(cm.COLUMNS)
    assert cells[cm.COLUMNS.index("license")] == "CC BY-SA 4.0"


@pytest.mark.parametrize(
    ("change", "reason"),
    [
        ({"mime": "image/png"}, "not a JPEG"),
        ({"size": (1200, 900)}, "too small"),
        ({"make": "Canon"}, "other make"),
        ({"model": "iPhone 12 Pro"}, "other model"),
        ({"software": "Adobe Photoshop Lightroom Classic 13.0 (Windows)"}, "edited"),
        ({"software": ""}, "no firmware tag"),
        ({"taken": "2022:12:31 10:00:00"}, "before 2023"),
        ({"license_name": "CC BY-NC 4.0"}, "other license"),
        ({"license_name": "Public domain"}, "other license"),
        ({"artist": ""}, "no author"),
        ({"categories": ("Category:AI-generated photographs",)}, "excluded category"),
        ({"categories": ("Category:Unidentified men",)}, "excluded category"),
        ({"categories": ("Category:Selfies in 2025",)}, "excluded category"),
    ],
)
def test_files_outside_the_rule_are_left_out(change: dict[str, object], reason: str) -> None:
    result = cm.check(_page(**change), "apple")  # type: ignore[arg-type]
    assert isinstance(result, str)
    assert reason in result


@pytest.mark.parametrize(
    ("brand", "make", "model", "software"),
    [
        ("google", "Google", "Pixel 10 Pro", "HDR+ 1.0.936816820zd"),
        ("google", "Google", "Pixel 8a", "HDR+ 1.0.641377693zd"),
        ("samsung", "samsung", "Galaxy S24 Ultra", "S928BXXS3AXF"),
        ("samsung", "samsung", "Galaxy Z Flip6", "F741USQS2AXK"),
        ("apple", "Apple", "iPhone Air", "26.0.1"),
    ],
)
def test_each_brand_firmware_is_recognised(
    brand: str, make: str, model: str, software: str
) -> None:
    page = _page(make=make, model=model, software=software)
    assert isinstance(cm.check(page, brand), cm.Photo)


def test_the_api_waits_and_retries_when_busy(monkeypatch: pytest.MonkeyPatch) -> None:
    sleeps: list[float] = []
    monkeypatch.setattr(cm.time, "sleep", sleeps.append)
    calls: list[str] = []

    def getter(url: str) -> object:
        calls.append(url)
        if len(calls) == 1:
            headers = Message()
            headers["Retry-After"] = "7"
            raise urllib.error.HTTPError(url, 429, "busy", headers, None)
        if len(calls) == 2:
            return {"error": {"code": "maxlag", "info": "lagged"}}
        return {"query": {}}

    assert cm.Api(getter, interval=0.0)(action="query") == {"query": {}}
    assert len(calls) == 3
    assert 7.0 in sleeps
    assert 10.0 in sleeps
    params = urllib.parse.parse_qs(urllib.parse.urlsplit(calls[0]).query)
    assert params["maxlag"] == ["5"]
    assert params["format"] == ["json"]


def test_an_api_error_is_raised() -> None:
    api = cm.Api(lambda _url: {"error": {"code": "badvalue", "info": "nope"}}, interval=0.0)
    with pytest.raises(dl.DownloadError, match="nope"):
        api(action="query")


def test_pages_merge_categories_across_continuations() -> None:
    replies = [
        {
            "continue": {"clcontinue": "1|B", "continue": "||"},
            "query": {"pages": [{"title": "File:A.jpg", "categories": [{"title": "Category:X"}]}]},
        },
        {"query": {"pages": [{"title": "File:A.jpg", "categories": [{"title": "Category:Y"}]}]}},
    ]
    seen: list[str] = []

    def getter(url: str) -> object:
        seen.append(url)
        return replies[len(seen) - 1]

    pages = cm.Api(getter, interval=0.0).pages(["File:A.jpg"])
    assert [c["title"] for c in pages[0]["categories"]] == ["Category:X", "Category:Y"]  # type: ignore[index, union-attr]
    assert "clcontinue=1%7CB" in seen[1]


def test_select_caps_each_uploader_and_keeps_the_shuffled_order() -> None:
    titles = [f"File:{i}.jpg" for i in range(6)]

    class FakeApi(cm.Api):
        def __init__(self) -> None:
            super().__init__(lambda _url: {}, interval=0.0)

        def category_files(self, category: str) -> list[str]:
            return titles if category.startswith("Taken with iPhone 15") else []

        def pages(self, titles: object) -> list[dict[str, object]]:
            names = list(titles)  # type: ignore[call-overload]
            return [_page(title=t, user="A" if t < "File:3" else "B") for t in reversed(names)]

    kept = cm.select(FakeApi(), per_brand=3, per_user=2, log=lambda _m: None)
    assert len(kept) == 3
    assert sorted(p.user for p in kept) == ["A", "A", "B"]
