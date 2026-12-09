"""C2PA manifest validation: what a signed manifest says about how the image was made.

Checklist rank 6, issue #12 (``docs/survey/provenance.md``). The embedded C2PA manifest store is
read and validated with c2pa-python (MIT OR Apache-2.0, a wrapper around c2pa-rs), offline:
remote manifest fetch and OCSP are off, and signers are checked against the official C2PA Trust
List, vendored in ``third_party/c2pa-trust-list`` (CC-BY-4.0, commit dd91e68).

A manifest *declares AI* when one of its actions carries a GenAI ``digitalSourceType``, the set
the C2PA Conformance Task Force's signal rubrics use (``globals-signals.yml``):
``trainedAlgorithmicMedia``, ``compositeWithTrainedAlgorithmicMedia``, ``compositeSynthetic``
and C2PA's ``trainedAlgorithmicData``. The image is *fully generated* when the ``c2pa.created``
action it descends from (in the active manifest, or through ``parentOf`` ingredients) carries
``trainedAlgorithmicMedia`` or ``trainedAlgorithmicData``, and *partly generated* when any
manifest of the store declares AI otherwise.

Scores, set from the design (``docs/survey/top15.md`` rank 6), never from ``val``:

=============================  ========  ===========================  =========
Declaration                    trusted   valid, signer not trusted    invalid
=============================  ========  ===========================  =========
fully generated                0.99      0.98                         0.95
partly generated               0.90      0.88                         0.85
=============================  ========  ===========================  =========

An invalid manifest (the bytes changed after signing, an expired certificate, ...) still records
what its signer declared, so it scores a little lower rather than not at all. The pass abstains
on everything else: no manifest, a manifest it cannot read, or a manifest that declares no AI. A
missing manifest never means "real", and a camera's signature never lowers P(AI) (decided on
2026-12-04): such signers are reported in the evidence of the abstention.
"""

from __future__ import annotations

import io
import json
from collections.abc import Iterator, Mapping
from functools import cache
from pathlib import Path
from typing import Any, Final, cast

from mpaid.image import LoadedImage
from mpaid.passes.base import Family, Input, PassMeta, PassResult

_IPTC: Final = "http://cv.iptc.org/newscodes/digitalsourcetype/"
FULLY_GENERATED: Final = frozenset(
    {_IPTC + "trainedAlgorithmicMedia", "http://c2pa.org/digitalsourcetype/trainedAlgorithmicData"}
)
GENAI_SOURCE_TYPES: Final = FULLY_GENERATED | {
    _IPTC + "compositeWithTrainedAlgorithmicMedia",
    _IPTC + "compositeSynthetic",
}
"""The ``$genai_dst_types`` of the C2PA signal rubrics (conformance-public, commit dd91e68)."""

SCORES: Final[Mapping[tuple[str, str], float]] = {
    ("fully", "trusted"): 0.99,
    ("fully", "valid"): 0.98,
    ("fully", "invalid"): 0.95,
    ("partly", "trusted"): 0.90,
    ("partly", "valid"): 0.88,
    ("partly", "invalid"): 0.85,
}

TRUST_LIST_DIR: Final = "c2pa-trust-list"
TRUST_LIST: Final = "C2PA-TRUST-LIST.pem"
MAX_FAILURES: Final = 10
"""At most this many validation failure codes go into the evidence."""


def trust_list_path() -> Path:
    """The vendored C2PA Trust List: inside the installed package, else in the repository."""
    here = Path(__file__).resolve()
    for candidate in (
        here.parents[1] / "_third_party" / TRUST_LIST_DIR / TRUST_LIST,  # a built wheel
        here.parents[3] / "third_party" / TRUST_LIST_DIR / TRUST_LIST,  # the source tree
    ):
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(f"{TRUST_LIST} not found next to the package or in third_party/")


def settings(trust_anchors: str) -> dict[str, object]:
    """c2pa-rs settings: validate offline against ``trust_anchors`` (PEM)."""
    return {
        "verify": {"remote_manifest_fetch": False, "ocsp_fetch": False, "verify_trust": True},
        "trust": {"trust_anchors": trust_anchors},
    }


def _actions(manifest: Mapping[str, object]) -> Iterator[Mapping[str, object]]:
    for assertion in cast(list[Mapping[str, object]], manifest.get("assertions") or []):
        if str(assertion.get("label", "")).startswith("c2pa.actions"):
            data = cast(Mapping[str, object], assertion.get("data") or {})
            yield from cast(list[Mapping[str, object]], data.get("actions") or [])


def inception(store: Mapping[str, object]) -> str | None:
    """The ``digitalSourceType`` of the ``c2pa.created`` action the image descends from.

    Starts at the active manifest and, while a manifest has no ``c2pa.created`` action, follows
    its ``parentOf`` ingredient: the asset's earlier state, which the C2PA specification makes
    the only parent (a ``componentOf`` ingredient is a part, not the whole).
    """
    manifests = cast(Mapping[str, Mapping[str, object]], store.get("manifests") or {})
    label: object = store.get("active_manifest")
    seen: set[str] = set()
    while isinstance(label, str) and label in manifests and label not in seen:
        seen.add(label)
        manifest = manifests[label]
        for action in _actions(manifest):
            if action.get("action") == "c2pa.created":
                source = action.get("digitalSourceType")
                return str(source) if source else None
        parents = [
            ingredient.get("active_manifest")
            for ingredient in cast(list[Mapping[str, object]], manifest.get("ingredients") or [])
            if ingredient.get("relationship") == "parentOf"
        ]
        label = parents[0] if parents else None
    return None


def declaration(store: Mapping[str, object]) -> str | None:
    """``"fully"``, ``"partly"`` or None: how much of the image the manifest store says is AI."""
    if inception(store) in FULLY_GENERATED:
        return "fully"
    manifests = cast(Mapping[str, Mapping[str, object]], store.get("manifests") or {})
    for manifest in manifests.values():
        for action in _actions(manifest):
            if action.get("digitalSourceType") in GENAI_SOURCE_TYPES:
                return "partly"
    return None


def validity(state: str | None) -> str:
    """c2pa-rs's validation state as ``"trusted"``, ``"valid"`` or ``"invalid"``."""
    return {"Trusted": "trusted", "Valid": "valid"}.get(state or "", "invalid")


def evidence(store: Mapping[str, object], state: str | None) -> dict[str, object]:
    """What the active manifest says, for the report: signer, generator, source types, failures."""
    manifests = cast(Mapping[str, Mapping[str, object]], store.get("manifests") or {})
    active = manifests.get(str(store.get("active_manifest", "")), {})
    signature = cast(Mapping[str, object], active.get("signature_info") or {})
    generators = cast(list[Mapping[str, object]], active.get("claim_generator_info") or [])
    sources = sorted(
        {
            str(a["digitalSourceType"]).rsplit("/", 1)[-1]
            for m in manifests.values()
            for a in _actions(m)
            if a.get("digitalSourceType")
        }
    )
    results = cast(Mapping[str, object], store.get("validation_results") or {})
    active_results = cast(Mapping[str, object], results.get("activeManifest") or {})
    failures = sorted(
        {
            str(f.get("code"))
            for f in cast(list[Mapping[str, object]], active_results.get("failure") or [])
        }
    )
    return {
        "signer": str(signature.get("issuer") or signature.get("common_name") or ""),
        "generator": ", ".join(str(g.get("name", "")) for g in generators)
        or str(active.get("claim_generator") or ""),
        "source_types": sources,
        "validation": validity(state),
        "failures": failures[:MAX_FAILURES],
        "manifests": len(manifests),
    }


def _lib() -> Any:
    """c2pa-python, which ships no type information: the one untyped boundary of this pass."""
    import c2pa  # pyright: ignore[reportMissingTypeStubs]

    return c2pa


@cache
def _context(anchors: str) -> Any:
    lib = _lib()
    return lib.Context(lib.Settings.from_dict(settings(anchors)))


class C2PA:
    """P(AI) from an embedded C2PA manifest that declares generative AI; abstains otherwise."""

    meta: Final = PassMeta(
        id="c2pa",
        version="1",
        family=Family.PROVENANCE,
        license="MIT OR Apache-2.0",
        inputs=frozenset({Input.FILE_BYTES}),
    )

    def __init__(self, *, trust_anchors: str | None = None) -> None:
        """``trust_anchors`` (PEM) replaces the vendored C2PA Trust List, for tests."""
        self._anchors = trust_anchors

    def _trust(self) -> str:
        if self._anchors is None:
            self._anchors = trust_list_path().read_text(encoding="ascii")
        return self._anchors

    def read(self, data: bytes) -> tuple[dict[str, object], str | None] | None:
        """The manifest store as JSON and its validation state, or None when there is none."""
        lib = _lib()
        try:
            with lib.Reader(None, io.BytesIO(data), None, _context(self._trust())) as reader:
                store = cast(dict[str, object], json.loads(str(reader.json())))
                state: object = reader.get_validation_state()
                return store, None if state is None else str(state)
        except lib.C2paError.ManifestNotFound:
            return None

    def run(self, image: LoadedImage) -> PassResult:
        try:
            found = self.read(image.data)
        except _lib().C2paError as error:
            text = str(error).splitlines()[0][:120] if str(error) else type(error).__name__
            return self.meta.abstain(f"unreadable C2PA data: {text}")
        if found is None:
            return self.meta.abstain("no C2PA manifest")
        store, state = found
        facts = evidence(store, state)
        level = declaration(store)
        if level is None:
            return self.meta.abstain("C2PA manifest without an AI declaration", evidence=facts)
        return self.meta.result(SCORES[(level, validity(state))], evidence={**facts, "ai": level})
