#!/usr/bin/env python3
r"""Check the local DSH skill junctions against the skills registry.

Read-only. Expected entries follow the four classes in
{SKILLS}\00_orchestrator\references\dsh-skills-junction.md:
LIVE fine ids, local_packs, the six layer entry packs, and the approved
extra entries (impute, check-reporting).

Usage:
    python -B tools/qc/check_dsh_junctions.py
    python -B tools/qc/check_dsh_junctions.py --skills-root D:\...\MY-SKILLS
    python -B tools/qc/check_dsh_junctions.py --dsh-skills D:\DS\.dsh\skills

The DSH path defaults to %DSH_HOME%\skills (DSH_HOME defaults to D:\DS\.dsh).
Requires PyYAML. Exit 0 only when every expected junction exists with the
expected target; unknown junctions are errors unless --allow-extra is passed.
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LAYER_ENTRIES = {
    "medical-research-orchestrator": "00_orchestrator",
    "medical-data-processing": "02_data-processing",
    "medical-research-design-and-evidence": "03_research",
    "medical-scientific-writing": "05_manuscript",
    "medical-manuscript-review": "06_review",
    "medical-manuscript-response": "07_response",
}
EXTRA_ENTRIES = {
    "impute": "02_data-processing/base/clean-data/impute",
    "check-reporting": "05_manuscript/qc/check-reporting",
}


def _skills_root(raw: str | None) -> Path:
    candidates: list[str] = []
    if raw:
        candidates.append(raw)
    for key in ("SKILLS_ROOT", "MY_SKILLS"):
        value = (os.environ.get(key) or "").strip()
        if value:
            candidates.append(value)
    sibling = ROOT.parent / "MY-SKILLS"
    if sibling.is_dir():
        candidates.append(str(sibling))
    for value in candidates:
        path = Path(value)
        if path.is_dir():
            return path.resolve()
    raise SystemExit(
        "skills root not found: pass --skills-root or set SKILLS_ROOT/MY_SKILLS"
    )


def _dsh_skills(raw: str | None) -> Path:
    if raw:
        return Path(raw).expanduser().resolve()
    direct = (os.environ.get("DSH_SKILLS_DIR") or "").strip()
    if direct:
        return Path(direct).expanduser().resolve()
    home = (os.environ.get("DSH_HOME") or r"D:\DS\.dsh").strip()
    return (Path(home) / "skills").expanduser().resolve()


def _is_junction(path: Path) -> bool:
    check = getattr(os.path, "isjunction", None)
    if check is not None:
        return bool(check(path))
    return path.is_symlink()


def _expected_entries(skills: Path) -> tuple[dict[str, tuple[str, Path]], int]:
    try:
        import yaml
    except ImportError as exc:  # pragma: no cover - environment guard
        raise SystemExit("PyYAML is required: python -m pip install pyyaml") from exc
    registry = skills / "00_orchestrator" / "registry.yaml"
    try:
        reg = yaml.safe_load(registry.read_text(encoding="utf-8")) or {}
    except OSError as exc:
        raise SystemExit(f"cannot read registry: {registry}") from exc
    expected: dict[str, tuple[str, Path]] = {}

    def add(name: str, kind: str, rel: str) -> None:
        if name in expected:
            raise SystemExit(f"duplicate junction name in registry/maps: {name}")
        expected[name] = (kind, (skills / rel).resolve())

    live = 0
    for row in reg.get("fine_ids") or []:
        if str(row.get("status") or "").upper() != "LIVE":
            continue
        add(str(row["id"]), "fine_id", str(row["path"]))
        live += 1
    for row in reg.get("local_packs") or []:
        add(str(row["id"]), "local_pack", str(row["path"]))
    for name, rel in LAYER_ENTRIES.items():
        add(name, "layer_entry", rel)
    for name, rel in EXTRA_ENTRIES.items():
        add(name, "extra", rel)
    return expected, live


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills-root")
    parser.add_argument("--dsh-skills")
    parser.add_argument(
        "--allow-extra",
        action="store_true",
        help="do not fail on junctions not in the four documented classes",
    )
    args = parser.parse_args(argv)
    skills = _skills_root(args.skills_root)
    dsh = _dsh_skills(args.dsh_skills)
    if not dsh.is_dir():
        raise SystemExit(f"DSH skills folder not found: {dsh}")
    expected, live = _expected_entries(skills)

    errors: list[str] = []
    counts: dict[str, int] = {}
    for name, (kind, target) in sorted(expected.items()):
        counts[kind] = counts.get(kind, 0) + 1
        entry = dsh / name
        if not entry.exists():
            errors.append(f"MISSING {name} ({kind})")
            continue
        if not _is_junction(entry):
            errors.append(f"NOT-JUNCTION {name} ({kind})")
            continue
        if not target.is_dir():
            errors.append(f"TARGET-MISSING {name} -> {target}")
            continue
        actual = Path(os.path.realpath(entry))
        expected_path = Path(os.path.realpath(target))
        if os.path.normcase(str(actual)) != os.path.normcase(str(expected_path)):
            errors.append(f"WRONG-TARGET {name}: {actual} != {expected_path}")

    unknown = sorted(
        path.name
        for path in dsh.iterdir()
        if _is_junction(path) and path.name not in expected
    )
    if unknown and not args.allow_extra:
        errors.extend(f"UNKNOWN-JUNCTION {name}" for name in unknown)

    print(f"skills: {skills}")
    print(f"DSH skills: {dsh}")
    print(f"expected: {len(expected)} (live fine_ids {live}; {counts})")
    if unknown:
        print(f"extra junctions: {', '.join(unknown)}")
    if errors:
        print("\n".join(errors))
        print(f"RESULT: FAIL ({len(errors)} issue(s))")
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
