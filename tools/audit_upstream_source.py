#!/usr/bin/env python3
"""Audit a local pokeemerald-expansion checkout before engine integration."""
from __future__ import annotations

import argparse
from pathlib import Path

EXPECTED_COMMIT = "2821e2c716f1052d1b58e3e8180cd43a30b8b103"
REQUIRED_MARKERS = {
    "src/data/gimmicks.h": ("CanMegaEvolve", "ActivateMegaEvolution", "gGimmicksInfo"),
    "src/data/items.h": ("HOLD_EFFECT_MEGA_STONE",),
    "include/constants/species.h": ("SPECIES_MEGA",),
    "src/data/pokemon/form_change_tables.h": ("SPECIES_MEGA",),
    "src/battle_gimmick.c": ("GIMMICK_MEGA",),
}
REQUIRED_FILES = (
    "Makefile",
    "config.mk",
    "src/battle_gimmick.c",
    "include/battle_gimmick.h",
    "src/data/gimmicks.h",
    "include/constants/items.h",
    "src/data/items.h",
    "include/constants/species.h",
    "src/data/pokemon/species_info.h",
    "src/data/pokemon/form_change_tables.h",
    "test/battle/form_change/mega_evolution.c",
)


def audit(root: Path, actual_commit: str, expected_commit: str = EXPECTED_COMMIT) -> list[str]:
    errors: list[str] = []
    if actual_commit.strip().lower() != expected_commit.lower():
        errors.append(
            f"wrong upstream commit: expected {expected_commit}, found {actual_commit.strip() or '(empty)'}"
        )
    for relative in REQUIRED_FILES:
        path = root / relative
        if not path.is_file():
            errors.append(f"required upstream file is missing: {relative}")
    for relative, markers in REQUIRED_MARKERS.items():
        path = root / relative
        if not path.is_file():
            continue
        content = path.read_text(encoding="utf-8", errors="replace")
        for marker in markers:
            if marker not in content:
                errors.append(f"expected integration marker {marker!r} is missing from {relative}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--upstream-dir", type=Path, required=True)
    parser.add_argument("--commit", required=True, help="Exact output of git rev-parse HEAD")
    args = parser.parse_args()
    errors = audit(args.upstream_dir, args.commit)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("Upstream source audit: OK")
    print(f"Verified commit: {args.commit}")
    print(f"Verified required files: {len(REQUIRED_FILES)}")
    print("Mega Evolution extension markers: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
