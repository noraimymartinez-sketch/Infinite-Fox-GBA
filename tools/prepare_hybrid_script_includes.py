#!/usr/bin/env python3
"""Enable the pinned upstream FRLG map-script include block for hybrid builds.

The upstream event_scripts.s keeps Kanto/FRLG map scripts behind IS_FRLG.
Hybrid Emerald builds need that block as well. This guarded patch changes only
the external, pinned upstream checkout used by the experimental workflow.
"""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

PINNED_UPSTREAM_COMMIT = "2821e2c716f1052d1b58e3b8180cd43a30b8b103"
REPLACEMENTS = (
    (
        Path("data/event_scripts.s"),
        ".if IS_FRLG",
        ".if IS_FRLG || HYBRID",
    ),
    (
        Path("Makefile"),
        "ASFLAGS := -mcpu=arm7tdmi -march=armv4t -meabi=5 --defsym MODERN=1 --defsym $(GAME_VERSION)=1",
        "ASFLAGS := -mcpu=arm7tdmi -march=armv4t -meabi=5 --defsym MODERN=1 --defsym $(GAME_VERSION)=1\nifeq ($(MAP_VERSION),hybrid)\nASFLAGS += --defsym HYBRID=1\nendif",
    ),
)


def patch_text(source: str, old: str, new: str) -> str:
    if new in source:
        return source
    count = source.count(old)
    if count != 1:
        raise ValueError(f"Expected one exact upstream anchor, found {count}: {old!r}")
    return source.replace(old, new, 1)


def apply_to_checkout(root: Path, *, verify_revision: bool = True) -> list[Path]:
    if verify_revision:
        revision = subprocess.check_output(
            ["git", "-C", str(root), "rev-parse", "HEAD"], text=True
        ).strip()
        if revision != PINNED_UPSTREAM_COMMIT:
            raise ValueError(
                f"Upstream revision mismatch: expected {PINNED_UPSTREAM_COMMIT}, got {revision}"
            )
    changed = []
    for relative, old, new in REPLACEMENTS:
        path = root / relative
        source = path.read_text(encoding="utf-8")
        updated = patch_text(source, old, new)
        if updated != source:
            path.write_text(updated, encoding="utf-8")
            changed.append(path)
    return changed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    if not args.apply:
        for relative, old, new in REPLACEMENTS:
            patch_text((root / relative).read_text(encoding="utf-8"), old, new)
        print("Hybrid FRLG script-include patch validated; no files changed.")
        return 0
    changed = apply_to_checkout(root)
    print(f"Hybrid FRLG script-include patch applied; changed {len(changed)} files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
