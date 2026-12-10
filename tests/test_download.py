"""Tests for mpaid.data.download, against an in-memory fake server (no network)."""

from __future__ import annotations

import hashlib
import io
import json
import urllib.error
import urllib.request
import zipfile
from email.message import Message
from pathlib import Path

import pytest

from mpaid.data import download as dl


class _Response(io.BytesIO):
    def __init__(self, body: bytes, status: int, headers: dict[str, str]) -> None:
        super().__init__(body)
        self.status = status
        self.headers = headers


class FakeServer:
    """Serves byte strings by URL and honours ``Range: bytes=a-b``."""

    def __init__(self, files: dict[str, bytes], *, ranges: bool = True) -> None:
        self.files = files
        self.ranges = ranges
        self.requests: list[tuple[str, str | None]] = []
        self.fail_after: dict[str, int] = {}  # url -> bytes served before the connection "drops"

    def __call__(self, request: urllib.request.Request, timeout: float) -> io.BufferedIOBase:
        url = request.full_url
        rng = request.get_header("Range")
        self.requests.append((url, rng))
        if url not in self.files:
            raise urllib.error.HTTPError(url, 404, "not found", Message(), None)
        body = self.files[url]
        if rng and self.ranges:
            start_s, end_s = rng.removeprefix("bytes=").split("-")
            start = int(start_s)
            end = int(end_s) if end_s else len(body) - 1
            if start >= len(body):
                raise urllib.error.HTTPError(url, 416, "range", Message(), None)
            chunk = body[start : end + 1]
            headers = {"Content-Range": f"bytes {start}-{start + len(chunk) - 1}/{len(body)}"}
            return _Response(chunk, 206, headers)
        if url in self.fail_after:
            cut = self.fail_after.pop(url)
            return _Truncated(body[:cut])
        return _Response(body, 200, {})


class _Truncated(_Response):
    def __init__(self, body: bytes) -> None:
        super().__init__(body, 200, {})
        self._sent = False

    def read(self, size: int | None = -1) -> bytes:
        if self._sent:
            raise ConnectionResetError("dropped")
        self._sent = True
        return super().read()


URL = "https://example.org/data/file.bin"
BODY = bytes(range(256)) * 1000


def _item(**kw: object) -> dl.RemoteFile:
    args: dict[str, object] = {"url": URL, "path": "sub/file.bin", "size": len(BODY)}
    args.update(kw)
    return dl.RemoteFile(**args)  # type: ignore[arg-type]


@pytest.fixture(autouse=True)
def _no_sleep(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(dl.time, "sleep", lambda _s: None)


def test_fetch_writes_the_file_and_returns_its_sha256(tmp_path: Path) -> None:
    server = FakeServer({URL: BODY})
    sha = dl.fetch(_item(sha256=hashlib.sha256(BODY).hexdigest()), tmp_path, opener=server)
    assert (tmp_path / "sub/file.bin").read_bytes() == BODY
    assert sha == hashlib.sha256(BODY).hexdigest()
    assert not (tmp_path / "sub/file.bin.part").exists()


def test_fetch_resumes_a_partial_file_with_a_range_request(tmp_path: Path) -> None:
    part = tmp_path / "sub/file.bin.part"
    part.parent.mkdir(parents=True)
    part.write_bytes(BODY[:1000])
    server = FakeServer({URL: BODY})
    dl.fetch(_item(), tmp_path, opener=server)
    assert server.requests == [(URL, "bytes=1000-")]
    assert (tmp_path / "sub/file.bin").read_bytes() == BODY


def test_fetch_restarts_when_the_server_ignores_ranges(tmp_path: Path) -> None:
    part = tmp_path / "sub/file.bin.part"
    part.parent.mkdir(parents=True)
    part.write_bytes(b"x" * 1000)
    dl.fetch(_item(), tmp_path, opener=FakeServer({URL: BODY}, ranges=False))
    assert (tmp_path / "sub/file.bin").read_bytes() == BODY


def test_fetch_retries_after_a_dropped_connection(tmp_path: Path) -> None:
    server = FakeServer({URL: BODY})
    server.fail_after[URL] = 5000
    dl.fetch(_item(), tmp_path, opener=server)
    assert (tmp_path / "sub/file.bin").read_bytes() == BODY


def test_fetch_rejects_a_checksum_mismatch_and_deletes_the_partial_data(tmp_path: Path) -> None:
    with pytest.raises(dl.DownloadError, match="SHA-256"):
        dl.fetch(_item(sha256="0" * 64), tmp_path, opener=FakeServer({URL: BODY}))
    assert not (tmp_path / "sub/file.bin").exists()
    assert not (tmp_path / "sub/file.bin.part").exists()


def test_fetch_checks_the_published_md5(tmp_path: Path) -> None:
    good = hashlib.md5(BODY, usedforsecurity=False).hexdigest()
    dl.fetch(_item(md5=good), tmp_path, opener=FakeServer({URL: BODY}))
    with pytest.raises(dl.DownloadError, match="MD5"):
        dl.fetch(_item(path="other.bin", md5="0" * 32), tmp_path, opener=FakeServer({URL: BODY}))


def test_fetch_checks_the_published_sha1(tmp_path: Path) -> None:
    good = hashlib.sha1(BODY, usedforsecurity=False).hexdigest()
    dl.fetch(_item(sha1=good), tmp_path, opener=FakeServer({URL: BODY}))
    with pytest.raises(dl.DownloadError, match="SHA-1"):
        dl.fetch(_item(path="other.bin", sha1="0" * 40), tmp_path, opener=FakeServer({URL: BODY}))


def test_fetch_rejects_a_wrong_size(tmp_path: Path) -> None:
    with pytest.raises(dl.DownloadError, match="bytes"):
        dl.fetch(_item(size=len(BODY) + 1), tmp_path, opener=FakeServer({URL: BODY}))


def test_a_missing_file_fails_without_retrying(tmp_path: Path) -> None:
    server = FakeServer({})
    with pytest.raises(dl.DownloadError, match="404"):
        dl.fetch(_item(), tmp_path, opener=server)
    assert len(server.requests) == 1


def test_remote_files_must_be_https_and_stay_inside_the_dataset() -> None:
    with pytest.raises(ValueError, match="https"):
        dl.RemoteFile(url="http://example.org/x", path="x")
    assert dl.RemoteFile(url="http://example.org/x", path="x", plain_http=True).plain_http
    with pytest.raises(ValueError, match="relative"):
        dl.RemoteFile(url=URL, path="../escape")
    with pytest.raises(ValueError, match="relative"):
        dl.RemoteFile(url=URL, path="/etc/passwd")


def test_fetch_all_records_checksums_and_skips_verified_files(tmp_path: Path) -> None:
    files = {f"https://example.org/{i}.bin": bytes([i]) * 100 for i in range(5)}
    items = [dl.RemoteFile(url=u, path=f"{i}.bin", size=100) for i, u in enumerate(files)]
    server = FakeServer(files)
    sums = dl.fetch_all(items, tmp_path, workers=3, opener=server, log=lambda _m: None)
    assert sums == {f"{i}.bin": hashlib.sha256(bytes([i]) * 100).hexdigest() for i in range(5)}
    server.requests.clear()
    dl.fetch_all(items, tmp_path, workers=3, opener=server, log=lambda _m: None)
    assert server.requests == []
    out = dl.Checksums(tmp_path).write_sums(sums)
    assert out.read_text().splitlines()[0] == f"{sums['0.bin']}  0.bin"


def test_hf_files_lists_lfs_checksums_and_follows_pages() -> None:
    base = "https://huggingface.co/api/datasets/org/set/tree/abc123/data?recursive=true"
    page2 = "https://huggingface.co/api/datasets/org/set/tree/abc123/data?recursive=true&cursor=x"
    first = [
        {"type": "directory", "path": "data/sub"},
        {"type": "file", "path": "data/a.zip", "size": 10, "lfs": {"oid": "f" * 64}},
    ]
    second = [{"type": "file", "path": "data/sub/b c.csv", "size": 3}]

    def opener(request: urllib.request.Request, timeout: float) -> io.BufferedIOBase:
        if request.full_url == base:
            return _Response(json.dumps(first).encode(), 200, {"Link": f'<{page2}>; rel="next"'})
        assert request.full_url == page2
        return _Response(json.dumps(second).encode(), 200, {})

    files = list(dl.hf_files("org/set", "abc123", "data", opener=opener))
    assert [f.path for f in files] == ["data/a.zip", "data/sub/b c.csv"]
    assert files[0].sha256 == "f" * 64
    assert (
        files[1].url == "https://huggingface.co/datasets/org/set/resolve/abc123/data/sub/b%20c.csv"
    )


def test_members_of_a_remote_zip_are_read_by_range(tmp_path: Path) -> None:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr("scene/a.jpg", b"A" * 5000)
        archive.writestr("scene/b.jpg", b"B" * 7000)
    url = "https://example.org/scene.zip"
    server = FakeServer({url: buffer.getvalue()})
    with dl.open_remote_zip(url, opener=server) as archive:
        assert archive.namelist() == ["scene/a.jpg", "scene/b.jpg"]
        sha = dl.extract_member(archive, "scene/b.jpg", tmp_path / "b.jpg")
    assert (tmp_path / "b.jpg").read_bytes() == b"B" * 7000
    assert sha == hashlib.sha256(b"B" * 7000).hexdigest()
    assert all(rng is not None for _url, rng in server.requests)


def test_raw_dir_is_under_the_data_root(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv("MPAID_DATA_ROOT", str(tmp_path))
    assert dl.raw_dir("synthbuster") == tmp_path / "raw" / "synthbuster"


def test_the_curl_command_resumes_keeps_https_and_reads_headers_from_stdin(tmp_path: Path) -> None:
    cmd = dl.curl_command("/usr/bin/curl", _item(), tmp_path / "f.part", 5)
    assert cmd[0] == "/usr/bin/curl"
    assert cmd[-1] == URL
    assert cmd[cmd.index("--continue-at") + 1] == "-"
    assert cmd[cmd.index("--proto-redir") + 1] == "=https"
    assert cmd[cmd.index("--header") + 1] == "@-"
    assert "Authorization" not in " ".join(cmd)
    assert cmd[cmd.index("--proto") + 1] == "=https"
    plain = dl.RemoteFile(url="http://example.org/x", path="x", plain_http=True)
    plain_cmd = dl.curl_command("/usr/bin/curl", plain, tmp_path / "x.part", 5)
    assert plain_cmd[plain_cmd.index("--proto") + 1] == "=http,https"
    assert plain_cmd[plain_cmd.index("--proto-redir") + 1] == "=https"


def test_the_kaggle_token_is_read_from_the_environment_or_its_file(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.delenv(dl.KAGGLE_TOKEN_ENV, raising=False)
    monkeypatch.setenv("KAGGLE_CONFIG_DIR", str(tmp_path))
    assert dl.kaggle_token() is None
    (tmp_path / "access_token").write_text("from-file\n", encoding="utf-8")
    assert dl.kaggle_token() == "from-file"
    monkeypatch.setenv(dl.KAGGLE_TOKEN_ENV, "from-env")
    assert dl.kaggle_token() == "from-env"
    headers = dl._auth_headers(f"{dl.KAGGLE_API}/list/a/b")
    assert headers == {"Authorization": "Bearer from-env"}
    assert dl._auth_headers("https://storage.googleapis.com/x") == {}


KAGGLE_LIST = f"{dl.KAGGLE_API}/list/owner/set?datasetVersionNumber=2&pageSize=1000"
SIGNED = "https://storage.example.org/signed/a.jpg.zip?sig=1"


class _KaggleServer(FakeServer):
    """Answers the download API with a redirect to a signed URL, which serves a zip."""

    def __call__(self, request: urllib.request.Request, timeout: float) -> io.BufferedIOBase:
        if request.full_url.startswith(f"{dl.KAGGLE_API}/download/"):
            self.requests.append((request.full_url, request.get_header("Authorization")))
            headers = Message()
            headers["Location"] = SIGNED
            raise urllib.error.HTTPError(request.full_url, 302, "found", headers, None)
        return super().__call__(request, timeout)


def _zip(members: dict[str, bytes]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, body in members.items():
            archive.writestr(name, body)
    return buffer.getvalue()


def test_kaggle_files_follow_pages_and_pin_the_version() -> None:
    first = {
        "datasetFiles": [{"name": "Set/Random/P1/a.jpg", "totalBytes": 10}],
        "nextPageTokenNullable": "tok",
    }
    second = {"datasetFiles": [{"name": "Set/b c.csv", "totalBytes": 3}]}
    server = FakeServer(
        {
            KAGGLE_LIST: json.dumps(first).encode(),
            f"{KAGGLE_LIST}&pageToken=tok": json.dumps(second).encode(),
        }
    )
    files = dl.kaggle_files("owner/set", 2, opener=server)
    assert [(f.path, f.size) for f in files] == [("Set/Random/P1/a.jpg", 10), ("Set/b c.csv", 3)]
    assert (
        files[1].url == f"{dl.KAGGLE_API}/download/owner/set/Set%2Fb%20c.csv?datasetVersionNumber=2"
    )
    empty = FakeServer({KAGGLE_LIST: json.dumps({"errorMessage": "Not found"}).encode()})
    with pytest.raises(dl.DownloadError, match="Not found"):
        dl.kaggle_files("owner/set", 2, opener=empty)


def test_fetch_kaggle_follows_the_redirect_without_the_token_and_unzips(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv(dl.KAGGLE_TOKEN_ENV, "secret")
    body = b"JPEG" * 300
    item = dl.RemoteFile(
        url=f"{dl.KAGGLE_API}/download/owner/set/P1%2Fa.jpg?datasetVersionNumber=2",
        path="P1/a.jpg",
        size=len(body),
    )
    server = _KaggleServer({SIGNED: _zip({"a.jpg": body})})
    sha = dl.fetch_kaggle(item, tmp_path, opener=server, redirect_opener=server)
    assert sha == hashlib.sha256(body).hexdigest()
    assert (tmp_path / "P1/a.jpg").read_bytes() == body
    assert not (tmp_path / "P1/a.jpg.download").exists()
    assert server.requests[0] == (item.url, "Bearer secret")
    assert server.requests[1] == (SIGNED, None)  # the signed URL is fetched without the token


def test_fetch_kaggle_rejects_an_archive_with_other_members(tmp_path: Path) -> None:
    item = dl.RemoteFile(url=f"{dl.KAGGLE_API}/download/o/s/a.jpg", path="a.jpg", size=4)
    server = _KaggleServer({SIGNED: _zip({"a.jpg": b"JPEG", "../evil": b"x"})})
    with pytest.raises(dl.DownloadError, match="unexpected archive members"):
        dl.fetch_kaggle(item, tmp_path, opener=server, redirect_opener=server)
    assert list(tmp_path.rglob("*")) == []


def test_a_redirect_is_required(tmp_path: Path) -> None:
    server = FakeServer({"https://example.org/plain": b"x"})
    with pytest.raises(dl.DownloadError, match="expected a redirect"):
        dl.redirect_target("https://example.org/plain", opener=server)


def test_kaggle_calls_wait_and_retry_when_rate_limited() -> None:
    calls: list[str] = []
    listing = json.dumps({"datasetFiles": [{"name": "a.jpg", "totalBytes": 1}]}).encode()

    def opener(request: urllib.request.Request, timeout: float) -> io.BufferedIOBase:
        calls.append(request.full_url)
        if len(calls) < 3:
            raise urllib.error.HTTPError(request.full_url, 429, "busy", Message(), None)
        return _Response(listing, 200, {})

    assert [f.path for f in dl.kaggle_files("owner/set", 2, opener=opener)] == ["a.jpg"]
    assert len(calls) == 3
