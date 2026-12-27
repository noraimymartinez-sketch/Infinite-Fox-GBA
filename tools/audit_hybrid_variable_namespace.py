#!/usr/bin/env python3
"""Audit FRLG script variable names against the pinned Emerald/FRLG headers.

Read-only: this tool never modifies the upstream checkout or allocates save vars.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

DEFINE_RE = re.compile(r"^\s*#define\s+(VAR_[A-Z0-9_]+)\s+(.+?)\s*(?://.*)?$")
INCLUDE_RE = re.compile(r'^\s*\.include\s+"([^"]+)"', re.MULTILINE)
TOKEN_RE = re.compile(r"\bVAR_[A-Z0-9_]+\b")


def parse_defines(text: str, *, emerald_active: bool = False) -> dict[str, str]:
    """Parse VAR macros, optionally selecting the non-FRLG branch of vars.h."""
    result: dict[str, str] = {}
    frlg_branch = False
    in_frlg_conditional = False
    for line in text.splitlines():
        stripped = line.strip()
        if emerald_active and stripped == "#if IS_FRLG":
            in_frlg_conditional = True
            frlg_branch = True
            continue
        if emerald_active and in_frlg_conditional and stripped == "#else":
            frlg_branch = False
            continue
        if emerald_active and in_frlg_conditional and stripped == "#endif":
            in_frlg_conditional = False
            frlg_branch = False
            continue
        if emerald_active and frlg_branch:
            continue
        match = DEFINE_RE.match(line)
        if match:
            result[match.group(1)] = match.group(2).strip()
    return result


def frlg_script_files(root: Path) -> list[Path]:
    source = (root / "data/event_scripts.s").read_text(encoding="utf-8")
    start = source.find("@ FRLG scripts")
    if start < 0:
        raise ValueError("Could not locate '@ FRLG scripts' block in data/event_scripts.s")
    end = source.find(".endif", start)
    if end < 0:
        raise ValueError("Could not locate end of FRLG script include block")
    block = source[start:end]
    pending = [root / name for name in INCLUDE_RE.findall(block)]
    found: list[Path] = []
    seen: set[Path] = set()
    while pending:
        path = pending.pop()
        if path in seen:
            continue
        seen.add(path)
        if not path.is_file():
            raise FileNotFoundError(f"FRLG script include is missing: {path.relative_to(root)}")
        found.append(path)
        content = path.read_text(encoding="utf-8")
        for include in INCLUDE_RE.findall(content):
            candidate = root / include
            if candidate.is_file():
                pending.append(candidate)
    return found


def analyze(root: Path) -> dict:
    vars_h = (root / "include/constants/vars.h").read_text(encoding="utf-8")
    vars_frlg_h = (root / "include/constants/vars_frlg.h").read_text(encoding="utf-8")
    emerald = parse_defines(vars_h, emerald_active=True)
    frlg = parse_defines(vars_frlg_h)
    files = frlg_script_files(root)
    used: set[str] = set()
    for path in files:
        used.update(TOKEN_RE.findall(path.read_text(encoding="utf-8")))
    common = sorted(name for name in used if name in emerald and name in frlg)
    missing_in_emerald = sorted(name for name in used if name in frlg and name not in emerald)
    unknown = sorted(name for name in used if name not in emerald and name not in frlg)
    value_conflicts = [
        {
            "name": name,
            "emerald": emerald[name],
            "frlg": frlg[name],
        }
        for name in common
        if emerald[name] != frlg[name]
    ]
    value_conflicts.sort(key=lambda item: item["name"])
    return {
        "script_file_count": len(files),
        "used_var_count": len(used),
        "common_var_count": len(common),
        "missing_from_emerald_header_count": len(missing_in_emerald),
        "unknown_var_count": len(unknown),
        "common_value_conflict_count": len(value_conflicts),
        "missing_from_emerald_header": missing_in_emerald,
        "unknown_variables": unknown,
        "common_value_conflicts": value_conflicts,
        "note": "Missing Emerald definitions and differing IDs require namespaced save-variable design; this audit does not make a ROM patch.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True, help="Pinned upstream checkout")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = parser.parse_args()
    report = analyze(args.root.resolve())
    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        for key, value in report.items():
            print(f"{key}: {value}")
    if report["unknown_var_count"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
