"""Unsigned AI labels in image metadata: IPTC, China's AIGC label, generation parameters.

Checklist rank 7, issue #13 (``docs/survey/provenance.md``). Unlike a C2PA manifest, nothing here
is signed: anyone can write these fields into a real photo or strip them from a fake. So the pass
scores only what a file declares about itself, a little below a valid C2PA declaration, and
abstains whenever it finds no such declaration. The absence of a label never means "real".

Signals, each read only from real metadata fields (never from raw bytes, where "AIGC" also turns
up inside compressed image data):

- **IPTC Digital Source Type** in XMP (``Iptc4xmpExt:DigitalSourceType``, any prefix, a vocabulary
  URI or the bare term), and the AI fields of the IPTC Photo Metadata Standard 2025.1
  (``AISystemUsed``, ``AISystemVersionUsed``, ``AIPromptInformation``, ``AIPromptWriterName``).
- **China's AIGC implicit label** (GB 45438-2025): JSON with ``Label`` (1 AI-generated,
  2 possibly, 3 suspected) in an XMP ``AIGC`` property, a PNG text chunk whose key contains
  ``AIGC``, or EXIF ImageDescription/UserComment.
- **Generation parameters** written by local tools, keys verified in each tool's code (survey
  table): A1111/Forge/SD.Next ``parameters`` text (a ``Steps: N`` line with ``Sampler:`` or
  ``Seed:``), Fooocus (``fooocus_scheme``, Software ``Fooocus``), ComfyUI graphs (``prompt``:
  nodes with ``class_type``; ``workflow``: a ``nodes`` list), InvokeAI (``invokeai_*`` keys), the
  FLUX reference CLIs (EXIF Make ``Black Forest Labs`` or Software ``AI generated;...``), and
  NovelAI (PNG Software ``NovelAI``; its Ed25519 signature is not checked in v1). The same text
  is also read from EXIF UserComment, where A1111 and generation sites put it.
- **Vendor EXIF** seen on generated files: Make ``Ideogram AI``.

Scores, fixed from the design (``docs/survey/provenance.md``), never from ``val``: 0.95 for a
declaration that the image is AI-generated or carries generation parameters; 0.80 for "partly"
(``compositeWithTrainedAlgorithmicMedia``, ``compositeSynthetic``, the AI fields alone, AIGC
label 2); 0.65 for AIGC label 3 ("suspected"). The pass reports the strongest signal it found.
"""

from __future__ import annotations

import io
import json
import re
import warnings
from collections.abc import Iterator, Mapping
from dataclasses import dataclass
from typing import Final, cast

from PIL import Image

from mpaid.image import LoadedImage
from mpaid.passes.base import Family, Input, PassMeta, PassResult

SCORES: Final[Mapping[str, float]] = {"fully": 0.95, "partly": 0.80, "suspected": 0.65}
"""P(AI) by declaration level: below the c2pa pass's 0.95-0.99, since nothing here is signed."""

_RANK: Final = {"fully": 3, "partly": 2, "suspected": 1}

IPTC_FULLY: Final = frozenset({"trainedalgorithmicmedia"})
IPTC_PARTLY: Final = frozenset({"compositewithtrainedalgorithmicmedia", "compositesynthetic"})
IPTC_AI_FIELDS: Final = frozenset(
    {"AISystemUsed", "AISystemVersionUsed", "AIPromptInformation", "AIPromptWriterName"}
)
IPTC_EXT_NS: Final = "http://iptc.org/std/Iptc4xmpExt/"
AIGC_LEVELS: Final[Mapping[str, str]] = {"1": "fully", "2": "partly", "3": "suspected"}

MAX_TEXT: Final = 1 << 20
"""Metadata values longer than this (1 MiB) are cut before parsing."""
MAX_VALUE: Final = 80
"""Characters of a value kept in the evidence."""

_A1111: Final = re.compile(r"(?:^|\n)\s*Steps: \d+,.*?\b(?:Sampler|Seed): ", re.DOTALL)
_EXIF_MAKE, _EXIF_SOFTWARE, _EXIF_DESCRIPTION = 0x010F, 0x0131, 0x010E
_EXIF_IFD, _EXIF_USER_COMMENT, _EXIF_XMP = 0x8769, 0x9286, 0x02BC


@dataclass(frozen=True, slots=True)
class Label:
    """One AI label found in the file."""

    signal: str
    where: str
    level: str
    value: str

    def to_dict(self) -> dict[str, str]:
        return {
            "signal": self.signal,
            "where": self.where,
            "level": self.level,
            "value": self.value,
        }


def _short(value: object) -> str:
    text = " ".join(str(value).split())
    return text if len(text) <= MAX_VALUE else text[: MAX_VALUE - 3] + "..."


def _text(value: object) -> str:
    """A metadata value as text: bytes are decoded as UTF-8, with replacement."""
    if isinstance(value, bytes | bytearray):
        return bytes(value[:MAX_TEXT]).decode("utf-8", "replace")
    return str(value)[:MAX_TEXT]


def user_comment(raw: object) -> str:
    """EXIF UserComment as text: an 8-byte charset header, then the comment.

    ``UNICODE`` comments are UTF-16 in either byte order (A1111 writes the file's byte order,
    generation sites big-endian regardless), so the order that decodes to more ASCII wins.
    """
    if not isinstance(raw, bytes | bytearray):
        return _text(raw)
    data = bytes(raw[: MAX_TEXT + 8])
    header, body = data[:8], data[8:]
    if header == b"UNICODE\x00":
        body = body[: len(body) // 2 * 2]
        decoded = [body.decode(order, "replace") for order in ("utf-16-be", "utf-16-le")]
        text = max(decoded, key=lambda t: sum(c.isascii() and c.isprintable() for c in t))
    else:
        text = body.decode("utf-8", "replace")
    return text.replace("\x00", "").strip()


def _json(text: str) -> object:
    text = text.strip()
    if not text.startswith(("{", "[")):
        return None
    try:
        return cast(object, json.loads(text))
    except ValueError:
        return None


def _is_comfy_prompt(value: object) -> bool:
    """A ComfyUI API graph: nodes keyed by id, each with ``class_type`` and ``inputs``.

    Generation sites add other entries (``extra``, ``extraMetadata``), so at least half of the
    dict-valued entries, not all, must be nodes.
    """
    if not isinstance(value, dict):
        return False
    entries = cast(dict[str, object], value).values()
    nodes = [cast(dict[str, object], n) for n in entries if isinstance(n, dict)]
    typed = sum("class_type" in n and "inputs" in n for n in nodes)
    return typed > 0 and 2 * typed >= len(nodes)


def _is_comfy_workflow(value: object) -> bool:
    if not isinstance(value, dict):
        return False
    nodes = cast(dict[str, object], value).get("nodes")
    if not isinstance(nodes, list):
        return False
    listed = cast(list[object], nodes)
    return bool(listed) and isinstance(listed[0], dict)


def aigc_label(value: object) -> str | None:
    """The level of a GB 45438-2025 implicit label (JSON with ``Label``), or None."""
    data = _json(value) if isinstance(value, str) else value
    if isinstance(data, dict):
        mapping = cast(dict[str, object], data)
        inner = mapping.get("AIGC")
        if inner is not None:
            return aigc_label(inner)
        label = mapping.get("Label")
        if label is not None and ("ContentProducer" in mapping or "ProduceID" in mapping):
            return AIGC_LEVELS.get(str(label).strip())
    return None


def generation_parameters(text: str) -> str | None:
    """Which tool's generation parameters ``text`` holds, or None."""
    if _A1111.search(text):
        return "a1111"
    data = _json(text)
    if _is_comfy_prompt(data):
        return "comfyui"
    if _is_comfy_workflow(data):
        return "comfyui-workflow"
    if isinstance(data, dict):
        keys = {k.lower() for k in cast(dict[str, object], data)}
        if {"prompt", "steps"} <= keys or {"prompt", "sampler"} <= keys or "fooocus_scheme" in keys:
            return "parameters-json"
    return None


def _local(tag: str) -> tuple[str, str]:
    """``{namespace}name`` as (namespace, name)."""
    if tag.startswith("{"):
        namespace, _, name = tag[1:].partition("}")
        return namespace, name
    return "", tag


def xmp_labels(packet: str) -> Iterator[Label]:
    """IPTC and AIGC labels in an XMP packet, parsed with defusedxml (untrusted input)."""
    from defusedxml import ElementTree

    start = packet.find("<x:xmpmeta")
    end = packet.rfind("</x:xmpmeta>")
    if start < 0 or end < 0:
        start, end = packet.find("<rdf:RDF"), packet.rfind("</rdf:RDF>")
        if start < 0 or end < 0:
            return
        end += len("</rdf:RDF>")
    else:
        end += len("</x:xmpmeta>")
    try:
        root = ElementTree.fromstring(packet[start:end])
    except Exception:  # any malformed or hostile packet is just unreadable
        return
    for element in root.iter():
        properties = [(element.tag, " ".join("".join(element.itertext()).split()))]
        properties += [(k, v) for k, v in element.attrib.items()]
        for key, value in properties:
            namespace, name = _local(str(key))
            if not value:
                continue
            if name == "DigitalSourceType" and namespace.startswith(IPTC_EXT_NS):
                term = value.rstrip("/").rsplit("/", 1)[-1].lower()
                if term in IPTC_FULLY:
                    yield Label("iptc_digital_source_type", "xmp", "fully", _short(value))
                elif term in IPTC_PARTLY:
                    yield Label("iptc_digital_source_type", "xmp", "partly", _short(value))
            elif name in IPTC_AI_FIELDS and namespace.startswith(IPTC_EXT_NS):
                yield Label("iptc_ai_fields", "xmp", "partly", _short(f"{name}={value}"))
            elif "AIGC" in name:
                level = aigc_label(value)
                if level:
                    yield Label("aigc_label", "xmp", level, _short(value))


def labels(data: bytes) -> list[Label] | None:
    """Every AI label in the file's metadata, or None when Pillow cannot open the file."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")  # Pillow warns about every corrupt EXIF block
        return _labels(data)


def _labels(data: bytes) -> list[Label] | None:
    try:
        image = Image.open(io.BytesIO(data))
        info = cast(dict[str, object], dict(image.info))
        exif = image.getexif()
    except Exception:  # an unreadable file is an abstention, whatever the cause
        return None
    found: list[Label] = []

    # XMP: JPEG APP1 and WebP ("xmp"), PNG iTXt, TIFF tag 700
    for packet in (info.get("xmp"), info.get("XML:com.adobe.xmp"), exif.get(_EXIF_XMP)):
        if packet:
            found.extend(xmp_labels(_text(packet)))

    # PNG text chunks
    for key, raw in info.items():
        if not isinstance(raw, str | bytes):
            continue
        if key in ("xmp", "XML:com.adobe.xmp", "exif", "icc_profile", "photoshop"):
            continue
        if "AIGC" in key:
            level = aigc_label(_text(raw))
            if level:
                found.append(Label("aigc_label", f"png:{key}", level, _short(raw)))
        elif key.startswith("invokeai_"):
            found.append(Label("generation_parameters", f"png:{key}", "fully", "invokeai"))
        elif key == "fooocus_scheme":
            found.append(Label("generation_parameters", f"png:{key}", "fully", "fooocus"))
        elif key in ("parameters", "prompt", "workflow"):
            tool = generation_parameters(_text(raw))
            if tool:
                found.append(Label("generation_parameters", f"png:{key}", "fully", tool))
        elif key == "Software" and _text(raw).strip() == "NovelAI":
            found.append(Label("generation_parameters", "png:Software", "fully", "novelai"))

    # EXIF
    make = str(exif.get(_EXIF_MAKE, "")).strip("\x00 ")
    software = str(exif.get(_EXIF_SOFTWARE, "")).strip("\x00 ")
    if make in ("Black Forest Labs", "Ideogram AI"):
        found.append(Label("vendor_exif", "exif:Make", "fully", _short(make)))
    if software.startswith(("AI generated;", "Fooocus")):
        found.append(Label("vendor_exif", "exif:Software", "fully", _short(software)))
    texts = [("exif:ImageDescription", _text(exif.get(_EXIF_DESCRIPTION, "")))]
    try:
        comment = exif.get_ifd(_EXIF_IFD).get(_EXIF_USER_COMMENT)
    except Exception:  # a broken EXIF sub-IFD is skipped
        comment = None
    if comment:
        texts.append(("exif:UserComment", user_comment(comment)))
    for where, text in texts:
        if not text:
            continue
        level = aigc_label(text)
        if level:
            found.append(Label("aigc_label", where, level, _short(text)))
        tool = generation_parameters(text)
        if tool:
            found.append(Label("generation_parameters", where, "fully", tool))
    return found


class UnsignedMetadata:
    """P(AI) from unsigned AI labels in the file's metadata; abstains when there are none."""

    meta: Final = PassMeta(
        id="unsigned_metadata",
        version="1",
        family=Family.PROVENANCE,
        license="Apache-2.0",
        inputs=frozenset({Input.FILE_BYTES}),
    )

    def run(self, image: LoadedImage) -> PassResult:
        found = labels(image.data)
        if found is None:
            return self.meta.abstain("unreadable file")
        if not found:
            return self.meta.abstain("no AI label in the metadata")
        unique = list(dict.fromkeys(found))
        best = max(unique, key=lambda label: _RANK[label.level])
        evidence: dict[str, object] = {
            "level": best.level,
            "signals": sorted({label.signal for label in unique}),
            "labels": [label.to_dict() for label in unique[:10]],
        }
        return self.meta.result(SCORES[best.level], evidence=evidence)
