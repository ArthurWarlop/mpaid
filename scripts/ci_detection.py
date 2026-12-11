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
   made on this machine). A pass ``REF`` does not evaluate enters as a new baseline, ungated.

Writes ``<work>/comment.md``, the comment CI posts on the pull request, and exits 1 when a
report differs or a gate fails. ``--changes-only`` prints ``true`` or ``false``: whether the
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
from pathlib import Path
from types import ModuleType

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


def check_pass(change: ci.Change, work: Path, *, runtime_justified: bool) -> ci.Outcome:
    run_eval = _run_eval()
    committed_dir = REPO / "results" / "eval" / change.pass_id
    robust = committed_dir / f"{SPLIT}-robust.json"
    if not robust.is_file():
        return ci.Outcome(change, (f"{robust.relative_to(REPO)}: not committed",), None, False)
    committed = _report(robust)
    variant = str(committed.get("variant", ""))
    abstain = committed.get("abstain_as")
    common = [
        "--split",
        SPLIT,
        "--variant",
        variant,
        "--scores",
        "--scores-dir",
        str(work / "scores"),
    ]
    if abstain is not None:
        common += ["--abstain-as", str(abstain)]
    excluded = committed.get("excluded_datasets") or []
    if isinstance(excluded, list) and excluded:
        common += ["--exclude", *(str(d) for d in excluded)]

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

    if change.base is None:
        return ci.Outcome(change, tuple(differences), None, None)

    old = f"{change.pass_id}@{change.base}"
    base_dir = work / "eval-base"
    if not _evaluate(run_eval, old, ("robust", "clean"), base_dir, common):
        return ci.Outcome(change, (*differences, f"{old}: not in the score cache"), None, False)

    def scores(version: str, track: str) -> str:
        path = run_eval.scores_path(work / "scores", SPLIT, change.pass_id, version, variant, track)
        return str(path)

    runtime = [
        str(_report(base_dir / old / f"{SPLIT}-robust.json").get("runtime_ms_median")),
        str(_report(fresh_dir / change.pass_id / f"{SPLIT}-robust.json").get("runtime_ms_median")),
    ]
    gate_out = work / "gate" / change.pass_id
    command = [
        sys.executable,
        str(REPO / "scripts" / "gate.py"),
        "--baseline", scores(change.base, "robust"),
        "--candidate", scores(change.head, "robust"),
        "--clean-baseline", scores(change.base, "clean"),
        "--clean-candidate", scores(change.head, "clean"),
        "--out", str(gate_out),
    ]  # fmt: skip
    if "None" not in runtime:
        command += ["--runtime", *runtime]
    if runtime_justified:
        command.append("--runtime-justified")
    result = subprocess.run(command, cwd=REPO, capture_output=True, text=True)  # noqa: S603
    if result.returncode not in (0, 1) or not (gate_out / "gate.md").is_file():
        print(result.stdout, result.stderr, file=sys.stderr)
        return ci.Outcome(change, (*differences, "the gate script crashed"), None, False)
    markdown = (gate_out / "gate.md").read_text(encoding="utf-8")
    return ci.Outcome(change, tuple(differences), markdown, result.returncode == 0)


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
    changes = ci.changed_passes(base_versions(args.base, work), head_versions())
    print("changed passes:", [f"{c.pass_id} {c.base} -> {c.head}" for c in changes], flush=True)
    outcomes = [check_pass(c, work, runtime_justified=args.runtime_justified) for c in changes]
    base_name = args.base_name or args.base
    text = ci.comment(outcomes, base_ref=base_name, commit=_git("rev-parse", "HEAD").strip())
    (work / "comment.md").write_text(text, encoding="utf-8")
    print(text)
    return 0 if all(o.passed for o in outcomes) else 1


if __name__ == "__main__":
    sys.exit(main())
