#!/usr/bin/env python3
"""Inventory likely IV/EV mutation sites in a pinned pokeemerald source tree.

This is a review aid, not a proof that every runtime mutation path was found.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

PATTERNS = {
    "iv_setter": re.compile(r"\b(?:SetBoxMonData|SetMonData)\s*\([^\n]*(?:MON_DATA_(?:IVS|HP_IV|ATTACK_IV|DEFENSE_IV|SPEED_IV|SPATK_IV|SPDEF_IV))"),
    "iv_creation": re.compile(r"\b(?:CreateMonWithIVs|CreateMonWithIVsPersonality|SetBoxMonIVs)\s*\("),
    "iv_direct_field": re.compile(r"\b(?:hpIV|attackIV|defenseIV|speedIV|spAttackIV|spDefenseIV)\s*="),
    "ev_setter": re.compile(r"\b(?:SetBoxMonData|SetMonData)\s*\([^\n]*(?:MON_DATA_(?:HP_EV|ATTACK_EV|DEFENSE_EV|SPEED_EV|SPATK_EV|SPDEF_EV|EVS))"),
    "ev_helper": re.compile(r"\b(?:SetMonEVs|SetBoxMonEVs|GiveEVsToMon|GiveEVsToParty)\s*\("),
    "ev_direct_field": re.compile(r"\b(?:hpEV|attackEV|defenseEV|speedEV|spAttackEV|spDefenseEV)\s*="),
}


def inventory(root: Path) -> list[tuple[str, int, str, str]]:
    source_dirs = [root / "src", root / "include"]
    results: list[tuple[str, int, str, str]] = []
    for base in source_dirs:
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if path.suffix not in {".c", ".h"} or ".git" in path.parts:
                continue
            try:
                lines = path.read_text(encoding="utf-8").splitlines()
            except (OSError, UnicodeError):
                continue
            for number, line in enumerate(lines, 1):
                for category, pattern in PATTERNS.items():
                    if pattern.search(line):
                        results.append((category, number, path.relative_to(root).as_posix(), line.strip()))
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True, help="upstream source checkout")
    args = parser.parse_args()
    root = args.root.resolve()
    if not (root / "src").is_dir() or not (root / "include").is_dir():
        print("ERROR: --root must contain src/ and include/", file=sys.stderr)
        return 2
    rows = inventory(root)
    for category, line, path, source in rows:
        print(f"{category}\t{path}:{line}\t{source}")
    print(f"Found {len(rows)} likely IV/EV mutation or creation sites.")
    print("Manual review is required; this inventory is not a completeness proof.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
