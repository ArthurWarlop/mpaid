"""``mpaid.report.html``: the scan report is self-contained, escaped and complete."""

from __future__ import annotations

import io
from pathlib import Path
from typing import Any

from PIL import Image

from mpaid.report import html


def _report() -> dict[str, Any]:
    hostile = '"><script>alert(1)</script><img src=x onerror=alert(2)>'
    return {
        "mpaid": "0.1.0",
        "fusion": {"id": "stacker", "version": "2"},
        "images": [
            {
                "path": f"photos/{hostile}.jpg",
                "sha256": "a" * 64,
                "verdict": "ai",
                "score": 0.97,
                "evidence": {
                    "regime": "large",
                    "votes": ["cure", "dda"],
                    "short_circuit": ["c2pa"],
                    "pixel_p_ai": 0.91,
                },
                "passes": {
                    "c2pa": {
                        "version": "1",
                        "score": 1.0,
                        "abstain_reason": None,
                        "evidence": {"claim_generator": hostile},
                        "runtime_ms": 3.2,
                    },
                    "dda": {
                        "version": "1",
                        "score": None,
                        "abstain_reason": "too small",
                        "evidence": {},
                        "runtime_ms": 0.1,
                    },
                },
                "error": None,
                "runtime_ms": 120.0,
            },
            {"path": "b.png", "verdict": "real", "score": 0.02, "evidence": {}, "passes": {}},
            {"path": "c.txt", "verdict": "error", "score": None, "error": "not an image"},
        ],
    }


def test_the_report_escapes_everything_an_image_can_carry() -> None:
    page = html.render(_report(), created="2026-12-20T12:00:00+01:00")
    assert "<script" not in page
    assert "<img src=x" not in page
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in page
    assert f'content="{html.CSP}"' in page
    assert "default-src 'none'" in html.CSP
    assert "http://" not in page
    assert "https://" not in page


def test_the_report_shows_verdicts_reasons_and_passes() -> None:
    page = html.render(_report(), created="2026-12-20T12:00:00+01:00")
    assert "3 image(s): 1 ai, 1 real, 1 unreadable" in page
    assert "fusion stacker v2" in page
    assert '<span class="badge ai">AI</span>' in page
    assert "97.0%" in page
    assert "Decided by C2PA Content Credentials" in page
    assert "voting AI (one per architecture family): cure, dda." in page
    assert "0.1 s" in page
    assert "abstained: too small" in page
    assert "Could not be read: not an image." in page
    assert page.count('class="card"') == 3


def test_thumbnails_are_small_embedded_jpegs(tmp_path: Path) -> None:
    buffer = io.BytesIO()
    Image.new("RGB", (800, 400), (10, 120, 200)).save(buffer, "PNG")
    (tmp_path / "x.png").write_bytes(buffer.getvalue())
    (tmp_path / "bad.png").write_bytes(b"not an image")
    uri = html.thumbnail(tmp_path / "x.png")
    assert uri is not None
    assert uri.startswith("data:image/jpeg;base64,")
    assert html.thumbnail(tmp_path / "bad.png") is None
    page = html.render(_report(), created="now", thumbnails=[uri, None, None])
    assert page.count(uri) == 2  # the summary table and the card
