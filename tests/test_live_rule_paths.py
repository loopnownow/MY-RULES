"""Basename resolvers for live rules in feature folders."""
from __future__ import annotations

from pathlib import Path

from check_paths import (
    check_unique_live_rules,
    index_live_rules,
    resolve_rule,
)


def test_resolve_rule_finds_unique_basename_in_folder(tmp_path: Path) -> None:
    dest = tmp_path / "projects"
    dest.mkdir()
    target = dest / "project-ref-layout.md"
    target.write_text("# source\n", encoding="utf-8", newline="\n")
    assert resolve_rule("project-ref-layout.md", tmp_path) == target


def test_resolve_rule_prefers_nothing_when_tools_readme_also_exists(tmp_path: Path) -> None:
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "README.md").write_text("tools\n", encoding="utf-8", newline="\n")
    root_readme = tmp_path / "README.md"
    root_readme.write_text("root\n", encoding="utf-8", newline="\n")
    assert resolve_rule("README.md", tmp_path) == root_readme
    unique, dupes = index_live_rules(tmp_path)
    assert unique["README.md"] == root_readme
    assert dupes == {}
    assert check_unique_live_rules(tmp_path) == []


def test_resolve_rule_non_md_stays_at_root(tmp_path: Path) -> None:
    aliases = tmp_path / "aliases.yaml"
    aliases.write_text("old: x\n", encoding="utf-8", newline="\n")
    (tmp_path / "core").mkdir()
    (tmp_path / "core" / "aliases.yaml").write_text("nope\n", encoding="utf-8", newline="\n")
    assert resolve_rule("aliases.yaml", tmp_path) == aliases


def test_duplicate_live_basename_fails_unique_gate(tmp_path: Path) -> None:
    (tmp_path / "core").mkdir()
    (tmp_path / "README.md").write_text("a\n", encoding="utf-8", newline="\n")
    (tmp_path / "core" / "README.md").write_text("b\n", encoding="utf-8", newline="\n")
    unique, dupes = index_live_rules(tmp_path)
    assert "README.md" not in unique
    assert "README.md" in dupes
    hits = check_unique_live_rules(tmp_path)
    assert hits
    assert "duplicate live-rule basename README.md" in hits[0]
    try:
        resolve_rule("README.md", tmp_path)
    except ValueError as exc:
        assert "duplicate live-rule basename README.md" in str(exc)
    else:
        raise AssertionError("expected ValueError for duplicate basename")


def test_excluded_dirs_do_not_create_duplicates(tmp_path: Path) -> None:
    (tmp_path / "skills.md").write_text("live\n", encoding="utf-8", newline="\n")
    for folder in ("tests", "tools", ".github", "__pycache__"):
        path = tmp_path / folder
        path.mkdir()
        (path / "skills.md").write_text("ignored\n", encoding="utf-8", newline="\n")
    unique, dupes = index_live_rules(tmp_path)
    assert unique["skills.md"] == tmp_path / "skills.md"
    assert dupes == {}
    assert resolve_rule("skills.md", tmp_path) == tmp_path / "skills.md"
