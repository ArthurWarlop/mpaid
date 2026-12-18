"""The detection check of a pull request, run by CI on the reference Mac (``docs/PLAN.md`` §6).

Usage (from the repository root of the pull request's checkout):

    uv run python scripts/ci_detection.py --base REF [--base-name NAME] [--work DIR]
        [--runtime-justified]
    uv run python scripts/ci_detection.py --changes-only --base REF

For every pass of ``mpaid.passes.registry.DEFAULT`` and every fusion of
``mpaid.fusion.registry.DEFAULT`` whose version differs from ``REF``'s (a fusion is evaluated
from its components' cached results, so they must be in the score cache):

1. Score it on ``val`` (robust, clean and metadata tracks) through the score cache, with the
   variant and abstention score its committed robust report names; images not yet cached are
   run on this machine.
2. Check that the reports committed in the pull request (``results/eval/<pass>/``) are exactly
   the ones this gives: so that the leaderboard, built from them, is reproducible.
3. Run the merge gate (``scripts/gate.py``) against the version ``REF`` evaluates, read from the
   score cache only (its scores have to be there already, as they are once ``REF``'s reports were
   made on this machine). A pass ``REF`` does not evaluate enters as a new baseline, ungated. A
   fusion gets the fusion rule (``--fusion``, all three tracks); a fusion ``REF`` does not
   evaluate is gated against the best pass of ``REF`` (highest macro TPR at 1% FPR in its
   committed robust report, among the default passes whose version is unchanged). Datasets that
   either side's reports leave out (contamination) are left out of the gate.

Writes ``<work>/comment.md``, the comment CI posts on the pull request, and exits 1 when a
report differs or a gate fails, unless the failure is a recorded exception
(``results/gate-exceptions.json``, ``mpaid.eval.ci``). ``--changes-only`` prints ``true`` or ``false``: whether the
files changed since ``REF`` can change a score (``mpaid.eval.ci.DETECTION_PATHS``).
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
from collections.abc import Mapping
from pathlib import Path
from types import ModuleType
from typing import cast

from mpaid.eval import ci
from mpaid.fusion import registry as fusions
from mpaid.passes import registry

REPO = Path(__file__).resolve().parent.parent
SPLIT = "val"
GIT = shutil.which("git") or "git"
TRACKS = ("robust", "clean", "metadata")

_VERSIONS = (
    "import json\n"
    "from mpaid.passes import registry\n"
    "out = {p: registry.load_pass(p).meta.version for p in registry.DEFAULT}\n"
    "try:\n"
    "    from mpaid.fusion import registry as fusions\n"
    "except ImportError:  # a base branch from before fusions\n"
    "    fusions = None\n"
    "if fusions is not None:\n"
    "    out.update({f: fusions.load_fusion(f).meta.version for f in fusions.DEFAULT})\n"
    "print(json.dumps(out))\n"
)


def _git(*args: str) -> str:
    return subprocess.run(  # noqa: S603 - fixed argument list, no shell
        [GIT, *args], cwd=REPO, check=True, capture_output=True, text=True
    ).stdout


def changed_files(base: str) -> list[str]:
    return _git("diff", "--name-only", f"{base}...HEAD").split()


def head_versions() -> dict[str, str]:
    versions = {p: registry.load_pass(p).meta.version for p in registry.DEFAULT}
    versions.update({f: fusions.load_fusion(f).meta.version for f in fusions.DEFAULT})
    return versions


def base_versions(base: str, work: Path) -> dict[str, str]:
    """The default passes and fusions and their versions at ``base``, from its own ``src/``."""
    archive = work / "base-src.tar"
    with archive.open("wb") as handle:
        subprocess.run([GIT, "archive", base, "src"], cwd=REPO, check=True, stdout=handle)  # noqa: S603
    target = work / "base"
    with tarfile.open(archive) as tar:
        tar.extractall(target, filter="data")
    env = {**os.environ, "PYTHONPATH": str(target / "src")}
    out = subprocess.run(  # noqa: S603 - fixed argument list, no shell
        [sys.executable, "-c", _VERSIONS], env=env, check=True, capture_output=True, text=True
    ).stdout
    return {str(k): str(v) for k, v in json.loads(out).items()}


def _run_eval() -> ModuleType:
    spec = importlib.util.spec_from_file_location("run_eval", REPO / "scripts" / "run_eval.py")
    if spec is None or spec.loader is None:
        raise ImportError("scripts/run_eval.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _report(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def _evaluate(
    run_eval: ModuleType, spec: str, tracks: tuple[str, ...], out: Path, common: list[str]
) -> bool:
    """``make eval`` of one pass version; False (with the error printed) when it fails."""
    try:
        return run_eval.main(["--pass", spec, "--track", *tracks, "--out", str(out), *common]) == 0
    except Exception as error:  # a cache miss of an old version, a missing weight file, ...
        print(f"{spec}: {type(error).__name__}: {error}", file=sys.stderr)
        return False


def _excluded(report: dict[str, object]) -> list[str]:
    excluded = report.get("excluded_datasets") or []
    return [str(d) for d in excluded] if isinstance(excluded, list) else []


def _common(report: dict[str, object], work: Path) -> list[str]:
    """``run_eval`` arguments that reproduce a committed report's configuration."""
    common = [
        "--split",
        SPLIT,
        "--variant",
        str(report.get("variant", "")),
        "--scores",
        "--scores-dir",
        str(work / "scores"),
    ]
    abstain = report.get("abstain_as")
    if abstain is not None:
        common += ["--abstain-as", str(abstain)]
    if excluded := _excluded(report):
        common += ["--exclude", *excluded]
    return common


def best_pass(unchanged: Mapping[str, str]) -> tuple[str, str] | None:
    """The default pass (id, version) with the best committed primary metric, or None."""
    best: tuple[float, str, str] | None = None
    for pass_id, version in unchanged.items():
        if fusions.is_fusion(pass_id):
            continue
        path = REPO / "results" / "eval" / pass_id / f"{SPLIT}-robust.json"
        if not path.is_file():
            continue
        report = _report(path)
        summary = report.get("summary")
        if not isinstance(summary, dict) or str(report.get("pass_version")) != version:
            continue
        macro = cast(dict[str, dict[str, float]], summary)["macro_tpr_at_1pct_fpr"]["value"]
        if best is None or macro > best[0]:
            best = (float(macro), pass_id, version)
    return None if best is None else (best[1], best[2])


def base_report_dir(base_dir: Path, base_id: str, old: str) -> Path:
    """Where ``run_eval`` wrote the baseline's reports: under ``id@version`` when that version is
    read from the score cache (an older version of a changed pass), under the bare id when it is
    the current one (the best unchanged pass a new fusion is gated against)."""
    cached = base_dir / old
    return cached if cached.is_dir() else base_dir / base_id


def check_pass(
    change: ci.Change,
    work: Path,
    *,
    runtime_justified: bool,
    unchanged: Mapping[str, str] | None = None,
) -> ci.Outcome:
    """``unchanged``: the default passes whose version the pull request keeps (id -> version)."""
    run_eval = _run_eval()
    committed_dir = REPO / "results" / "eval" / change.pass_id
    robust = committed_dir / f"{SPLIT}-robust.json"
    if not robust.is_file():
        return ci.Outcome(change, (f"{robust.relative_to(REPO)}: not committed",), None, False)
    committed = _report(robust)
    variant = str(committed.get("variant", ""))
    common = _common(committed, work)
    is_fusion = fusions.is_fusion(change.pass_id)

    fresh_dir = work / "eval"
    if not _evaluate(run_eval, change.pass_id, TRACKS, fresh_dir, common):
        return ci.Outcome(change, ("make eval failed on this version",), None, False)
    differences: list[str] = []
    for track in TRACKS:
        name = f"{SPLIT}-{track}.json"
        if not (committed_dir / name).is_file():
            differences.append(f"{track}: no committed report")
            continue
        found = ci.report_differences(
            _report(committed_dir / name), _report(fresh_dir / change.pass_id / name)
        )
        differences += [f"{track}: {d}" for d in found]

    # The baseline: this detector's version on the base branch, or for a new fusion the best pass.
    note = ""
    if change.base is not None:
        base_id, base_version, base_common = change.pass_id, change.base, common
        base_variant = variant
    elif is_fusion and (best := best_pass(unchanged or {})) is not None:
        base_id, base_version = best
        report = _report(REPO / "results" / "eval" / base_id / f"{SPLIT}-robust.json")
        base_common = _common(report, work)
        base_variant = str(report.get("variant", ""))
        note = (
            f"A new fusion: gated against `{base_id}` version `{base_version}`, the best pass of"
            " the base branch on the primary metric."
        )
    else:
        return ci.Outcome(change, tuple(differences), None, None)

    old = f"{base_id}@{base_version}"
    base_dir = work / "eval-base"
    gate_tracks = TRACKS if is_fusion else ("robust", "clean")
    if not _evaluate(run_eval, old, gate_tracks, base_dir, base_common):
        return ci.Outcome(change, (*differences, f"{old}: not in the score cache"), None, False)
    base_robust = _report(base_report_dir(base_dir, base_id, old) / f"{SPLIT}-robust.json")
    excluded = sorted(set(_excluded(committed)) | set(_excluded(base_robust)))

    def scores(detector: str, version: str, variant_: str, track: str) -> str:
        path = run_eval.scores_path(work / "scores", SPLIT, detector, version, variant_, track)
        return str(path)

    def pair(track: str) -> list[str]:
        return [
            scores(base_id, base_version, base_variant, track),
            scores(change.pass_id, change.head, variant, track),
        ]

    runtime = [
        str(base_robust.get("runtime_ms_median")),
        str(_report(fresh_dir / change.pass_id / f"{SPLIT}-robust.json").get("runtime_ms_median")),
    ]
    gate_out = work / "gate" / change.pass_id
    robust_pair, clean_pair = pair("robust"), pair("clean")
    command = [
        sys.executable,
        str(REPO / "scripts" / "gate.py"),
        "--baseline", robust_pair[0],
        "--candidate", robust_pair[1],
        "--clean-baseline", clean_pair[0],
        "--clean-candidate", clean_pair[1],
        "--out", str(gate_out),
    ]  # fmt: skip
    if is_fusion:
        metadata_pair = pair("metadata")
        command += [
            "--fusion",
            "--metadata-baseline", metadata_pair[0],
            "--metadata-candidate", metadata_pair[1],
        ]  # fmt: skip
    if excluded:
        command += ["--exclude", *excluded]
    if "None" not in runtime:
        command += ["--runtime", *runtime]
    if runtime_justified:
        command.append("--runtime-justified")
    result = subprocess.run(command, cwd=REPO, capture_output=True, text=True)  # noqa: S603
    if result.returncode not in (0, 1) or not (gate_out / "gate.md").is_file():
        print(result.stdout, result.stderr, file=sys.stderr)
        return ci.Outcome(change, (*differences, "the gate script crashed"), None, False)
    markdown = (gate_out / "gate.md").read_text(encoding="utf-8")
    if note:
        markdown = f"{note}\n\n{markdown}"
    passed = result.returncode == 0
    exception = None
    if not passed:
        gate = json.loads((gate_out / "gate.json").read_text(encoding="utf-8"))
        covering = [e for e in ci.load_exceptions(REPO / ci.EXCEPTIONS) if e.covers(change, gate)]
        exception = covering[0] if covering else None
    return ci.Outcome(change, tuple(differences), markdown, passed, exception)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--base", required=True, help="the base branch's ref, e.g. origin/main")
    parser.add_argument("--base-name", default=None, help="how the comment names the base")
    parser.add_argument("--work", type=Path, default=None)
    parser.add_argument("--runtime-justified", action="store_true")
    parser.add_argument("--changes-only", action="store_true")
    args = parser.parse_args(argv)

    if args.changes_only:
        print("true" if ci.changes_detection(changed_files(args.base)) else "false")
        return 0

    work: Path = args.work or Path(tempfile.mkdtemp(prefix="mpaid-ci-"))
    work.mkdir(parents=True, exist_ok=True)
    base, head = base_versions(args.base, work), head_versions()
    changes = ci.changed_passes(base, head)
    unchanged = {p: v for p, v in head.items() if base.get(p) == v}
    print("changed passes:", [f"{c.pass_id} {c.base} -> {c.head}" for c in changes], flush=True)
    outcomes = [
        check_pass(c, work, runtime_justified=args.runtime_justified, unchanged=unchanged)
        for c in changes
    ]
    base_name = args.base_name or args.base
    text = ci.comment(outcomes, base_ref=base_name, commit=_git("rev-parse", "HEAD").strip())
    (work / "comment.md").write_text(text, encoding="utf-8")
    print(text)
    return 0 if all(o.passed for o in outcomes) else 1


if __name__ == "__main__":
    sys.exit(main())
