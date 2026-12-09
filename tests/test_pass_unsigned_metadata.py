"""Tests for the unsigned-metadata pass (issue #13), on files written in the test."""

from __future__ import annotations

import io
import json
from typing import cast

import pytest
from PIL import Image
from PIL.PngImagePlugin import PngInfo

from mpaid.image import load_image
from mpaid.passes import unsigned_metadata as um
from mpaid.passes.base import Family, Input

pytest.importorskip("defusedxml")

IPTC = "http://cv.iptc.org/newscodes/digitalsourcetype/"
A1111 = (
    "a cat in a hat\nNegative prompt: blurry\n"
    "Steps: 20, Sampler: Euler a, CFG scale: 7, Seed: 1, Size: 512x512, Model hash: abc"
)
COMFY = {"3": {"class_type": "KSampler", "inputs": {"seed": 1}}, "extra": {"airs": []}}
AIGC = {"Label": "1", "ContentProducer": "001191110108MA01", "ProduceID": "x"}


def xmp(body: str) -> str:
    return (
        '<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF '
        'xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
        f"{body}</rdf:RDF></x:xmpmeta>"
    )


def description(attributes: str = "", children: str = "") -> str:
    return (
        '<rdf:Description rdf:about="" '
        'xmlns:Iptc4xmpExt="http://iptc.org/std/Iptc4xmpExt/2008-02-29/" '
        f'xmlns:TC260="http://www.tc260.org.cn/ns/AIGC/1.0/" {attributes}>{children}'
        "</rdf:Description>"
    )


def png(**text: str) -> bytes:
    info = PngInfo()
    for key, value in text.items():
        info.add_itxt(key, value)
    out = io.BytesIO()
    Image.new("RGB", (16, 16), (10, 120, 200)).save(out, "PNG", pnginfo=info)
    return out.getvalue()


def jpeg(*, make: str = "", software: str = "", comment: bytes = b"", xmp: str = "") -> bytes:
    image = Image.new("RGB", (16, 16), (200, 120, 10))
    exif = image.getexif()
    if make:
        exif[0x010F] = make
    if software:
        exif[0x0131] = software
    if comment:
        exif.get_ifd(0x8769)[0x9286] = comment
    out = io.BytesIO()
    image.save(out, "JPEG", exif=exif.tobytes(), **({"xmp": xmp.encode()} if xmp else {}))
    return out.getvalue()


def run(data: bytes) -> um.PassResult:
    return um.UnsignedMetadata().run(load_image(data))


# ---------------------------------------------------------------- the parsers


@pytest.mark.parametrize(
    ("raw", "text"),
    [
        (b"UNICODE\x00" + "Steps: 1".encode("utf-16-be"), "Steps: 1"),
        (b"UNICODE\x00" + "Steps: 1".encode("utf-16-le"), "Steps: 1"),
        (b"ASCII\x00\x00\x00a prompt", "a prompt"),
        (b"\x00" * 8 + b"\x00" * 30, ""),
    ],
)
def test_user_comment_decodes_either_utf16_byte_order(raw: bytes, text: str) -> None:
    assert um.user_comment(raw) == text


@pytest.mark.parametrize(
    ("text", "tool"),
    [
        (A1111, "a1111"),
        (json.dumps(COMFY), "comfyui"),
        (json.dumps({"nodes": [{"id": 1, "type": "KSampler"}], "links": []}), "comfyui-workflow"),
        (json.dumps({"prompt": "a cat", "steps": 30}), "parameters-json"),
        ("Chinese cobra, studio shot against white background.", None),
        ("Steps: 3 to a better photo", None),
        (json.dumps({"extra": {"a": 1}, "more": {"b": 2}}), None),
        ("{not json", None),
    ],
)
def test_generation_parameters_need_a_tools_structure(text: str, tool: str | None) -> None:
    assert um.generation_parameters(text) == tool


@pytest.mark.parametrize(
    ("value", "level"),
    [
        (json.dumps(AIGC), "fully"),
        (json.dumps({"AIGC": {**AIGC, "Label": 2}}), "partly"),
        (json.dumps({**AIGC, "Label": "3"}), "suspected"),
        (json.dumps({"Label": "1"}), None),  # a bare Label is not the standard's JSON
        (json.dumps({**AIGC, "Label": "9"}), None),
        ("AIGC", None),
    ],
)
def test_the_aigc_label_follows_gb_45438(value: str, level: str | None) -> None:
    assert um.aigc_label(value) == level


@pytest.mark.parametrize(
    ("packet", "expected"),
    [
        (xmp(description(f'Iptc4xmpExt:DigitalSourceType="{IPTC}trainedAlgorithmicMedia"')), "fully"),
        (xmp(description(children="<Iptc4xmpExt:DigitalSourceType>TrainedAlgorithmicMedia</Iptc4xmpExt:DigitalSourceType>")), "fully"),
        (xmp(description(f'Iptc4xmpExt:DigitalSourceType="{IPTC}compositeWithTrainedAlgorithmicMedia"')), "partly"),
        (xmp(description('Iptc4xmpExt:AISystemUsed="Some model"')), "partly"),
        (xmp(description(children=f"<TC260:AIGC>{json.dumps(AIGC)}</TC260:AIGC>")), "fully"),
        (xmp(description(f'Iptc4xmpExt:DigitalSourceType="{IPTC}digitalCapture"')), None),
        # the same term outside the IPTC namespace is not the IPTC property
        (xmp('<rdf:Description xmlns:o="urn:other" o:DigitalSourceType="trainedAlgorithmicMedia"/>'), None),
        ("<x:xmpmeta><unclosed></x:xmpmeta>", None),
    ],
)  # fmt: skip
def test_xmp_labels(packet: str, expected: str | None) -> None:
    found = list(um.xmp_labels(packet))
    assert (found[0].level if found else None) == expected


def test_xmp_entity_expansion_is_refused() -> None:
    bomb = (
        '<?xml version="1.0"?><!DOCTYPE x [<!ENTITY a "aaaaaaaaaa">'
        '<!ENTITY b "&a;&a;&a;&a;&a;&a;&a;&a;&a;&a;">]>'
        '<x:xmpmeta xmlns:x="adobe:ns:meta/">&b;</x:xmpmeta>'
    )
    assert list(um.xmp_labels(bomb)) == []


# ---------------------------------------------------------------- the pass on files


@pytest.mark.parametrize(
    ("data", "signal", "where"),
    [
        (png(parameters=A1111), "generation_parameters", "png:parameters"),
        (png(prompt=json.dumps(COMFY)), "generation_parameters", "png:prompt"),
        (png(invokeai_metadata="{}"), "generation_parameters", "png:invokeai_metadata"),
        (png(Software="NovelAI"), "generation_parameters", "png:Software"),
        (png(AIGC=json.dumps(AIGC)), "aigc_label", "png:AIGC"),
        (png(**{"XML:com.adobe.xmp": xmp(description(f'Iptc4xmpExt:DigitalSourceType="{IPTC}trainedAlgorithmicMedia"'))}), "iptc_digital_source_type", "xmp"),
        (jpeg(xmp=xmp(description(f'Iptc4xmpExt:DigitalSourceType="{IPTC}trainedAlgorithmicMedia"'))), "iptc_digital_source_type", "xmp"),
        (jpeg(make="Black Forest Labs", software="AI generated;txt2img;flux"), "vendor_exif", "exif:Make"),
        (jpeg(make="Ideogram AI"), "vendor_exif", "exif:Make"),
        (jpeg(comment=b"UNICODE\x00" + A1111.encode("utf-16-be")), "generation_parameters", "exif:UserComment"),
    ],
)  # fmt: skip
def test_ai_labels_are_found_where_tools_write_them(data: bytes, signal: str, where: str) -> None:
    result = run(data)
    assert result.score == um.SCORES["fully"]
    labels = cast(list[dict[str, str]], result.evidence["labels"])
    assert {"signal": signal, "where": where} in [
        {"signal": label["signal"], "where": label["where"]} for label in labels
    ]
    json.dumps(dict(result.evidence))


def test_the_strongest_label_decides_the_score() -> None:
    packet = xmp(description(f'Iptc4xmpExt:DigitalSourceType="{IPTC}compositeSynthetic"'))
    assert run(jpeg(xmp=packet)).score == um.SCORES["partly"]
    assert run(jpeg(xmp=packet, make="Ideogram AI")).score == um.SCORES["fully"]
    assert run(png(AIGC=json.dumps({**AIGC, "Label": "3"}))).score == um.SCORES["suspected"]


def test_a_camera_or_a_plain_file_is_an_abstention() -> None:
    camera = jpeg(
        make="Canon",
        software="Adobe Photoshop 7.0",
        comment=b"ASCII\x00\x00\x00Holiday by the sea",
        xmp=xmp(description(f'Iptc4xmpExt:DigitalSourceType="{IPTC}digitalCapture"')),
    )
    for data in (camera, png(), jpeg(), png(parameters="my holiday photo")):
        result = run(data)
        assert result.abstained
        assert result.abstain_reason == "no AI label in the metadata"


def test_an_unreadable_file_is_an_abstention() -> None:
    assert um.labels(b"not an image") is None


def test_the_scores_stay_below_a_valid_c2pa_declaration() -> None:
    assert um.SCORES["fully"] > um.SCORES["partly"] > um.SCORES["suspected"] > 0.5
    assert um.SCORES["fully"] <= 0.95


def test_the_pass_reads_only_the_file_bytes() -> None:
    meta = um.UnsignedMetadata.meta
    assert (meta.id, meta.family, meta.inputs) == (
        "unsigned_metadata",
        Family.PROVENANCE,
        {Input.FILE_BYTES},
    )
    assert not meta.needs_network
