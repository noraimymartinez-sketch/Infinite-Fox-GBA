#!/usr/bin/env python3
"""Apply a narrow, reversible-in-checkout mapjson hybrid-mode patch.

Only the pinned external upstream checkout is modified. No upstream source is
copied into this repository. The patch keeps Emerald header semantics while
allowing both Hoenn/Emerald and Kanto/FRLG map and layout records.
"""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

PINNED_UPSTREAM_COMMIT = "2055c608d21511b5937f73c437a899497ea6ff08"
RELATIVE_SOURCE = Path("tools/mapjson/mapjson.cpp")

REPLACEMENTS = (
    (
        'else if (version == "emerald" || version == "firered")',
        'else if (version == "emerald" || version == "firered" || version == "hybrid")',
    ),
    (
        '''        if (region.empty()) {
            if (version == "emerald")
                region = "REGION_HOENN";
            else if (version == "firered")
                region = "REGION_KANTO";
        }
        string map_name = json_to_string(map_data, "name");

        if ((version == "emerald" && region != "REGION_HOENN")
         || (version == "firered" && region != "REGION_KANTO")) {''',
        '''        string map_name = json_to_string(map_data, "name");
        if (region.empty()) {
            if (version == "emerald")
                region = "REGION_HOENN";
            else if (version == "firered")
                region = "REGION_KANTO";
            else if (version == "hybrid")
                region = map_name.find("_Frlg") != string::npos ? "REGION_KANTO" : "REGION_HOENN";
        }

        if ((version == "emerald" && region != "REGION_HOENN")
         || (version == "firered" && region != "REGION_KANTO")
         || (version == "hybrid" && region != "REGION_HOENN" && region != "REGION_KANTO")) {''',
    ),
    (
        '''        if (layout_version.empty()) {
            if (version == "emerald")
                layout_version = "emerald";
            else if (version == "firered")
                layout_version = "frlg";
        }
        if ((version == "emerald" && layout_version != "emerald")
         || (version == "firered" && layout_version != "frlg"))
            continue;''',
        '''        if (layout_version.empty()) {
            if (version == "emerald" || version == "hybrid")
                layout_version = "emerald";
            else if (version == "firered")
                layout_version = "frlg";
        }
        if ((version == "emerald" && layout_version != "emerald")
         || (version == "firered" && layout_version != "frlg")
         || (version == "hybrid" && layout_version != "emerald" && layout_version != "frlg"))
            continue;''',
    ),
    (
        '''        if (layout_version.empty()) {
            if (version == "emerald")
                layout_version = "emerald";
            else if (version == "firered")
                layout_version = "frlg";
        }
        if ((version == "emerald" && layout_version != "emerald") || (version == "firered" && layout_version != "frlg")) {''',
        '''        if (layout_version.empty()) {
            if (version == "emerald" || version == "hybrid")
                layout_version = "emerald";
            else if (version == "firered")
                layout_version = "frlg";
        }
        if ((version == "emerald" && layout_version != "emerald")
         || (version == "firered" && layout_version != "frlg")
         || (version == "hybrid" && layout_version != "emerald" && layout_version != "frlg")) {''',
    ),
    (
        'if (version != "emerald" && version != "ruby" && version != "firered")',
        'if (version != "emerald" && version != "ruby" && version != "firered" && version != "hybrid")',
    ),
)


def patch_source(source: str) -> str:
    if "HYBRID_MAPJSON_PATCH" in source:
        return source
    updated = source
    for old, new in REPLACEMENTS:
        count = updated.count(old)
        if count != 1:
            raise ValueError(f"Expected one exact upstream anchor, found {count}: {old[:90]!r}")
        updated = updated.replace(old, new, 1)
    marker = "// HYBRID_MAPJSON_PATCH: supports Emerald + FRLG map/layout records.\n"
    return marker + updated


def apply_to_checkout(root: Path, *, verify_revision: bool = True) -> Path:
    if verify_revision:
        revision = subprocess.check_output(
            ["git", "-C", str(root), "rev-parse", "HEAD"], text=True
        ).strip()
        if revision != PINNED_UPSTREAM_COMMIT:
            raise ValueError(
                f"Upstream revision mismatch: expected {PINNED_UPSTREAM_COMMIT}, got {revision}"
            )
    source_path = root / RELATIVE_SOURCE
    source = source_path.read_text(encoding="utf-8")
    updated = patch_source(source)
    if updated != source:
        source_path.write_text(updated, encoding="utf-8")
    return source_path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True, help="Pinned upstream checkout")
    parser.add_argument("--apply", action="store_true", help="Write the patch (otherwise preview only)")
    args = parser.parse_args()
    root = args.root.resolve()
    if not args.apply:
        path = root / RELATIVE_SOURCE
        patched = patch_source(path.read_text(encoding="utf-8"))
        print(f"Hybrid mapjson patch validated; {len(patched) - len(path.read_text(encoding='utf-8'))} characters would be added.")
        return 0
    path = apply_to_checkout(root)
    print(f"Applied hybrid mapjson patch to external checkout: {path}")
    print("Build using MAP_VERSION=hybrid; this is an experimental compile, not a gameplay validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
