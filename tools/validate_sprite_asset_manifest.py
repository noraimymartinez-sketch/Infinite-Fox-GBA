#!/usr/bin/env python3
"""Cross-check the 80 visual asset records against form and Mega registries."""
from __future__ import annotations
import json
from pathlib import Path

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def main():
    manifest = load("data/visuals/regional-mega-assets.json")
    forms = load("data/forms/forms.json")["forms"]
    megas = load("data/systems/battle_mechanics.json")["mega_form_registry"]
    form_by_key = {item["form_key"]: item for item in forms}
    mega_by_id = {item["form_id"]: item for item in megas}
    assets = manifest.get("assets", [])
    if manifest.get("asset_count") != 80 or len(assets) != 80:
        raise SystemExit(f"Expected 80 visual records, got {len(assets)}")
    if len(forms) != 50 or len(megas) != 30:
        raise SystemExit(f"Expected 50 forms + 30 Mega records, got {len(forms)} + {len(megas)}")
    keys, paths = set(), set()
    kinds = {"regional": 0, "mega": 0}
    for asset in assets:
        kind = asset.get("asset_kind")
        if kind not in kinds:
            raise SystemExit(f"Unknown asset kind: {kind}")
        kinds[kind] += 1
        key = asset.get("form_id") if kind == "mega" else asset.get("form_key")
        registry = mega_by_id if kind == "mega" else form_by_key
        if not key or key not in registry:
            raise SystemExit(f"Unresolved {kind} registry key: {key}")
        asset_key = asset.get("asset_key")
        if not asset_key or asset_key in keys:
            raise SystemExit(f"Missing or duplicate asset_key: {asset_key}")
        keys.add(asset_key)
        for field in ("front_sprite", "back_sprite"):
            item = asset.get(field, {})
            path = item.get("path")
            if not path or item.get("canvas_px") != [64, 64]:
                raise SystemExit(f"Invalid {field} record for {asset_key}")
            if path in paths:
                raise SystemExit(f"Duplicate graphics path: {path}")
            paths.add(path)
        palette = asset.get("palette_path")
        if not palette or palette in paths:
            raise SystemExit(f"Missing or duplicate palette path: {palette}")
        paths.add(palette)
        if not asset.get("animation_set_key"):
            raise SystemExit(f"Missing animation_set_key for {asset_key}")
    if kinds != {"regional": 50, "mega": 30}:
        raise SystemExit(f"Expected 50 regional/convergent + 30 Mega assets, got {kinds}")
    if len(paths) != 240:
        raise SystemExit(f"Expected 240 unique front/back/palette paths, got {len(paths)}")
    print("PASS: 80 visual assets resolve to registries; 160 sprite paths and 80 palettes are unique.")

if __name__ == "__main__":
    main()
