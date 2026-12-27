#!/usr/bin/env python3
"""Read-only PNG profile checker for future GBA sprite and tileset assets."""
from __future__ import annotations
import argparse
import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "data/visuals/gba-art-direction.json"

def png_info(path: Path):
    data = path.read_bytes()
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a valid PNG header")
    offset = 8
    info = {}
    while offset + 12 <= len(data):
        length = struct.unpack(">I", data[offset:offset+4])[0]
        kind = data[offset+4:offset+8]
        end = offset + 12 + length
        if end > len(data):
            raise ValueError("truncated PNG chunk")
        chunk = data[offset+8:offset+8+length]
        if kind == b"IHDR":
            info["width"], info["height"], info["bit_depth"], info["color_type"] = struct.unpack(">IIBB", chunk[:10])[:4]
        elif kind == b"PLTE":
            info["palette_colors"] = length // 3
        elif kind == b"tRNS":
            info["transparency_entries"] = length
        elif kind == b"IEND":
            break
        offset = end
    if "width" not in info:
        raise ValueError("missing IHDR")
    return info

def _label(path: Path):
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return path.name

def validate_asset(path: Path, profile: dict):
    errors = []
    try:
        info = png_info(path)
    except (OSError, ValueError, struct.error) as exc:
        return [f"{_label(path)}: {exc}"]
    if info["color_type"] != 3:
        errors.append(f"{_label(path)}: PNG must use indexed color (color type 3)")
    if info["bit_depth"] not in profile["bit_depth"]:
        errors.append(f"{_label(path)}: unsupported indexed bit depth {info['bit_depth']}")
    if "width" in profile and info["width"] != profile["width"]:
        errors.append(f"{_label(path)}: width must be {profile['width']}, got {info['width']}")
    if "height" in profile and info["height"] != profile["height"]:
        errors.append(f"{_label(path)}: height must be {profile['height']}, got {info['height']}")
    if "dimensions_multiple_of" in profile:
        n = profile["dimensions_multiple_of"]
        if info["width"] % n or info["height"] % n:
            errors.append(f"{_label(path)}: dimensions must be multiples of {n}")
    maximum = profile.get("palette_colors_max")
    if maximum and info.get("palette_colors", 0) > maximum:
        errors.append(f"{_label(path)}: palette has {info['palette_colors']} colors; maximum is {maximum}")
    exact = profile.get("palette_colors")
    if exact and info.get("palette_colors", 0) > exact:
        errors.append(f"{_label(path)}: palette exceeds {exact} colors")
    return errors

def collect_assets(spec, root=ROOT):
    assets = []
    for item in spec.get("assets", []):
        for key in ("front_sprite", "back_sprite"):
            if key in item:
                assets.append((item[key]["path"], spec["asset_profiles"]["pokemon_sprite"]))
    expansion_manifest = root / "data/visuals/regional-mega-assets.json"
    if expansion_manifest.exists():
        manifest = json.loads(expansion_manifest.read_text(encoding="utf-8"))
        for item in manifest.get("assets", []):
            for key in ("front_sprite", "back_sprite"):
                if key in item:
                    assets.append((item[key]["path"], spec["asset_profiles"]["pokemon_sprite"]))
    awakening_manifest = root / "data/visuals/legendary-awakening-assets.json"
    if awakening_manifest.exists():
        manifest = json.loads(awakening_manifest.read_text(encoding="utf-8"))
        for item in manifest.get("assets", []):
            for key in ("front_sprite", "back_sprite"):
                if key in item:
                    assets.append((item[key]["path"], spec["asset_profiles"]["pokemon_sprite"]))
    for group in spec.get("environment_assets", []):
        assets.append((group["path"], spec["asset_profiles"][group["profile"]]))
    return assets

def validate(root=ROOT, strict=False):
    spec = json.loads((root / "data/visuals/gba-art-direction.json").read_text(encoding="utf-8"))
    missing, errors, checked = [], [], 0
    for relative, profile in collect_assets(spec):
        path = root / relative
        if not path.exists():
            missing.append(relative)
            continue
        checked += 1
        errors.extend(validate_asset(path, profile))
    if strict and missing:
        errors.extend(f"missing required visual asset: {path}" for path in missing)
    return errors, missing, checked

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict", action="store_true", help="fail when specified assets are absent")
    args = parser.parse_args()
    errors, missing, checked = validate(strict=args.strict)
    for error in errors:
        print("ERROR:", error)
    print(f"GBA visual assets: {checked} checked, {len(missing)} pending, {len(errors)} errors")
    if missing:
        print("Visual files are not yet present; this is an asset specification, not finished artwork.")
    if errors:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
