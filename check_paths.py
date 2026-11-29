"""Lightweight Rules->Skills path check (E3).

Usage:
  python -B check_paths.py --check
  python -B check_paths.py --check --allow-missing-skills   # portable skip only

When MY-SKILLS is present (sibling clone, or SKILLS_ROOT / MY_SKILLS env), verify
that seat folders and concrete file cites in skills.md / My rule.md / README.md
exist, and scan Rules MD for stale path claims that conflict with project-ref /
DEL SSOT. The scan also covers retired absolute roots (D:\\0Grok, D:\\0del,
D:\\MyProjects\\0doc, ...\\00db, ...\\00ds); lines that mark the old name as
HISTORIC / renamed (旧名, 旧字面, 已退役, renamed, former) are exempt.
Exits 0 on success, 1 on missing paths or stale claims.

Fail-loud (no false-green): missing required Rules MD, missing skills root
(unless --allow-missing-skills), or skipped checks that would otherwise exit 0
without verifying. CI runs this check on every push and pull request.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


LIVE_RULE_DIRS = ("core", "zones", "database", "projects", "library")
LIVE_SCAN_EXCLUDE = frozenset({"tests", "tools", ".github", ".git", "__pycache__"})


def iter_live_rule_md(root: Path):
    """Yield live-rule markdown at the repo root and in the five feature folders.

    Only immediate ``*.md`` files in those directories are considered. The
    scan never walks ``tests/``, ``tools/``, ``.github/``, ``.git/``, or
    ``__pycache__``, so ``tools/README.md`` is not a live routed rule.
    """
    bases = [root]
    bases.extend(root / name for name in LIVE_RULE_DIRS)
    for base in bases:
        if not base.is_dir():
            continue
        try:
            rel_base = base.relative_to(root)
        except ValueError:
            continue
        if any(part in LIVE_SCAN_EXCLUDE for part in rel_base.parts):
            continue
        for path in sorted(base.glob("*.md")):
            if path.is_file() and path.suffix.lower() == ".md":
                yield path


def index_live_rules(root: Path) -> tuple[dict[str, Path], dict[str, list[Path]]]:
    buckets: dict[str, list[Path]] = {}
    for path in iter_live_rule_md(root):
        buckets.setdefault(path.name, []).append(path)
    unique: dict[str, Path] = {}
    dupes: dict[str, list[Path]] = {}
    for name, paths in buckets.items():
        if len(paths) == 1:
            unique[name] = paths[0]
        else:
            dupes[name] = paths
    return unique, dupes


def resolve_rule(name: str, root: Path | None = None) -> Path | None:
    """Resolve a unique live-rule basename under *root*.

    Markdown files are found in the repo root or the five feature folders.
    Non-markdown files such as ``aliases.yaml`` are resolved at the repo
    root only. Returns ``None`` if the basename is missing. Raises
    ``ValueError`` when the same live markdown basename appears more than
    once.
    """
    if root is None:
        root = ROOT
    basename = Path(name).name
    if not basename.lower().endswith(".md"):
        path = root / basename
        return path if path.is_file() else None
    unique, dupes = index_live_rules(root)
    if basename in dupes:
        locs = ", ".join(
            sorted(p.relative_to(root).as_posix() for p in dupes[basename])
        )
        raise ValueError(f"duplicate live-rule basename {basename}: {locs}")
    return unique.get(basename)


def check_unique_live_rules(root: Path | None = None) -> list[str]:
    if root is None:
        root = ROOT
    _, dupes = index_live_rules(root)
    hits: list[str] = []
    for name, paths in sorted(dupes.items()):
        locs = ", ".join(sorted(p.relative_to(root).as_posix() for p in paths))
        hits.append(f"duplicate live-rule basename {name}: {locs}")
    return hits



REQUIRED_RULES_MD = (
    "skills.md",
    "My rule.md",
    "README.md",
    "QC.md",
    "local-overlay.md",
    "execution.md",
    "manuscript-docx.md",
    "db-schema.md",
    "db-build-contract.md",
    "zone-del.md",
    "zone-database.md",
    "db-gates.md",
    "zone-docs.md",
    "zone-projects.md",
)
# Also scan these for stale path claims (N14).
SCAN_MD = REQUIRED_RULES_MD + (
    "workspace-layout.md",
    "project-ref-layout.md",
    "network-security.md",
    "library-taxonomy.md",
    "project-fact-lookup.md",
)

RULES_SKILL_PATH_RE = re.compile(
    r"(?:\{SKILLS\}|\{skills_git\}|\{skills_runtime\}|MY-SKILLS)"
    r"[\\/]+"
    r"([A-Za-z0-9_.\\/-]+\.(?:md|yaml|yml|txt|mmd))",
)
SEAT_RE = re.compile(r"`((?:00|02|03|05|06|07)_[a-z0-9-]+)`")

# Live claims that conflict with check_paths / project-ref-layout / My rule SSOT.
# Lines matching stale_line_allowed are historical / negation and are ignored.
HISTORIC_LINE_MARKERS = re.compile(
    r"HISTORIC:|SUPERSEDED:|former\s+path:|retired\s+path:",
    re.I,
)
# Explicit negation or historic cue immediately before the stale path token (not whole-line "not").
PATH_NEGATION_BEFORE = re.compile(
    r"(?:HISTORIC|SUPERSEDED|former\s+path|retired\s+path|"
    r"非|不是|勿用|勿|禁止|≠|!\s*=|"
    r"formerly|retired(?:\s+live)?|historical|legacy|archived|"
    r"relocated|moved\s+to|was\s)\s*[`「\"'（(]*\s*$",
    re.I,
)
RETIRED_STATS_PATH_CONTEXT = re.compile(
    r"retired|former|formerly|historical|legacy|archived|pruned|relocated|"
    r"absorbed|勿建|do not recreate|归档|历史|moved to|was\s",
    re.I,
)
# Repo renamed 2026-11-01: live text must say MY-CODES; old name only in historic notes.
RENAMED_CODES_REPO_CONTEXT = re.compile(
    r"更名|改名|renamed|redirect|旧名|旧\s*URL|HISTORIC|SUPERSEDED",
    re.I,
)

# Root rename 2026-11-08 (t1791u/t1794u): old absolute roots are stale live claims.
# A line that marks the old name as historic / renamed is exempt (see OLD_ROOT_CONTEXT).
OLD_ROOT_CONTEXT = re.compile(
    r'HISTORIC:|SUPERSEDED:|旧名|旧字面|曾用|已退役|renamed|改名|更名|'
    r'former|historical|legacy|archived|原\s*[`"]?D:',
    re.I,
)

STALE_RULES = (
    (
        re.compile(r"D:\\0Grok\\0del", re.I),
        r"D:\0Grok\0del",
        "0grok_0del",
    ),
    (
        re.compile(
            r"_code\\04-analysis\\stats-analysis|_code/04-analysis/stats-analysis",
            re.I,
        ),
        r"_code\04-analysis\stats-analysis (retired; use {code_stats})",
        "retired_stats",
    ),
    (
        re.compile(r"GitHub\\+stats-analysis|GitHub/+stats-analysis", re.I),
        r"GitHub\stats-analysis (repo renamed 2026-11-01 -> MY-CODES)",
        "renamed_codes_repo",
    ),
    (
        re.compile(r"D:[\\/]+0Grok(?![A-Za-z0-9_-])", re.I),
        r"D:\0Grok (old root; renamed 2026-11-08 -> D:\MyProjects)",
        "old_root_0grok",
    ),
    (
        re.compile(r"D:[\\/]+0del(?![A-Za-z0-9_-])", re.I),
        r"D:\0del (retired DEL root; -> D:\MyProjects\.Del)",
        "old_root_0del",
    ),
    (
        re.compile(r"D:[\\/]+MyProjects[\\/]+0doc(?![A-Za-z0-9_-])", re.I),
        r"D:\MyProjects\0doc (old doc root; -> D:\MyProjects\_Library)",
        "old_root_0doc",
    ),
    (
        re.compile(r"[\\/]+00db(?![A-Za-z0-9_-])", re.I),
        r"...\00db\ (old _DataBase dir name; -> _DataBase)",
        "old_root_00db",
    ),
    (
        re.compile(r"[\\/]+00ds(?![A-Za-z0-9_-])", re.I),
        r"...\00ds\ (old _DataBase dir name; -> _DataBase)",
        "old_root_00ds",
    ),
    (
        re.compile(r"D:[\\/]+MyProjects[\\/]+_Docs(?![A-Za-z0-9_-])", re.I),
        r"D:\MyProjects\_Docs (old doc root; renamed 2026-11-29 -> D:\MyProjects\_Library)",
        "old_root_docs",
    ),
    (
        re.compile(r"\{doc_root\}[\\/]+GitHub(?![A-Za-z0-9_-])"),
        r"{doc_root}\GitHub (old three-repo seat; -> {github_root})",
        "old_root_doc_github",
    ),
    (
        re.compile(r"\{doc_root\}[\\/]+_library(?![A-Za-z0-9_-])"),
        r"{doc_root}\_library (flattened into {doc_root} / {lib_root})",
        "old_root_doc_library",
    ),
    (
        re.compile(r"\{doc_root\}[\\/]+mem(?![A-Za-z0-9_-])"),
        r"{doc_root}\mem (old mem seat; -> {mem_root})",
        "old_root_doc_mem",
    ),
)


def stale_line_allowed(line: str, pat: re.Pattern[str], rule_kind: str) -> bool:
    """True when a stale-path hit on this line is clearly historic / negated."""
    if HISTORIC_LINE_MARKERS.search(line):
        return True
    m = pat.search(line)
    if not m:
        return True
    tail = line[: m.start()]
    window = tail[-80:] if len(tail) > 80 else tail
    if PATH_NEGATION_BEFORE.search(window):
        return True
    if rule_kind == "retired_stats" and RETIRED_STATS_PATH_CONTEXT.search(line):
        # Retired stats path: allow only when the qualifier precedes the path token.
        ctx = RETIRED_STATS_PATH_CONTEXT.search(line)
        if ctx and ctx.end() <= m.start():
            return True
    if rule_kind == "renamed_codes_repo" and RENAMED_CODES_REPO_CONTEXT.search(line):
        # Old repo name is fine when the same line marks the rename / redirect.
        return True
    if rule_kind.startswith("old_root") and OLD_ROOT_CONTEXT.search(line):
        # Retired absolute root is fine when the same line marks the rename / history.
        return True
    return False


def resolve_skills() -> Path | None:
    for key in ("SKILLS_ROOT", "MY_SKILLS"):
        raw = (os.environ.get(key) or "").strip()
        if raw:
            p = Path(raw)
            if p.is_dir():
                return p.resolve()
    sib = ROOT.parent / "MY-SKILLS"
    if sib.is_dir():
        return sib.resolve()
    return None


def check_skill_cites(skills: Path) -> list[str]:
    missing: list[str] = []
    for name in REQUIRED_RULES_MD:
        path = resolve_rule(name, ROOT)
        if path is None:
            missing.append(f"required Rules file missing: {name}")
            continue
        text = path.read_text(encoding="utf-8")
        for m in RULES_SKILL_PATH_RE.finditer(text):
            rel = m.group(1).replace("\\", "/")
            if not (skills / rel).exists():
                missing.append(f"{name}: {rel}")
        if name in ("skills.md", "My rule.md"):
            for m in SEAT_RE.finditer(text):
                seat = m.group(1)
                if not (skills / seat).is_dir():
                    missing.append(f"{name}: seat {seat}")
    return missing


def check_stale_md_paths() -> list[str]:
    """N14: Rules MD must not claim stale live paths that conflict with SSOT."""
    bad: list[str] = []
    for name in SCAN_MD:
        path = resolve_rule(name, ROOT)
        if path is None:
            if name in REQUIRED_RULES_MD:
                continue
            bad.append(f"scan target missing: {name}")
            continue
        for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for pat, label, rule_kind in STALE_RULES:
                if not pat.search(line):
                    continue
                if stale_line_allowed(line, pat, rule_kind):
                    continue
                bad.append(
                    f"{name}:{i}: stale live path {label}: {line.strip()[:100]}"
                )
    return bad


MIRROR_HEADER_RE = re.compile(
    r"<!--\s*rules-mirror-of:\s*([A-Za-z0-9_.-]+)\s+src-sha256-8:\s*([0-9a-fA-F]{8})\s*-->"
)
REQUIRED_MIRRORS = (
    ("project-ref-layout.md", "00_orchestrator/references/project-ref-layout.md"),
)


def sha256_8(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:8]


def check_f15_mirrors(skills: Path, rules_root: Path | None = None) -> list[str]:
    """F15: English (or index) mirrors must carry a matching source hash header."""
    root = rules_root or ROOT
    bad: list[str] = []
    seen: set[str] = set()
    for path in skills.rglob("*.md"):
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for m in MIRROR_HEADER_RE.finditer(text):
            src_name, claimed = m.group(1), m.group(2).lower()
            rel = path.relative_to(skills).as_posix()
            seen.add(rel)
            try:
                src = resolve_rule(src_name, root)
            except ValueError as exc:
                bad.append(f"F15: {rel} {exc}")
                continue
            if src is None:
                bad.append(f"F15: {rel} mirrors missing source {src_name}")
                continue
            actual = sha256_8(src)
            if actual != claimed:
                bad.append(f"F15: {rel} header {claimed} != {src_name} {actual}")
    for src_name, rel in REQUIRED_MIRRORS:
        target = skills / Path(*rel.split("/"))
        if not target.is_file():
            bad.append(f"F15: required mirror missing: {rel}")
            continue
        if rel not in seen:
            bad.append(f"F15: required mirror has no header: {rel}")
    return bad


def check(skills: Path) -> list[str]:
    return (
        check_unique_live_rules(ROOT)
        + check_skill_cites(skills)
        + check_stale_md_paths()
        + check_f15_mirrors(skills)
    )


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--check",
        action="store_true",
        help="verify Rules cites against MY-SKILLS + stale MD path scan + F15 mirrors",
    )
    ap.add_argument(
        "--allow-missing-skills",
        action="store_true",
        help="exit 0 when MY-SKILLS is absent (portable only; default is fail-loud)",
    )
    args = ap.parse_args(argv)
    if not args.check:
        ap.print_help()
        return 2
    skills = resolve_skills()
    if skills is None:
        if args.allow_missing_skills:
            print(
                "MY-SKILLS absent; --allow-missing-skills set; "
                "skip Rules->Skills path check."
            )
            return 0
        print(
            "MY-SKILLS sibling/env absent; refuse (no false-green). "
            "Set SKILLS_ROOT/MY_SKILLS or pass --allow-missing-skills."
        )
        return 1
    missing = check(skills)
    if missing:
        print("Rules->Skills / path-scan failures:")
        for row in missing:
            print(" ", row)
        return 1
    print(f"Rules->Skills path check OK (skills={skills})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
