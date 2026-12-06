#!/usr/bin/env python3
"""
Validates Demofy manifests and frontmatter, and packages a clean
downloadable ZIP archive ready for GitHub Releases, Claude Marketplace,
Google Antigravity, and manual sharing.

Author: Abenezer (@abenezer101)
License: MIT
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

EXCLUDE_DIRS = {".git", "__pycache__", "dist", "node_modules", ".DS_Store"}


def validate_skill_package(root: Path) -> list[str]:
    errors: list[str] = []

    required_files = [
        "plugin.json",
        ".claude-plugin/plugin.json",
        ".claude-plugin/marketplace.json",
        "agents/demo-reviewer.md",
        "commands/demofy.md",
        "skills/building-interactive-demos/SKILL.md",
        "README.md",
        "LICENSE",
    ]
    for rel in required_files:
        if not (root / rel).is_file():
            errors.append(f"Missing required file: {rel}")

    # Validate JSON manifests
    for rel in [
        "plugin.json",
        ".claude-plugin/plugin.json",
        ".claude-plugin/marketplace.json",
    ]:
        path = root / rel
        if path.is_file():
            try:
                json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                errors.append(f"Invalid JSON in {rel}: {exc}")

    # Validate SKILL.md frontmatter & line limit
    skill_md = root / "skills/building-interactive-demos/SKILL.md"
    if skill_md.is_file():
        content = skill_md.read_text(encoding="utf-8")
        lines = content.splitlines()
        if len(lines) > 500:
            errors.append(f"SKILL.md exceeds 500-line limit ({len(lines)} lines).")

        fm_match = re.match(r"^---\s*\n(.*?)\n---", content, re.DOTALL)
        if not fm_match:
            errors.append("SKILL.md is missing YAML frontmatter.")
        else:
            fm = fm_match.group(1)
            name_match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", fm, re.MULTILINE)
            if not name_match:
                errors.append("SKILL.md frontmatter missing valid lowercase hyphenated 'name'.")
            else:
                name = name_match.group(1)
                if len(name) > 64:
                    errors.append(f"Skill name exceeds 64 chars: {name}")
                if "claude" in name or "anthropic" in name:
                    errors.append(f"Skill name must not contain 'claude' or 'anthropic': {name}")
            if not re.search(r"^description:", fm, re.MULTILINE):
                errors.append("SKILL.md frontmatter missing 'description'.")

    return errors


def build_zip(root: Path, out_path: Path) -> int:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(root.rglob("*")):
            if not path.is_file():
                continue
            rel = path.relative_to(root)
            if any(part in EXCLUDE_DIRS for part in rel.parts):
                continue
            if path.resolve() == out_path.resolve():
                continue
            zf.write(path, arcname=(Path("demofy") / rel).as_posix())
            count += 1
    return count


def main() -> int:
    default_root = Path(__file__).resolve().parents[3]
    parser = argparse.ArgumentParser(
        description="Validate and package demofy into a distributable ZIP."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=default_root,
        help="Path to demofy root directory.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Output ZIP path (defaults to <root>/dist/demofy-v<version>.zip).",
    )
    parser.add_argument(
        "--validate-only",
        action="store_true",
        help="Only validate manifests and SKILL.md without creating a ZIP.",
    )
    args = parser.parse_args()

    root = args.root.resolve()
    errors = validate_skill_package(root)
    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"VALIDATION PASSED: {root}")
    if args.validate_only:
        return 0

    version = "1.1.0"
    plugin_json = root / "plugin.json"
    if plugin_json.is_file():
        try:
            version = json.loads(plugin_json.read_text(encoding="utf-8")).get("version", version)
        except json.JSONDecodeError:
            pass

    out_path = args.output or (root / "dist" / f"demofy-v{version}.zip")
    count = build_zip(root, out_path)
    print(f"PACKAGED {count} files -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
