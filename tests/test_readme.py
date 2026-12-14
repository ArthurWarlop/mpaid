"""The README's generated blocks and what its hand-written parts say (mpaid.eval.readme)."""

from __future__ import annotations

import ast
import importlib
import re
from pathlib import Path
from typing import Any

import pytest

from mpaid.eval import figures, readme
from mpaid.fusion import registry as fusions
from mpaid.passes import registry as passes

REPO = Path(__file__).resolve().parents[1]
README = (REPO / "README.md").read_text()
FUSION = fusions.DEFAULT[0]


def _estimate(value: float) -> dict[str, Any]:
    return {"value": value, "low": value - 0.01, "high": value + 0.01}


def _row(detector: str, track: str, primary: float, ece: float = 0.1) -> dict[str, Any]:
    metrics = {
        "macro_tpr_at_1pct_fpr": _estimate(primary),
        "macro_tpr_seen": _estimate(primary + 0.05),
        "macro_tpr_unseen": _estimate(primary - 0.05),
        "ece": _estimate(ece),
    }
    return {
        "detector": detector,
        "track": track,
        "pass_version": "3",
        "benchmark_version": "9.9.9",
        "n": 1000 if track == "metadata" else 900,
        "metrics": metrics,
    }


def _table() -> list[dict[str, Any]]:
    scores = {
        "fuse": (0.50, 0.80),
        "a": (0.45, 0.60),
        "b": (0.30, 0.75),
        "c": (0.20, 0.20),
        "d": (0.10, 0.70),
        "e": (0.05, 0.65),
        "f": (0.02, 0.10),
    }
    return [
        _row(d, track, value, ece=0.05 if d == "fuse" else 0.3)
        for d, (robust, metadata) in scores.items()
        for track, value in (("robust", robust), ("clean", robust + 0.1), ("metadata", metadata))
    ]


def _tri(ai_rate_real: float) -> dict[str, dict[str, Any]]:
    rates = {key: _estimate(0.5) for key, _ in readme.VERDICT_ROWS}
    return {
        "metadata": {**rates, "ai_rate_real": _estimate(ai_rate_real)},
        "robust": {**rates, "ai_rate_real": _estimate(0.004), "coverage": _estimate(0.081)},
    }


def test_a_block_is_replaced_between_its_markers() -> None:
    text = "intro\n<!-- RESULTS:START -->\nold\n<!-- RESULTS:END -->\noutro\n"
    new = readme.replace_block(text, "RESULTS", "new\n")
    assert new == "intro\n<!-- RESULTS:START -->\nnew\n<!-- RESULTS:END -->\noutro\n"
    with pytest.raises(ValueError, match="RESULTS markers exactly once"):
        readme.replace_block("no markers", "RESULTS", "x")


def test_the_view_shows_the_fusion_its_pixel_passes_and_the_best_of_two_tracks() -> None:
    view = readme.View(_table(), "fuse", ["c", "missing"])
    # Top three on robust: a, b, c. Top three on metadata: b, d, e. c is also a pixel pass.
    assert view.shown == ["fuse", "a", "b", "c", "d", "e"]
    assert view.pixel == ["c"]
    assert view.version == "9.9.9"
    with pytest.raises(ValueError, match="no val report of the fusion"):
        readme.View(_table(), "absent", [])


def test_the_results_block_gives_every_number_with_its_interval() -> None:
    block = readme.results_block(readme.View(_table(), "fuse", ["c"]), datasets=7)
    assert "built from 7 public datasets" in block
    assert "benchmark 9.9.9" in block
    assert "| **fuse** (fusion `fuse` v3) | **50.0** [49.0, 51.0] |" in block
    assert "| a | 45.0 [44.0, 46.0] | 55.0 [54.0, 56.0] | 60.0 [59.0, 61.0] |" in block
    assert "| f |" not in block
    assert "900 to 1,000" in block
    assert "all 7 detectors" in block
    assert 'srcset="docs/assets/results-dark.svg"' in block


def test_the_findings_name_the_best_single_detector_of_each_track() -> None:
    block = readme.findings_block(readme.View(_table(), "fuse", ["c"]))
    assert "MPAID detects 50.0% of AI images. The best single detector, a, detects 45.0%." in block
    assert "MPAID detects 80.0%. The best single detector, b, detects 75.0%." in block
    assert "it detects 45.0% on the robust track and 75.0% on original files" in block
    assert "against 55.0% and 85.0%" in block
    assert "error is 0.05 and a's is 0.30" in block


@pytest.mark.parametrize(("rate", "side"), [(0.035, "above"), (0.008, "within")])
def test_the_verdict_note_says_which_side_of_the_target(rate: float, side: str) -> None:
    block = readme.verdicts_block(_tri(rate))
    assert (
        f'{100 * rate:.1f}% of real images receive the verdict "AI", {side} the 1% target' in block
    )
    assert "| Real images called AI (target: at most 1%) |" in block
    assert "91.9% of all images stay inconclusive" in block


def test_render_replaces_every_block() -> None:
    text = "".join(f"<!-- {b}:START -->\nSTALE\n<!-- {b}:END -->\n" for b in readme.BLOCKS)
    view = readme.View(_table(), "fuse", ["c"])
    out = readme.render(text, readme.blocks(view, _tri(0.02), 7))
    assert "STALE" not in out
    assert all(f"<!-- {b}:START -->" in out for b in readme.BLOCKS)


def test_the_figures_are_svg_in_both_themes() -> None:
    files = readme.figure_files(readme.View(_table(), "fuse", ["c"]))
    assert sorted(files) == [
        "docs/assets/pipeline-dark.svg",
        "docs/assets/pipeline-light.svg",
        "docs/assets/results-dark.svg",
        "docs/assets/results-light.svg",
    ]
    assert all(svg.startswith("<svg ") and svg.endswith("</svg>\n") for svg in files.values())
    assert ">50.0</text>" in files["docs/assets/results-light.svg"]
    assert "benchmark 9.9.9" in files["docs/assets/results-dark.svg"]


def test_the_chart_skips_a_missing_track_and_the_pipeline_counts_a_long_list() -> None:
    theme = figures.THEMES["light"]
    chart = figures.results_chart(
        theme, ["x", "y"], {"robust": [(50.0, 49.0, 51.0), None], "metadata": [None, None]}, "1.0.0"
    )
    assert chart.count('stroke-width="1.5"') == 1
    names = ["Community Forensics", "Another Detector", "A Third One"]
    assert "3 published detectors" in figures.pipeline(theme, names)
    assert "CuRe, DDA" in figures.pipeline(theme, ["CuRe", "DDA"])


# What the hand-written parts of the committed README say about the code.


def _section(title: str) -> str:
    match = re.search(rf"^## {re.escape(title)}\n(.*?)(?=^## )", README, re.DOTALL | re.MULTILINE)
    assert match, f"the README has no section {title!r}"
    return match.group(1)


def _components() -> list[str]:
    return [c.pass_id for c in fusions.load_fusion(FUSION).meta.components]


def test_the_passes_table_lists_every_registered_pass_with_its_role() -> None:
    rows = re.findall(r"^\| `([a-z0-9_]+)` \|.*\| (\w+) \|$", _section("Detection passes"), re.M)
    assert sorted(p for p, _ in rows) == sorted(passes.PASSES), "one row per registered pass"
    in_fusion = set(_components())
    wrong = [p for p, role in rows if (role == "Fusion") != (p in in_fusion)]
    assert not wrong, f"Role must be Fusion exactly for the default fusion's components: {wrong}"
    assert {role for _, role in rows} <= {"Fusion", "Benchmarked"}


def test_how_it_works_names_the_fusion_and_its_components() -> None:
    section = _section("How it works")
    missing = [p for p in [FUSION, *_components()] if f"`{p}`" not in section]
    assert not missing, f"the stage table must name {missing}"


def test_the_install_command_fetches_the_weights_the_fusion_needs() -> None:
    section = _section("Getting started")
    match = re.search(r"scripts/fetch_weights\.py (.+)", section)
    assert match
    files = {p: passes.weights_of(p) for p in _components()}
    assert set(match.group(1).split()) == {p for p, weights in files.items() if weights}
    size = sum({w.filename: w.size for ws in files.values() for w in ws}.values()) / 1e9
    stated = re.search(r"About (\d+) GB", section)
    assert stated
    assert int(stated.group(1)) == round(size), f"the weights take {size:.2f} GB"


def test_the_usage_example_matches_the_code() -> None:
    match = re.search(r"```python\n(.*?)```", _section("Getting started"), re.DOTALL)
    assert match
    tree = ast.parse(match.group(1))
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            assert node.module is not None
            module = importlib.import_module(node.module)
            for alias in node.names:
                assert hasattr(module, alias.name), f"{node.module} has no {alias.name}"
    assert f'load_fusion("{FUSION}")' in match.group(1)


@pytest.mark.parametrize("page", ["README.md", "docs/LEADERBOARD.md"])
def test_relative_links_point_at_files_that_exist(page: str) -> None:
    text = (REPO / page).read_text()
    links = re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'(?:src|srcset)="([^"]+)"', text)
    local = [link.split("#")[0] for link in links if not link.startswith(("http", "#"))]
    missing = sorted({link for link in local if not (REPO / page).parent.joinpath(link).exists()})
    assert not missing, f"{page} links to files that do not exist: {missing}"


def test_links_inside_the_readme_point_at_its_headings() -> None:
    headings = {
        re.sub(r"[^a-z0-9 -]", "", h.lower()).replace(" ", "-")
        for h in re.findall(r"^#{2,3} (.+)$", README, re.MULTILINE)
    }
    anchors = set(re.findall(r"\]\(#([^)]+)\)", README))
    assert anchors <= headings, f"no such heading: {sorted(anchors - headings)}"
