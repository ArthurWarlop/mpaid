"""Resumable, checksum-verified downloads into the data root (docs/PLAN.md section 4.2).

Everything here is explicit: nothing runs at import time and nothing touches the network unless a
function is called. Files land in ``<data root>/raw/<dataset id>/`` and are written to a ``.part``
file first, so an interrupted download resumes with an HTTP range request and a half-written file
is never mistaken for a complete one.

Each file is checked against the checksum its publisher gives (the SHA-256 of a Hugging Face LFS
file, the MD5 Zenodo or Google Cloud Storage reports) and its SHA-256 is recorded either way, so
that ``registry/checksums/<dataset id>.sha256`` can pin what was downloaded.
"""

from __future__ import annotations

import base64
import hashlib
import io
import json
import os
import shutil
import subprocess
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from collections.abc import Callable, Iterable, Iterator, Mapping
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from email.message import Message as HTTPMessage
from pathlib import Path
from typing import IO, Final, TypeVar, cast

from mpaid import paths

USER_AGENT: Final = "mpaid-downloader (+https://github.com/ArthurWarlop/mpaid)"
CHUNK: Final = 8 << 20
SUMS_NAME: Final = "SHA256SUMS"
_CACHE_NAME: Final = ".sha256-cache.json"
HF_TOKEN_ENV: Final = "HF_TOKEN"
KAGGLE_TOKEN_ENV: Final = "KAGGLE_API_TOKEN"
KAGGLE_API: Final = "https://www.kaggle.com/api/v1/datasets"

Opener = Callable[[urllib.request.Request, float], io.BufferedIOBase]


class DownloadError(RuntimeError):
    """A download failed or did not match its published checksum."""


def _default_opener(request: urllib.request.Request, timeout: float) -> io.BufferedIOBase:
    return cast(io.BufferedIOBase, urllib.request.urlopen(request, timeout=timeout))  # noqa: S310


@dataclass(frozen=True)
class RemoteFile:
    """One file to fetch. ``path`` is relative to the dataset's raw directory."""

    url: str
    path: str
    size: int | None = None
    sha256: str | None = None
    md5: str | None = None
    sha1: str | None = None  # Wikimedia Commons publishes SHA-1 only
    plain_http: bool = False  # the server offers no HTTPS (RAISE); pin the SHA-256 on first fetch

    def __post_init__(self) -> None:
        scheme = "http://" if self.plain_http else "https://"
        if not self.url.startswith(scheme):
            raise ValueError(f"only https:// URLs are downloaded: {self.url}")
        rel = Path(self.path)
        if rel.is_absolute() or ".." in rel.parts or not self.path:
            raise ValueError(f"destination must be a relative path inside the dataset: {self.path}")


def raw_dir(dataset_id: str) -> Path:
    """``<data root>/raw/<dataset id>``. Not created here."""
    return paths.data_root() / "raw" / dataset_id


def hf_token() -> str | None:
    """A Hugging Face token from ``$HF_TOKEN`` or the file ``hf auth login`` writes, if any."""
    token = os.environ.get(HF_TOKEN_ENV, "").strip()
    if token:
        return token
    stored = Path(os.environ.get("HF_HOME", "~/.cache/huggingface")).expanduser() / "token"
    if stored.is_file():
        return stored.read_text(encoding="utf-8").strip() or None
    return None


def kaggle_token() -> str | None:
    """A Kaggle API token from ``$KAGGLE_API_TOKEN`` or ``~/.kaggle/access_token``, if any."""
    token = os.environ.get(KAGGLE_TOKEN_ENV, "").strip()
    if token:
        return token
    config = Path(os.environ.get("KAGGLE_CONFIG_DIR", "~/.kaggle")).expanduser()
    stored = config / "access_token"
    if stored.is_file():
        return stored.read_text(encoding="utf-8").strip() or None
    return None


def _request(url: str, headers: Mapping[str, str] | None = None) -> urllib.request.Request:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})  # noqa: S310
    for key, value in (headers or {}).items():
        request.add_header(key, value)
    return request


def _auth_headers(url: str) -> dict[str, str]:
    host = urllib.parse.urlsplit(url).hostname or ""
    token = hf_token() if host == "huggingface.co" else None
    if host == "www.kaggle.com":
        token = kaggle_token()
    return {"Authorization": f"Bearer {token}"} if token else {}


def get_json(url: str, *, opener: Opener = _default_opener, timeout: float = 60.0) -> object:
    """GET a JSON document (metadata only)."""
    with opener(_request(url, _auth_headers(url)), timeout) as response:
        return cast(object, json.loads(response.read()))


def get_text(url: str, *, opener: Opener = _default_opener, timeout: float = 60.0) -> str:
    """GET a text document (an HTML or source listing; metadata only)."""
    with opener(_request(url, _auth_headers(url)), timeout) as response:
        return response.read().decode("utf-8", errors="replace")


def _hash_file(path: Path, *, md5: bool, sha1: bool = False) -> tuple[str, str | None, str | None]:
    """SHA-256, plus MD5 and SHA-1 when asked (publishers' checksums, not used for security)."""
    sha = hashlib.sha256()
    extra = {
        name: hashlib.new(name, usedforsecurity=False)
        for name, wanted in (("md5", md5), ("sha1", sha1))
        if wanted
    }
    with path.open("rb") as handle:
        while block := handle.read(CHUNK):
            sha.update(block)
            for digest in extra.values():
                digest.update(block)
    found = {name: digest.hexdigest() for name, digest in extra.items()}
    return sha.hexdigest(), found.get("md5"), found.get("sha1")


def _verify(item: RemoteFile, path: Path) -> str:
    """Check size and published checksums; return the SHA-256."""
    actual_size = path.stat().st_size
    if item.size is not None and actual_size != item.size:
        raise DownloadError(f"{item.path}: {actual_size} bytes, expected {item.size}")
    sha, md5, sha1 = _hash_file(path, md5=item.md5 is not None, sha1=item.sha1 is not None)
    if item.sha256 is not None and sha != item.sha256.lower():
        raise DownloadError(
            f"{item.path}: SHA-256 {sha} does not match the published {item.sha256}"
        )
    if item.md5 is not None and md5 != item.md5.lower():
        raise DownloadError(f"{item.path}: MD5 {md5} does not match the published {item.md5}")
    if item.sha1 is not None and sha1 != item.sha1.lower():
        raise DownloadError(f"{item.path}: SHA-1 {sha1} does not match the published {item.sha1}")
    return sha


def fetch(
    item: RemoteFile,
    root: Path,
    *,
    opener: Opener = _default_opener,
    retries: int = 5,
    timeout: float = 120.0,
    progress: Callable[[int], None] | None = None,
) -> str:
    """Download ``item`` into ``root`` (resuming a ``.part`` file) and return its SHA-256.

    A file that is already in place is verified, not downloaded again. On a checksum mismatch the
    partial data is deleted and DownloadError is raised.
    """
    dest = root / item.path
    if dest.is_file():
        return _verify(item, dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    part = dest.with_name(dest.name + ".part")
    curl = shutil.which("curl") if opener is _default_opener else None
    if curl is not None:
        _curl_transfer(curl, item, part, retries)
    attempt = 0
    while curl is None:
        have = part.stat().st_size if part.is_file() else 0
        if item.size is not None and have == item.size:
            break
        headers = _auth_headers(item.url)
        if have:
            headers["Range"] = f"bytes={have}-"
        try:
            with opener(_request(item.url, headers), timeout) as response:
                status = cast(int, getattr(response, "status", 200))
                mode = "ab" if have and status == 206 else "wb"
                with part.open(mode) as out:
                    while block := response.read(CHUNK):
                        out.write(block)
                        if progress is not None:
                            progress(len(block))
            break
        except urllib.error.HTTPError as exc:
            if exc.code == 416 and have:  # the range starts at the end: the part is complete
                break
            if exc.code in (401, 403, 404) or attempt >= retries:
                raise DownloadError(f"{item.path}: HTTP {exc.code} from {item.url}") from exc
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as exc:
            if attempt >= retries:
                raise DownloadError(f"{item.path}: {exc}") from exc
        attempt += 1
        time.sleep(min(60.0, 2.0**attempt))
    try:
        sha = _verify(item, part)
    except DownloadError:
        part.unlink(missing_ok=True)
        raise
    part.replace(dest)
    return sha


def curl_command(curl: str, item: RemoteFile, part: Path, retries: int) -> list[str]:
    """The curl invocation for one transfer. Extra headers are read from stdin (``-H @-``), so a
    token never appears in the process list."""
    return [
        curl,
        "--fail",
        "--location",
        "--silent",
        "--show-error",
        "--proto",
        "=http,https" if item.plain_http else "=https",
        "--proto-redir",
        "=https",
        "--retry",
        str(retries),
        "--retry-all-errors",
        "--retry-delay",
        "10",
        "--connect-timeout",
        "60",
        "--speed-limit",
        "1024",
        "--speed-time",
        "120",
        "--continue-at",
        "-",
        "--user-agent",
        USER_AGENT,
        "--header",
        "@-",
        "--output",
        str(part),
        item.url,
    ]


def _curl_transfer(curl: str, item: RemoteFile, part: Path, retries: int) -> None:
    """Fetch with curl, which is several times faster than urllib on large files here."""
    if item.size is not None and part.is_file() and part.stat().st_size == item.size:
        return
    headers = "".join(f"{k}: {v}\n" for k, v in _auth_headers(item.url).items())
    for _ in range(2):
        done = subprocess.run(  # noqa: S603 - fixed argument list, no shell
            curl_command(curl, item, part, retries),
            input=headers.encode(),
            capture_output=True,
            check=False,
        )
        if done.returncode == 0:
            return
        if done.returncode == 33:  # the server refuses ranges: start over
            part.unlink(missing_ok=True)
            continue
        message = done.stderr.decode(errors="replace").strip()
        raise DownloadError(f"{item.path}: curl exit {done.returncode}: {message}")
    raise DownloadError(f"{item.path}: the server refuses to resume")


class Checksums:
    """Thread-safe record of ``relative path -> SHA-256`` for one dataset directory.

    A cache (keyed by size and modification time) avoids re-hashing files that are already
    verified. ``write_sums`` writes ``SHA256SUMS`` in the format ``sha256sum -c`` reads.
    """

    def __init__(self, root: Path) -> None:
        self.root = root
        self._lock = threading.Lock()
        self._cache_path = root / _CACHE_NAME
        self._cache: dict[str, list[object]] = {}
        if self._cache_path.is_file():
            loaded = cast(object, json.loads(self._cache_path.read_text(encoding="utf-8")))
            if isinstance(loaded, dict):
                self._cache = cast(dict[str, list[object]], loaded)

    def known(self, rel: str) -> str | None:
        path = self.root / rel
        entry = self._cache.get(rel)
        if entry is None or not path.is_file():
            return None
        stat = path.stat()
        if entry[0] == stat.st_size and entry[1] == stat.st_mtime_ns:
            return cast(str, entry[2])
        return None

    def add(self, rel: str, sha: str) -> None:
        stat = (self.root / rel).stat()
        with self._lock:
            self._cache[rel] = [stat.st_size, stat.st_mtime_ns, sha]
            tmp = self._cache_path.with_suffix(".tmp")
            tmp.write_text(json.dumps(self._cache, sort_keys=True), encoding="utf-8")
            tmp.replace(self._cache_path)

    def write_sums(self, rels: Iterable[str]) -> Path:
        lines: list[str] = []
        for rel in sorted(rels):
            sha = self.known(rel)
            if sha is None:
                raise DownloadError(f"{rel}: no verified checksum")
            lines.append(f"{sha}  {rel}\n")
        out = self.root / SUMS_NAME
        out.write_text("".join(lines), encoding="utf-8")
        return out


def fetch_all(
    items: Iterable[RemoteFile],
    root: Path,
    *,
    workers: int = 4,
    opener: Opener = _default_opener,
    log: Callable[[str], None] = print,
) -> dict[str, str]:
    """Fetch many files in parallel; return ``relative path -> SHA-256`` for all of them."""
    todo = list(items)
    root.mkdir(parents=True, exist_ok=True)
    sums = Checksums(root)
    done: dict[str, str] = {}
    lock = threading.Lock()

    def one(item: RemoteFile) -> None:
        sha = sums.known(item.path)
        if sha is None or (item.sha256 is not None and sha != item.sha256.lower()):
            sha = fetch(item, root, opener=opener)
            sums.add(item.path, sha)
        with lock:
            done[item.path] = sha
            if len(done) % max(1, len(todo) // 20) == 0 or len(done) == len(todo):
                log(f"  {root.name}: {len(done)}/{len(todo)} files verified")

    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        for future in [pool.submit(one, item) for item in todo]:
            future.result()
    return done


# --------------------------------------------------------------------------- listings


def hf_files(
    repo: str,
    revision: str,
    path: str = "",
    *,
    repo_type: str = "datasets",
    opener: Opener = _default_opener,
) -> Iterator[RemoteFile]:
    """Files of a Hugging Face repository under ``path`` at a pinned ``revision`` (recursive).

    LFS files carry their published SHA-256; small Git files carry only their size.
    """
    quoted = urllib.parse.quote(path)
    url: str | None = (
        f"https://huggingface.co/api/{repo_type}/{repo}/tree/{revision}/{quoted}?recursive=true"
    )
    while url:
        request = _request(url, _auth_headers(url))
        with opener(request, 60.0) as response:
            entries = cast(list[dict[str, object]], json.loads(response.read()))
            link = cast(str, getattr(response, "headers", {}).get("Link", "") or "")
        for entry in entries:
            if entry.get("type") != "file":
                continue
            name = cast(str, entry["path"])
            lfs = cast(dict[str, object] | None, entry.get("lfs"))
            prefix = "" if repo_type == "models" else f"{repo_type}/"
            yield RemoteFile(
                url=f"https://huggingface.co/{prefix}{repo}/resolve/{revision}/"
                + urllib.parse.quote(name),
                path=name,
                size=cast(int, entry.get("size")),
                sha256=None if lfs is None else cast(str, lfs.get("oid")),
            )
        url = None
        for part in link.split(","):
            if 'rel="next"' in part:
                url = part.split(";")[0].strip().strip("<>")


def zenodo_files(record: int, *, opener: Opener = _default_opener) -> list[RemoteFile]:
    """Files of a Zenodo record, with their published MD5."""
    data = cast(
        dict[str, object], get_json(f"https://zenodo.org/api/records/{record}", opener=opener)
    )
    out: list[RemoteFile] = []
    for entry in cast(list[dict[str, object]], data["files"]):
        checksum = cast(str, entry.get("checksum", ""))
        links = cast(dict[str, str], entry["links"])
        out.append(
            RemoteFile(
                url=links["self"],
                path=cast(str, entry["key"]),
                size=cast(int, entry["size"]),
                md5=checksum.removeprefix("md5:") if checksum.startswith("md5:") else None,
            )
        )
    return out


def gcs_objects(
    bucket: str, prefix: str, *, opener: Opener = _default_opener
) -> Iterator[RemoteFile]:
    """Public Google Cloud Storage objects under ``prefix``, with their published MD5."""
    token = ""
    while True:
        query = urllib.parse.urlencode({"prefix": prefix, "pageToken": token, "maxResults": 1000})
        url = f"https://storage.googleapis.com/storage/v1/b/{bucket}/o?{query}"
        data = cast(dict[str, object], get_json(url, opener=opener))
        for entry in cast(list[dict[str, str]], data.get("items", [])):
            name = entry["name"]
            md5 = base64.b64decode(entry["md5Hash"]).hex() if "md5Hash" in entry else None
            yield RemoteFile(
                url=f"https://storage.googleapis.com/{bucket}/{urllib.parse.quote(name)}",
                path=name.removeprefix(prefix).lstrip("/") or name,
                size=int(entry["size"]),
                md5=md5,
            )
        token = cast(str, data.get("nextPageToken", ""))
        if not token:
            return


# --------------------------------------------------------------------------- remote zips


class HttpRangeFile(io.RawIOBase):
    """A read-only, seekable view of a remote file through HTTP range requests.

    Lets ``zipfile`` read the central directory and single members of a large remote archive
    without downloading it.
    """

    def __init__(self, url: str, *, opener: Opener = _default_opener, timeout: float = 120.0):
        super().__init__()
        self.url = url
        self._opener = opener
        self._timeout = timeout
        self._pos = 0
        request = _request(url, {"Range": "bytes=0-0"})
        with opener(request, timeout) as response:
            span = cast(str, getattr(response, "headers", {}).get("Content-Range", "") or "")
        if "/" not in span:
            raise DownloadError(f"{url}: the server does not support range requests")
        self.length = int(span.rsplit("/", 1)[1])

    def readable(self) -> bool:
        return True

    def seekable(self) -> bool:
        return True

    def tell(self) -> int:
        return self._pos

    def seek(self, offset: int, whence: int = io.SEEK_SET) -> int:
        base = {io.SEEK_SET: 0, io.SEEK_CUR: self._pos, io.SEEK_END: self.length}[whence]
        self._pos = max(0, base + offset)
        return self._pos

    def readinto(self, buffer: bytearray | memoryview) -> int:  # type: ignore[override]
        view = memoryview(buffer).cast("B")
        if self._pos >= self.length or not len(view):
            return 0
        end = min(self.length, self._pos + len(view)) - 1
        request = _request(self.url, {"Range": f"bytes={self._pos}-{end}"})
        data = b""
        for attempt in range(6):
            try:
                with self._opener(request, self._timeout) as response:
                    data = response.read()
                break
            except (urllib.error.URLError, TimeoutError, ConnectionError, OSError):
                if attempt == 5:
                    raise
                time.sleep(2.0**attempt)
        n = len(data)
        view[:n] = data
        self._pos += n
        return n


def open_remote_zip(url: str, *, opener: Opener = _default_opener) -> zipfile.ZipFile:
    """Open a remote zip archive for reading members by range request."""
    raw = HttpRangeFile(url, opener=opener)
    return zipfile.ZipFile(io.BufferedReader(raw, buffer_size=1 << 20))


def extract_member(archive: zipfile.ZipFile, member: str, dest: Path) -> str:
    """Copy one member to ``dest`` (CRC-checked by zipfile); return its SHA-256."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    part = dest.with_name(dest.name + ".part")
    sha = hashlib.sha256()
    with archive.open(member) as source, part.open("wb") as out:
        while block := source.read(CHUNK):
            sha.update(block)
            out.write(block)
    part.replace(dest)
    return sha.hexdigest()


# --------------------------------------------------------------------------- kaggle


_T = TypeVar("_T")
_BUSY: Final = frozenset({429, 500, 502, 503, 504})


def _patiently(call: Callable[[], _T], *, retries: int = 8) -> _T:
    """Run an API call again after "429 Too Many Requests" or a 5xx, waiting longer each time."""
    for attempt in range(retries):
        try:
            return call()
        except urllib.error.HTTPError as exc:
            if exc.code not in _BUSY:
                raise
            headers = cast("Mapping[str, str] | None", exc.headers)
            after = (headers.get("Retry-After") or "") if headers is not None else ""
            time.sleep(min(600.0, float(after) if after.isdigit() else 5.0 * 2**attempt))
    return call()


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(
        self,
        req: urllib.request.Request,
        fp: IO[bytes],
        code: int,
        msg: str,
        headers: HTTPMessage,
        newurl: str,
    ) -> urllib.request.Request | None:
        return None


def _no_redirect_opener(request: urllib.request.Request, timeout: float) -> io.BufferedIOBase:
    opener = urllib.request.build_opener(_NoRedirect)
    return cast(io.BufferedIOBase, opener.open(request, timeout=timeout))


def redirect_target(
    url: str, *, opener: Opener = _no_redirect_opener, timeout: float = 60.0
) -> str:
    """Where ``url`` redirects to. Only this request carries the host's credentials: the target (a
    signed storage URL) is then fetched without them."""

    def ask() -> int:
        with opener(_request(url, _auth_headers(url)), timeout) as response:
            return cast(int, getattr(response, "status", 200))

    try:
        status = _patiently(ask)
    except urllib.error.HTTPError as exc:
        headers = cast("Mapping[str, str] | None", exc.headers)
        location = headers.get("Location") if headers is not None else None
        if exc.code in (301, 302, 303, 307, 308) and location:
            return urllib.parse.urljoin(url, location)
        raise DownloadError(f"{url}: HTTP {exc.code}") from exc
    raise DownloadError(f"{url}: expected a redirect, got HTTP {status}")


def kaggle_files(ref: str, version: int, *, opener: Opener = _default_opener) -> list[RemoteFile]:
    """Every file of one version of the Kaggle dataset ``owner/slug``, with its size. Each URL is
    the API's download link for that file at that version (it needs a token, ``kaggle_token``)."""
    files: list[RemoteFile] = []
    page = ""
    while True:
        query = {"datasetVersionNumber": str(version), "pageSize": "1000"}
        if page:
            query["pageToken"] = page
        url = f"{KAGGLE_API}/list/{ref}?{urllib.parse.urlencode(query)}"
        listing = cast(dict[str, object], _patiently(lambda: get_json(url, opener=opener)))  # noqa: B023
        entries = cast(list[dict[str, object]] | None, listing.get("datasetFiles"))
        if not entries and not files:
            raise DownloadError(
                f"{ref} version {version}: {listing.get('errorMessage') or 'empty'}"
            )
        for entry in entries or []:
            name = cast(str, entry["name"])
            download = (
                f"{KAGGLE_API}/download/{ref}/{urllib.parse.quote(name, safe='')}"
                f"?datasetVersionNumber={version}"
            )
            files.append(RemoteFile(url=download, path=name, size=cast(int, entry["totalBytes"])))
        page = cast(str, listing.get("nextPageTokenNullable") or "")
        if not page:
            return files


def fetch_kaggle(
    item: RemoteFile,
    root: Path,
    *,
    opener: Opener = _default_opener,
    redirect_opener: Opener = _no_redirect_opener,
) -> str:
    """Fetch one file of a Kaggle dataset (from ``kaggle_files``) and return its SHA-256.

    The API answers with a redirect to a signed storage URL that serves the file inside a one-member
    zip. The zip is fetched (resumably, without the token), its single member is extracted and
    checked against the listed size, and the zip is deleted.
    """
    dest = root / item.path
    if dest.is_file():
        return _verify(item, dest)
    signed = redirect_target(item.url, opener=redirect_opener)
    packed = RemoteFile(url=signed, path=f"{item.path}.download")
    fetch(packed, root, opener=opener)
    archive_path = root / packed.path
    try:
        if zipfile.is_zipfile(archive_path):
            with zipfile.ZipFile(archive_path) as archive:
                names = archive.namelist()
                if names != [dest.name]:
                    raise DownloadError(f"{item.path}: unexpected archive members {names[:3]}")
                extract_member(archive, names[0], dest)
        else:
            archive_path.replace(dest)
    finally:
        archive_path.unlink(missing_ok=True)
    try:
        return _verify(item, dest)
    except DownloadError:
        dest.unlink(missing_ok=True)
        raise
