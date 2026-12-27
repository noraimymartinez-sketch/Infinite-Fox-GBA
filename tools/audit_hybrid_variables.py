#!/usr/bin/env python3
"""Audit Emerald/FRLG variable namespace conflicts in a pinned upstream checkout.

This is read-only. It never edits upstream files or proposes unsafe aliases.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

DEFINE_RE = re.compile(r"^#define\s+(VAR_[A-Z0-9_]+)\s+(0x[0-9A-Fa-f]+|[0-9]+)\b", re.M)
REF_RE = re.compile(r"\bVAR_[A-Z0-9_]+\b")
FRLG_SUFFIX = "_Frlg"


def _numeric_definitions(source: str) -> dict[str, int]:
    return {name: int(value, 0) for name, value in DEFINE_RE.findall(source)}


def parse_emerald_definitions(source: str) -> dict[str, int]:
    """Read only the non-FRLG branch of vars.h."""
    marker = "#if IS_FRLG"
    start = source.find(marker)
    if start < 0:
        raise ValueError("vars.h is missing '#if IS_FRLG'")
    else_marker = source.find("#else", start)
    if else_marker < 0:
        raise ValueError("vars.h is missing the Emerald '#else' branch")
    end_marker = source.find("#endif", else_marker)
    if end_marker < 0:
        raise ValueError("vars.h is missing the closing '#endif'")
    common = source[:start]
    emerald_branch = source[else_marker + len("#else"):end_marker]
    return _numeric_definitions(common + "\n" + emerald_branch)


def parse_frlg_definitions(source: str) -> dict[str, int]:
    return _numeric_definitions(source)


def audit_variable_sources(emerald_source: str, frlg_source: str, frlg_script_texts: dict[str, str]) -> dict:
    emerald = parse_emerald_definitions(emerald_source)
    frlg = parse_frlg_definitions(frlg_source)
    emerald_slots: dict[int, list[str]] = defaultdict(list)
    frlg_slots: dict[int, list[str]] = defaultdict(list)
    for name, value in emerald.items():
        if 0x4020 <= value <= 0x40FF:
            emerald_slots[value].append(name)
    for name, value in frlg.items():
        if 0x4020 <= value <= 0x40FF:
            frlg_slots[value].append(name)

    collisions = []
    for value in sorted(set(emerald_slots) & set(frlg_slots)):
        e_names, f_names = sorted(emerald_slots[value]), sorted(frlg_slots[value])
        if set(e_names) != set(f_names):
            collisions.append({
                "id": f"0x{value:04X}",
                "emerald": e_names,
                "frlg": f_names,
            })

    referenced = set()
    for content in frlg_script_texts.values():
        referenced.update(REF_RE.findall(content))
    missing = sorted(name for name in referenced if name not in emerald)
    missing_definitions = sorted(name for name in missing if name in frlg)

    return {
        "emerald_definition_count": len(emerald),
        "frlg_definition_count": len(frlg),
        "frlg_script_file_count": len(frlg_script_texts),
        "frlg_script_reference_count": len(referenced),
        "frlg_symbols_missing_from_emerald": missing,
        "missing_symbols_defined_by_frlg": missing_definitions,
        "numeric_slot_collisions": collisions,
        "safe_to_compile_all_frlg_scripts": not missing and not collisions,
        "warning": "Do not alias FRLG variables into Emerald IDs: numeric slots can represent different story state.",
    }


def audit_checkout(root: Path) -> dict:
    include = root / "include/constants"
    emerald_path = include / "vars.h"
    frlg_path = include / "vars_frlg.h"
    for path in (emerald_path, frlg_path):
        if not path.is_file():
            raise FileNotFoundError(path)
    scripts = {}
    maps = root / "data/maps"
    for path in sorted(maps.glob(f"*{FRLG_SUFFIX}/scripts.inc")):
        scripts[path.relative_to(root).as_posix()] = path.read_text(encoding="utf-8")
    # Some shared event scripts also reference version-specific variables.
    event_scripts = root / "data/event_scripts.s"
    if event_scripts.is_file():
        scripts[event_scripts.relative_to(root).as_posix()] = event_scripts.read_text(encoding="utf-8")
    return audit_variable_sources(
        emerald_path.read_text(encoding="utf-8"),
        frlg_path.read_text(encoding="utf-8"),
        scripts,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    report = audit_checkout(args.root.resolve())
    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print("FRLG map-script variable audit")
        print(f"FRLG script files scanned: {report['frlg_script_file_count']}")
        print(f"FRLG symbols missing from Emerald: {len(report['frlg_symbols_missing_from_emerald'])}")
        print(f"Conflicting numeric slots: {len(report['numeric_slot_collisions'])}")
        print("Safe to compile all FRLG scripts:", report["safe_to_compile_all_frlg_scripts"])
        for name in report["missing_symbols_defined_by_frlg"]:
            print("  missing:", name)
        print(report["warning"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
