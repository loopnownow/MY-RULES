#!/usr/bin/env python3
"""Run the three-repo checks in order and print one merged result table.

Read-only: this runner never edits a repo. It executes each repo's own gates
exactly as CI does, with the sibling layout (or env overrides) used for resolves.

Usage:
    python -B tools/qc/run_three_repo_checks.py
    python -B tools/qc/run_three_repo_checks.py --mock-root                 # temp CI mock
    python -B tools/qc/run_three_repo_checks.py --mock-root D:\\tmp\\mock      # explicit
    python -B tools/qc/run_three_repo_checks.py --skip-codes               # rules+skills only
    python -B tools/qc/run_three_repo_checks.py --allow-missing-siblings   # partial checkout

Exit 0 only when every selected repo check passes; each command's output is
streamed unchanged, and the last table is the merged verdict.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def resolve_repo(name: str, env_keys: tuple[str, ...]) -> Path | None:
    for key in env_keys:
        raw = (os.environ.get(key) or "").strip()
        if raw and Path(raw).is_dir():
            return Path(raw).resolve()
    sibling = ROOT.parent / name
    if sibling.is_dir():
        return sibling.resolve()
    return None


def run(label: str, cmd: list[str], cwd: Path, env: dict[str, str]) -> dict:
    started = time.time()
    print(f"\n=== {label} ===")
    print(" ".join(f'"{c}"' if " " in c else c for c in cmd))
    proc = subprocess.run(cmd, cwd=str(cwd), env=env, check=False)
    return {
        "label": label,
        "ok": proc.returncode == 0,
        "code": proc.returncode,
        "seconds": time.time() - started,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mock-root", nargs="?", const="", default=None,
                    help="set MY_SKILLS_MOCK_ROOT (no value: use a temp dir)")
    ap.add_argument("--skip-rules", action="store_true")
    ap.add_argument("--skip-skills", action="store_true")
    ap.add_argument("--skip-codes", action="store_true")
    ap.add_argument("--with-golden", action="store_true",
                    help="also run MY-CODES test/run_golden.py (algorithm changes)")
    ap.add_argument("--allow-missing-siblings", action="store_true")
    args = ap.parse_args(argv)

    rules = resolve_repo("MY-RULES", ("RULES_ROOT", "MY_RULES"))
    skills = resolve_repo("MY-SKILLS", ("SKILLS_ROOT", "MY_SKILLS"))
    codes = resolve_repo("MY-CODES", ("CODES_ROOT", "STATS_ROOT"))
    env = dict(os.environ)
    env.setdefault("PYTHONUTF8", "1")
    env.setdefault("PYTHONIOENCODING", "utf-8")
    if skills is not None:
        env["SKILLS_ROOT"] = str(skills)
    if rules is not None:
        env["MY_RULES"] = str(rules)
    if codes is not None:
        env["STATS_ROOT"] = str(codes)
    if args.allow_missing_siblings:
        env["MY_SKILLS_ALLOW_MISSING_SIBLINGS"] = "1"

    tmp_mock: tempfile.TemporaryDirectory | None = None
    if args.mock_root is not None:
        if args.mock_root:
            mock = Path(args.mock_root)
            mock.mkdir(parents=True, exist_ok=True)
            env["MY_SKILLS_MOCK_ROOT"] = str(mock.resolve())
        else:
            tmp_mock = tempfile.TemporaryDirectory(prefix="myskills-mock-")
            env["MY_SKILLS_MOCK_ROOT"] = tmp_mock.name
        print(f"MY_SKILLS_MOCK_ROOT={env['MY_SKILLS_MOCK_ROOT']}")

    py = sys.executable
    results: list[dict] = []

    if not args.skip_rules:
        if rules is None:
            results.append({"label": "RULES", "ok": False, "code": 2,
                            "seconds": 0.0})
        else:
            results.append(run("RULES check_paths", [py, "-B", "check_paths.py", "--check"], rules, env))
            results.append(run("RULES qc_rules", [py, "-B", "qc_rules.py"], rules, env))
            results.append(run("RULES pytest", [py, "-B", "-m", "pytest", "-q", "tests"], rules, env))

    if not args.skip_skills:
        if skills is None:
            results.append({"label": "SKILLS", "ok": False, "code": 2,
                            "seconds": 0.0})
        else:
            results.append(run(
                "SKILLS unittest",
                [py, "-B", "-m", "unittest", "discover", "-s", "tests", "-q"],
                skills, env,
            ))

    if not args.skip_codes:
        if codes is None:
            results.append({"label": "CODES", "ok": False, "code": 2,
                            "seconds": 0.0})
        else:
            results.append(run(
                "CODES pytest",
                [py, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
                codes, env,
            ))
            if args.with_golden:
                results.append(run(
                    "CODES golden",
                    [py, "-B", "test/run_golden.py"],
                    codes, env,
                ))

    print("\n=== merged result ===")
    for row in results:
        mark = "PASS" if row["ok"] else "FAIL"
        print(f"  {row['label']:24} {mark}  exit={row['code']:<3} {row['seconds']:6.1f}s")
    if tmp_mock is not None:
        tmp_mock.cleanup()
    return 0 if results and all(row["ok"] for row in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
