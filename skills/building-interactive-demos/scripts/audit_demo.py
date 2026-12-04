#!/usr/bin/env python3
"""
Static auditor for interactive product demos built with Demofy.

Checks demo source files for:
  1. Forbidden viewport responsive breakpoint prefixes (sm:, md:, lg:, xl:, 2xl:)
     that break ScaledDesktopCanvas mobile proportional scaling.
  2. Auth, database, or network leaks (fetch, axios, supabase, clerk, useSession, etc.).
  3. Placeholder copy (lorem ipsum, TODO, FIXME).
  4. Presence of lifecycle guards (IntersectionObserver, visibilitychange,
     prefers-reduced-motion) across the demo directory.

Author: Abenezer (@abenezer101)
License: MIT
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

CODE_EXTENSIONS = {".tsx", ".jsx", ".ts", ".js", ".vue", ".svelte"}

RESPONSIVE_PREFIX_RE = re.compile(
    r"""(?<![a-zA-Z0-9_-])(sm|md|lg|xl|2xl|max-sm|max-md|max-lg|max-xl):[a-zA-Z0-9_\[/-]"""
)

NETWORK_AUTH_PATTERNS = [
    (re.compile(r"""\bfetch\s*\("""), "Direct fetch() call found in demo component"),
    (re.compile(r"""\baxios\b"""), "axios network client referenced in demo component"),
    (re.compile(r"""@supabase/|createClient\s*\("""), "Supabase client referenced in demo component"),
    (re.compile(r"""@clerk/|useUser\s*\(|useAuth\s*\(|useSession\s*\("""), "Auth hook referenced in demo component"),
    (re.compile(r"""useQuery\s*\(|useSWR\s*\("""), "Remote data-fetching hook referenced in demo component"),
]

PLACEHOLDER_PATTERNS = [
    (re.compile(r"""lorem\s+ipsum""", re.IGNORECASE), "Placeholder 'Lorem ipsum' copy detected"),
    (re.compile(r"""\b(TODO|FIXME)\b"""), "Unresolved TODO/FIXME marker detected"),
]

REQUIRED_GUARDS = {
    "IntersectionObserver": re.compile(r"""IntersectionObserver"""),
    "visibilitychange": re.compile(r"""visibilitychange"""),
    "prefers-reduced-motion": re.compile(r"""prefers-reduced-motion"""),
}


@dataclass
class Finding:
    severity: str  # "ERROR" | "WARN"
    rule: str
    file: str
    line: int
    message: str
    snippet: str = ""


def strip_comments(line: str) -> str:
    idx = line.find("//")
    return line[:idx] if idx != -1 else line


def audit_directory(target_dir: Path, strict_guards: bool = False) -> list[Finding]:
    findings: list[Finding] = []
    files = sorted(
        p for p in target_dir.rglob("*")
        if p.is_file() and p.suffix.lower() in CODE_EXTENSIONS
    )

    if not files:
        findings.append(
            Finding(
                severity="ERROR",
                rule="no-files",
                file=str(target_dir),
                line=0,
                message="No demo source files found in target directory.",
            )
        )
        return findings

    combined_source = []

    for file_path in files:
        rel_path = file_path.relative_to(target_dir).as_posix()
        try:
            text = file_path.read_text(encoding="utf-8")
        except OSError as exc:
            findings.append(
                Finding(
                    severity="ERROR",
                    rule="read-error",
                    file=rel_path,
                    line=0,
                    message=f"Could not read file: {exc}",
                )
            )
            continue

        combined_source.append(text)
        lines = text.splitlines()

        for line_no, raw_line in enumerate(lines, start=1):
            code_line = strip_comments(raw_line)

            # 1. Forbidden responsive breakpoint prefixes
            for match in RESPONSIVE_PREFIX_RE.finditer(code_line):
                findings.append(
                    Finding(
                        severity="ERROR",
                        rule="no-viewport-breakpoints",
                        file=rel_path,
                        line=line_no,
                        message=(
                            f"Viewport breakpoint '{match.group(1)}:' breaks proportional "
                            "mobile scaling inside ScaledDesktopCanvas."
                        ),
                        snippet=raw_line.strip()[:120],
                    )
                )
                break  # One finding per line is enough

            # 2. Auth / Network / DB leaks
            for pattern, msg in NETWORK_AUTH_PATTERNS:
                if pattern.search(code_line):
                    findings.append(
                        Finding(
                            severity="ERROR",
                            rule="zero-auth-zero-network",
                            file=rel_path,
                            line=line_no,
                            message=msg,
                            snippet=raw_line.strip()[:120],
                        )
                    )

            # 3. Placeholder copy
            for pattern, msg in PLACEHOLDER_PATTERNS:
                if pattern.search(raw_line):
                    findings.append(
                        Finding(
                            severity="WARN",
                            rule="no-placeholder-copy",
                            file=rel_path,
                            line=line_no,
                            message=msg,
                            snippet=raw_line.strip()[:120],
                        )
                    )

    # 4. Lifecycle guards across the demo directory
    joined = "\n".join(combined_source)
    for guard_name, guard_re in REQUIRED_GUARDS.items():
        if not guard_re.search(joined):
            findings.append(
                Finding(
                    severity="ERROR" if strict_guards else "WARN",
                    rule="lifecycle-guard",
                    file=target_dir.name,
                    line=0,
                    message=f"Missing '{guard_name}' guard across demo directory.",
                )
            )

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit interactive product demo files for scaling, isolation, and lifecycle issues."
    )
    parser.add_argument(
        "target",
        type=Path,
        help="Path to the demo directory (e.g. src/components/hero).",
    )
    parser.add_argument(
        "--strict-guards",
        action="store_true",
        help="Treat missing IntersectionObserver/visibilitychange/reduced-motion guards as ERRORs.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output findings as JSON.",
    )
    args = parser.parse_args()

    if not args.target.exists() or not args.target.is_dir():
        print(f"ERROR: Target directory does not exist: {args.target}", file=sys.stderr)
        return 2

    findings = audit_directory(args.target, strict_guards=args.strict_guards)
    errors = [f for f in findings if f.severity == "ERROR"]
    warnings = [f for f in findings if f.severity == "WARN"]

    if args.json:
        print(
            json.dumps(
                {
                    "target": str(args.target),
                    "errors": len(errors),
                    "warnings": len(warnings),
                    "findings": [asdict(f) for f in findings],
                },
                indent=2,
            )
        )
    else:
        print(f"Demofy Demo Audit: {args.target}")
        print(f"Summary: {len(errors)} error(s), {len(warnings)} warning(s)")
        print("-" * 60)
        for f in findings:
            loc = f"{f.file}:{f.line}" if f.line else f.file
            print(f"[{f.severity}] ({f.rule}) {loc} — {f.message}")
            if f.snippet:
                print(f"    > {f.snippet}")
        if not findings:
            print("PASS: All static demo checks passed cleanly.")

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
