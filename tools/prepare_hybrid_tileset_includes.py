#!/usr/bin/env python3
"""Enable both Emerald and FRLG tileset tables in the pinned hybrid checkout.

This is a guarded, external-checkout-only patch. It keeps the Emerald section
and opens a separate FRLG section when MAP_VERSION=hybrid.
"""
from __future__ import annotations
import argparse
import subprocess
from pathlib import Path

PINNED_UPSTREAM_COMMIT = "2821e2c716f1052d1b58e3b8180cd43a30b8b103"
REPLACEMENTS = (
    (Path("src/data/tilesets/headers.h"),
     "\n#else\n\n// FRLG tilesets",
     "\n#endif\n#if IS_FRLG || defined(HYBRID)\n\n// FRLG tilesets"),
    (Path("src/data/tilesets/graphics.h"),
     "\n#else\n\nconst u32 gTilesetTiles_Building_Frlg",
     "\n#endif\n#if IS_FRLG || defined(HYBRID)\n\nconst u32 gTilesetTiles_Building_Frlg"),
    (Path("src/data/tilesets/metatiles.h"),
     "\n#else\n\nconst u16 gMetatiles_Building_Frlg",
     "\n#endif\n#if IS_FRLG || defined(HYBRID)\n\nconst u16 gMetatiles_Building_Frlg"),
    (Path("Makefile"),
     "CPPFLAGS := $(INCLUDE_CPP_ARGS) -Wno-trigraphs -DMODERN=1 -DTESTING=$(TEST) -D$(GAME_VERSION) -std=gnu17\nifeq ($(RELEASE),1)",
     "CPPFLAGS := $(INCLUDE_CPP_ARGS) -Wno-trigraphs -DMODERN=1 -DTESTING=$(TEST) -D$(GAME_VERSION) -std=gnu17\nifeq ($(MAP_VERSION),hybrid)\noverride CPPFLAGS += -DHYBRID=1\nendif\nifeq ($(RELEASE),1)"),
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
        revision = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
        if revision != PINNED_UPSTREAM_COMMIT:
            raise ValueError(f"Upstream revision mismatch: expected {PINNED_UPSTREAM_COMMIT}, got {revision}")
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
    if args.apply:
        changed = apply_to_checkout(root)
        print(f"Hybrid tileset patch applied; changed {len(changed)} files.")
    else:
        for relative, old, new in REPLACEMENTS:
            patch_text((root / relative).read_text(encoding="utf-8"), old, new)
        print("Hybrid tileset patch validated; no files changed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
