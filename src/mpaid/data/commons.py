"""Recent phone photos from Wikimedia Commons: candidates, filters and a fixed selection.

Decided on 2026-12-09 (``docs/datasets/download-plan.md``): about 1,500 camera originals from phones
of 2023-26, with per-file licenses CC0, CC BY or CC BY-SA. A file is kept only when

- it is a JPEG at least 1,500 px on its short side, taken in 2023 or later;
- its EXIF ``Make`` and ``Model`` are those of a phone of its category's brand, released 2023-26;
- its EXIF ``Software`` tag is the phone's own firmware (iOS version, Pixel ``HDR+``, Samsung
  firmware build), so no desktop editor or app wrote it last;
- its license is CC0, CC BY or CC BY-SA, and it names an author;
- none of its categories suggests AI generation, AI editing or people as the subject.

Files are visited in a seeded shuffle of each brand's categories, and at most ``per_user`` files of
one uploader are kept, so that no photographer dominates. Commons changes every day, so the rule
is not a pin: the list it wrote (``scripts/sources/commons-phone-photos.tsv``, with each file's
SHA-1, author and license) is. The API is asked at most once a second, through the project's
downloader User-Agent.
"""

from __future__ import annotations

import html
import random
import re
import time
import urllib.error
import urllib.parse
from collections.abc import Callable, Iterable, Iterator, Mapping
from dataclasses import dataclass
from typing import Final, cast

from mpaid.data import download as dl

API: Final = "https://commons.wikimedia.org/w/api.php"
MIN_SHORT_SIDE: Final = 1500
MIN_YEAR: Final = 2023

# Categories "Taken with <phone>" of phones released 2023-26, by brand.
# fmt: off
CATEGORIES: Final[dict[str, tuple[str, ...]]] = {
    "apple": tuple(
        f"Taken with iPhone {m}"
        for m in (
            "15", "15 Plus", "15 Pro", "15 Pro Max", "15 Pro Max (main camera)",
            "16", "16 Plus", "16 Pro", "16 Pro Max", "16e",
            "17", "17 Pro", "17 Pro Max", "17e", "Air", "18 Pro", "18 Pro Max",
        )
    ),
    "google": tuple(
        f"Taken with Google Pixel {m}"
        for m in (
            "8", "8 Pro", "8a", "9", "9 Pro", "9 Pro XL", "9 Pro Fold", "9a",
            "10", "10 Pro", "10 Pro XL", "10 Pro Fold", "10a",
        )
    ),
    "samsung": tuple(
        f"Taken with Samsung Galaxy {m}"
        for m in (
            "S23", "S23+", "S23 FE", "S23 Ultra", "S24", "S24+", "S24 FE", "S24 Ultra",
            "S24 Ultra in France", "S25", "S25+", "S25 Edge", "S25 FE", "S25 Ultra",
            "S26", "S26+", "S26 Ultra", "Z Flip5", "Z Flip6", "Z Flip7", "Z Flip7 FE",
            "Z Fold5", "Z Fold6", "Z Fold7",
        )
    ),
}
# fmt: on

# EXIF Make and Model of those phones.
MAKES: Final = {"apple": "Apple", "google": "Google", "samsung": "samsung"}
MODELS: Final = {
    "apple": re.compile(r"iPhone (1[5-8]( Plus| Pro| Pro Max|e)?|Air)"),
    "google": re.compile(r"Pixel (8|9|10)( Pro| Pro XL| Pro Fold|a)?"),
    "samsung": re.compile(
        r"Galaxy (S2[3-6](\+| FE| Ultra| Edge)?|Z (Flip|Fold)[5-7]( FE)?)"
        r"|SM-(S9[0-4]\d|F7[0-7]\d|F9[4-7]\d)[A-Z0-9]*"
    ),
}
# The phone's own firmware in EXIF Software: an iOS version, Pixel HDR+, a Samsung build.
FIRMWARE: Final = {
    "apple": re.compile(r"\d{2}(\.\d+){0,2}"),
    "google": re.compile(r"HDR\+ \d[\w.]*"),
    "samsung": re.compile(r"[SF]\d{3}[A-Z0-9]{6,}"),
}
LICENSES: Final = re.compile(r"CC0( 1\.0)?|CC BY(-SA)? [1-4]\.0")
# Categories that suggest AI generation or editing, or people as the subject.
EXCLUDED_CATEGORY: Final = re.compile(
    r"\bAI\b|artificial intelligence|generative|generated|upscal|retouch|manipulat|"
    r"\bportraits?\b|selfies?|\bpeople\b|\bpersons?\b|\bwomen\b|\bmen\b|\bgirls?\b|\bboys?\b|"
    r"children|\bkids?\b|crowds?|weddings?|famil(y|ies)|\bfaces?\b|nude|nudity",
    re.IGNORECASE,
)

Getter = Callable[[str], object]


@dataclass(frozen=True)
class Photo:
    """A kept file, with what its attribution and the download need."""

    title: str
    url: str
    size: int
    sha1: str
    brand: str
    model: str
    software: str
    taken: str
    license: str
    license_url: str
    author: str
    user: str

    @property
    def path(self) -> str:
        return f"{self.brand}/{self.sha1}.jpg"

    def row(self) -> str:
        cells = [
            self.path,
            self.url,
            str(self.size),
            self.sha1,
            self.model,
            self.taken,
            self.license,
            self.license_url,
            self.author,
            self.title,
        ]
        return "\t".join(_one_line(c) for c in cells)


COLUMNS: Final = (
    "path",
    "url",
    "size",
    "sha1",
    "model",
    "taken",
    "license",
    "license_url",
    "author",
    "title",
)


def _one_line(text: str) -> str:
    return " ".join(text.replace("\t", " ").split())


def plain_text(markup: str) -> str:
    """The text of an HTML fragment (Commons ``Artist`` fields are often links)."""
    return _one_line(html.unescape(re.sub(r"<[^>]+>", " ", markup)))


def check(page: Mapping[str, object], brand: str) -> Photo | str:
    """The kept file, or why it is left out."""
    infos = cast(list[dict[str, object]], page.get("imageinfo") or [])
    if not infos:
        return "no image info"
    info = infos[0]
    if info.get("mime") != "image/jpeg":
        return "not a JPEG"
    width, height = cast(int, info.get("width") or 0), cast(int, info.get("height") or 0)
    if min(width, height) < MIN_SHORT_SIDE:
        return "too small"
    exif = {
        cast(str, m["name"]): str(m["value"]).strip()
        for m in cast(list[dict[str, object]], info.get("metadata") or [])
        if not isinstance(m.get("value"), list)
    }
    if exif.get("Make", "").strip() != MAKES[brand]:
        return "other make"
    model = exif.get("Model", "")
    if not MODELS[brand].fullmatch(model):
        return "other model"
    software = exif.get("Software", "")
    if not FIRMWARE[brand].fullmatch(software):
        return "edited or no firmware tag"
    taken = exif.get("DateTimeOriginal", "")
    if not re.match(r"20\d\d", taken) or int(taken[:4]) < MIN_YEAR:
        return "no date or before 2023"
    meta = cast(dict[str, dict[str, object]], info.get("extmetadata") or {})
    license_name = str(meta.get("LicenseShortName", {}).get("value", "")).strip()
    if not LICENSES.fullmatch(license_name):
        return "other license"
    author = plain_text(str(meta.get("Artist", {}).get("value", "")))
    if not author:
        return "no author"
    categories = [
        cast(str, c["title"]) for c in cast(list[dict[str, object]], page.get("categories") or [])
    ]
    if any(EXCLUDED_CATEGORY.search(c.removeprefix("Category:")) for c in categories):
        return "excluded category"
    return Photo(
        title=cast(str, page["title"]),
        url=cast(str, info["url"]).split("?", 1)[0],  # drop the utm_ tracking parameters
        size=cast(int, info["size"]),
        sha1=cast(str, info["sha1"]),
        brand=brand,
        model=model,
        software=software,
        taken=taken,
        license=license_name,
        license_url=str(meta.get("LicenseUrl", {}).get("value", "")).strip(),
        author=author,
        user=cast(str, info.get("user") or ""),
    )


class Api:
    """The Commons API, at most one request a second, waiting when it says it is busy."""

    def __init__(self, getter: Getter = dl.get_json, *, interval: float = 1.0) -> None:
        self._get = getter
        self._interval = interval
        self._last = 0.0

    def __call__(self, **params: str) -> dict[str, object]:
        params = {**params, "format": "json", "formatversion": "2", "maxlag": "5"}
        url = f"{API}?{urllib.parse.urlencode(params)}"
        for attempt in range(8):
            time.sleep(max(0.0, self._interval - (time.monotonic() - self._last)))
            self._last = time.monotonic()
            try:
                reply = cast(dict[str, object], self._get(url))
            except urllib.error.HTTPError as exc:
                if exc.code not in (429, 503):
                    raise
                headers = cast("Mapping[str, str] | None", exc.headers)
                after = (headers.get("Retry-After") or "") if headers is not None else ""
                time.sleep(min(600.0, float(after) if after.isdigit() else 10.0 * 2**attempt))
                continue
            error = cast(dict[str, object], reply.get("error") or {})
            if error.get("code") == "maxlag":
                time.sleep(10.0)
                continue
            if error:
                raise dl.DownloadError(f"Commons API: {error.get('info', error)}")
            return reply
        raise dl.DownloadError("Commons API: still busy after 8 tries")

    def _continued(self, **params: str) -> Iterator[dict[str, object]]:
        more: dict[str, str] = {}
        while True:
            reply = self(**params, **more)
            yield reply
            if "continue" not in reply:
                return
            more = {k: str(v) for k, v in cast(dict[str, object], reply["continue"]).items()}

    def category_files(self, category: str) -> list[str]:
        """Titles of the files directly in a category."""
        titles: list[str] = []
        for reply in self._continued(
            action="query",
            list="categorymembers",
            cmtitle=f"Category:{category}",
            cmtype="file",
            cmlimit="500",
        ):
            members = cast(dict[str, list[dict[str, object]]], reply["query"])["categorymembers"]
            titles += [cast(str, m["title"]) for m in members]
        return titles

    def pages(self, titles: Iterable[str]) -> list[dict[str, object]]:
        """Image info, EXIF, license fields and categories of up to 50 files."""
        merged: dict[str, dict[str, object]] = {}
        for reply in self._continued(
            action="query",
            titles="|".join(titles),
            prop="imageinfo|categories",
            iiprop="url|size|mime|sha1|metadata|extmetadata|user",
            iiextmetadatafilter="Artist|LicenseShortName|LicenseUrl",
            cllimit="max",
        ):
            for page in cast(dict[str, list[dict[str, object]]], reply["query"])["pages"]:
                title = cast(str, page["title"])
                seen = merged.setdefault(title, {})
                for key, value in page.items():
                    if key == "categories":
                        old = cast(list[object], seen.get("categories", []))
                        seen["categories"] = old + cast(list[object], value)
                    elif key not in seen:
                        seen[key] = value
        return list(merged.values())


def select(
    api: Api,
    *,
    per_brand: int = 500,
    per_user: int = 10,
    seed: int = 0,
    log: Callable[[str], None] = print,
) -> list[Photo]:
    """A fixed selection: ``per_brand`` kept files of each brand, in seeded random order."""
    rng = random.Random(seed)  # noqa: S311 - a reproducible sample, not a secret
    kept: list[Photo] = []
    for brand, categories in CATEGORIES.items():
        titles = sorted({t for c in categories for t in api.category_files(c)})
        rng.shuffle(titles)
        log(f"  {brand}: {len(titles)} files in {len(categories)} categories")
        users: dict[str, int] = {}
        reasons: dict[str, int] = {}
        chosen: list[Photo] = []
        for start in range(0, len(titles), 50):
            batch = titles[start : start + 50]
            order = {t: i for i, t in enumerate(batch)}
            pages = sorted(api.pages(batch), key=lambda p: order.get(cast(str, p["title"]), 50))
            for page in pages:
                result = check(page, brand)
                if isinstance(result, str):
                    reasons[result] = reasons.get(result, 0) + 1
                elif users.get(result.user, 0) >= per_user:
                    reasons["uploader cap"] = reasons.get("uploader cap", 0) + 1
                elif len(chosen) < per_brand:
                    users[result.user] = users.get(result.user, 0) + 1
                    chosen.append(result)
            if len(chosen) >= per_brand:
                break
        log(f"  {brand}: kept {len(chosen)} from {len(users)} uploaders; left out {reasons}")
        kept += chosen
    return kept
