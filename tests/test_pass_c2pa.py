"""Tests for the C2PA manifest pass (issue #12): offline, with manifests signed in the test."""

from __future__ import annotations

import datetime as dt
import io
import json
from typing import Any

import pytest
from PIL import Image

from mpaid.image import load_image
from mpaid.passes import c2pa_manifest as cm
from mpaid.passes.base import Family, Input

IPTC = "http://cv.iptc.org/newscodes/digitalsourcetype/"


def store(manifests: dict[str, Any], active: str = "m1", **extra: Any) -> dict[str, Any]:
    return {"active_manifest": active, "manifests": manifests, **extra}


def manifest(*actions: tuple[str, str | None], ingredients: list[Any] | None = None) -> Any:
    listed = [{"action": a, **({"digitalSourceType": IPTC + d} if d else {})} for a, d in actions]
    return {
        "assertions": [{"label": "c2pa.actions.v2", "data": {"actions": listed}}],
        "ingredients": ingredients or [],
    }


def parent(label: str, relationship: str = "parentOf") -> dict[str, str]:
    return {"relationship": relationship, "active_manifest": label}


@pytest.mark.parametrize(
    ("manifests", "expected"),
    [
        ({"m1": manifest(("c2pa.created", "trainedAlgorithmicMedia"))}, "fully"),
        ({"m1": manifest(("c2pa.created", "digitalCapture"))}, None),
        ({"m1": manifest(("c2pa.created", None))}, None),
        ({"m1": manifest(("c2pa.created", "compositeWithTrainedAlgorithmicMedia"))}, "partly"),
        ({"m1": manifest(("c2pa.created", "digitalCapture"), ("c2pa.edited", "compositeSynthetic"))}, "partly"),
        # opened from an AI-created parent, then resized: still fully generated
        ({"m1": manifest(("c2pa.opened", None), ("c2pa.resized", None), ingredients=[parent("m0")]), "m0": manifest(("c2pa.created", "trainedAlgorithmicMedia"))}, "fully"),
        # an AI image used as a component of a capture: partly
        ({"m1": manifest(("c2pa.created", "digitalCapture"), ingredients=[parent("m0", "componentOf")]), "m0": manifest(("c2pa.created", "trainedAlgorithmicMedia"))}, "partly"),
        # a cycle of parentOf links ends without a creation
        ({"m1": manifest(("c2pa.opened", None), ingredients=[parent("m0")]), "m0": manifest(("c2pa.opened", None), ingredients=[parent("m1")])}, None),
        ({}, None),
    ],
)  # fmt: skip
def test_the_declaration_follows_the_c2pa_signal_rubrics(
    manifests: dict[str, Any], expected: str | None
) -> None:
    assert cm.declaration(store(manifests)) == expected


def test_the_genai_source_types_are_the_rubrics() -> None:
    assert {s.rsplit("/", 1)[-1] for s in cm.GENAI_SOURCE_TYPES} == {
        "trainedAlgorithmicMedia",
        "compositeWithTrainedAlgorithmicMedia",
        "compositeSynthetic",
        "trainedAlgorithmicData",
    }


def test_scores_rank_fully_above_partly_and_validity_within_each() -> None:
    order = [cm.SCORES[(level, v)] for level in ("fully", "partly") for v in ("trusted", "valid", "invalid")]  # fmt: skip
    assert order == sorted(order, reverse=True)
    assert min(order) > 0.5


def test_evidence_names_signer_generator_sources_and_failures() -> None:
    m = manifest(("c2pa.created", "trainedAlgorithmicMedia"))
    m["signature_info"] = {"issuer": "Example Inc."}
    m["claim_generator_info"] = [{"name": "Example API"}]
    results = {"activeManifest": {"failure": [{"code": "signingCredential.untrusted"}]}}
    facts = cm.evidence(store({"m1": m}, validation_results=results), "Valid")
    assert facts == {
        "signer": "Example Inc.",
        "generator": "Example API",
        "source_types": ["trainedAlgorithmicMedia"],
        "validation": "valid",
        "failures": ["signingCredential.untrusted"],
        "manifests": 1,
    }
    json.dumps(facts)


def test_validation_is_offline_and_checks_trust() -> None:
    config: Any = cm.settings("PEM")
    assert config["verify"] == {
        "remote_manifest_fetch": False,
        "ocsp_fetch": False,
        "verify_trust": True,
    }
    assert config["trust"] == {"trust_anchors": "PEM"}


def test_the_vendored_trust_list_holds_certificates() -> None:
    text = cm.trust_list_path().read_text(encoding="ascii")
    assert text.count("-----BEGIN CERTIFICATE-----") >= 10


def test_the_pass_reads_only_the_file_bytes() -> None:
    meta = cm.C2PA.meta
    assert (meta.id, meta.family, meta.inputs) == ("c2pa", Family.PROVENANCE, {Input.FILE_BYTES})
    assert not meta.needs_network


# ---------------------------------------------------------------- with c2pa-python


def jpeg(color: tuple[int, int, int] = (120, 30, 200)) -> bytes:
    out = io.BytesIO()
    Image.new("RGB", (64, 48), color).save(out, "JPEG")
    return out.getvalue()


@pytest.fixture(scope="module")
def signing() -> tuple[Any, bytes]:
    """A c2pa Signer from a throwaway ES256 chain made here, and its root certificate (PEM)."""
    c2pa = pytest.importorskip("c2pa")
    from cryptography import x509
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import ec
    from cryptography.x509.oid import ExtendedKeyUsageOID, NameOID

    def name(cn: str) -> x509.Name:
        return x509.Name(
            [
                x509.NameAttribute(NameOID.COMMON_NAME, cn),
                x509.NameAttribute(NameOID.ORGANIZATION_NAME, "MPAID tests"),
            ]
        )

    now = dt.datetime.now(dt.UTC)

    def builder(subject: str, issuer: x509.Name, key: Any) -> x509.CertificateBuilder:
        return (
            x509.CertificateBuilder()
            .subject_name(name(subject))
            .issuer_name(issuer)
            .public_key(key.public_key())
            .serial_number(x509.random_serial_number())
            .not_valid_before(now - dt.timedelta(days=1))
            .not_valid_after(now + dt.timedelta(days=30))
        )

    ca_key = ec.generate_private_key(ec.SECP256R1())
    ca = (
        builder("Test CA", name("Test CA"), ca_key)
        .add_extension(x509.BasicConstraints(ca=True, path_length=0), critical=True)
        .add_extension(
            x509.KeyUsage(False, False, False, False, False, True, True, False, False),
            critical=True,
        )
        .sign(ca_key, hashes.SHA256())
    )
    key = ec.generate_private_key(ec.SECP256R1())
    leaf = (
        builder("Test signer", ca.subject, key)
        .add_extension(x509.BasicConstraints(ca=False, path_length=None), critical=True)
        .add_extension(
            x509.KeyUsage(True, False, False, False, False, False, False, False, False),
            critical=True,
        )
        .add_extension(
            x509.ExtendedKeyUsage([ExtendedKeyUsageOID.EMAIL_PROTECTION]), critical=False
        )
        .add_extension(
            x509.AuthorityKeyIdentifier.from_issuer_public_key(ca_key.public_key()), critical=False
        )
        .add_extension(x509.SubjectKeyIdentifier.from_public_key(key.public_key()), critical=False)
        .sign(ca_key, hashes.SHA256())
    )
    pem = serialization.Encoding.PEM
    chain = leaf.public_bytes(pem) + ca.public_bytes(pem)
    private = key.private_bytes(
        pem, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()
    )
    signer = c2pa.Signer.from_info(c2pa.C2paSignerInfo(b"es256", chain, private, None))
    return signer, ca.public_bytes(pem)


def signed(signing: tuple[Any, bytes], source_type: str) -> bytes:
    import c2pa

    action = {"action": "c2pa.created", "digitalSourceType": IPTC + source_type}
    definition = {
        "claim_generator_info": [{"name": "mpaid-tests"}],
        "title": "test.jpg",
        "assertions": [{"label": "c2pa.actions.v2", "data": {"actions": [action]}}],
    }
    out = io.BytesIO()
    with c2pa.Builder(json.dumps(definition)) as manifest_builder:
        manifest_builder.sign(signing[0], "image/jpeg", io.BytesIO(jpeg()), out)
    return out.getvalue()


def test_an_image_without_a_manifest_is_an_abstention() -> None:
    pytest.importorskip("c2pa")
    result = cm.C2PA().run(load_image(jpeg()))
    assert result.abstained
    assert result.abstain_reason == "no C2PA manifest"


def test_a_signed_ai_declaration_scores_by_validity(signing: tuple[Any, bytes]) -> None:
    data = signed(signing, "trainedAlgorithmicMedia")
    untrusted = cm.C2PA().run(load_image(data))
    assert untrusted.score == cm.SCORES[("fully", "valid")]
    assert untrusted.evidence["failures"] == ["signingCredential.untrusted"]

    trusted = cm.C2PA(trust_anchors=signing[1].decode()).run(load_image(data))
    assert trusted.score == cm.SCORES[("fully", "trusted")]
    assert trusted.evidence["validation"] == "trusted"

    tampered = bytearray(data)
    tampered[-100] ^= 0xFF
    broken = cm.C2PA(trust_anchors=signing[1].decode()).run(load_image(bytes(tampered)))
    assert broken.score == cm.SCORES[("fully", "invalid")]
    assert "assertion.dataHash.mismatch" in list(broken.evidence["failures"])  # type: ignore[arg-type]


def test_a_camera_manifest_never_lowers_p_ai(signing: tuple[Any, bytes]) -> None:
    result = cm.C2PA().run(load_image(signed(signing, "digitalCapture")))
    assert result.abstained
    assert result.abstain_reason == "C2PA manifest without an AI declaration"
    assert result.evidence["signer"] == "MPAID tests"
