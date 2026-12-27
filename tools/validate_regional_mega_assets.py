#!/usr/bin/env python3
"""Validate the regional-form and Mega Evolution art inventory against game data."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))
def validate(forms, battle, abilities, manifest):
    errors=[]
    ids={x.get("form_key") for x in forms.get("forms",[]) if isinstance(x,dict)}
    regional=[x for x in forms.get("forms",[]) if isinstance(x,dict) and x.get("form_kind")=="regional" and x.get("implementation_status")=="design_only"]
    convergent=[x for x in forms.get("forms",[]) if isinstance(x,dict) and x.get("form_kind")=="convergent" and x.get("implementation_status")=="design_only"]
    wave=[x for x in battle.get("mega_form_registry",[]) if isinstance(x,dict) and x.get("content_pack")=="original_mega_wave_3"]
    assets=manifest.get("assets",[])
    if len(regional)!=30: errors.append(f"expected 30 regional forms, got {len(regional)}")
    if len(convergent)!=20: errors.append(f"expected 20 new convergent forms, got {len(convergent)}")
    if len(wave)!=30: errors.append(f"expected 30 new Mega forms, got {len(wave)}")
    if manifest.get("asset_count")!=80 or len(assets)!=80: errors.append("visual manifest must contain exactly 80 new-form assets")
    ability_ids={x.get("ability_id") for x in abilities.get("abilities",[]) if isinstance(x,dict)}
    mega_ids={x.get("form_id") for x in wave}
    asset_forms=[x.get("form_key") for x in assets if x.get("asset_kind") in {"regional","convergent"}]
    asset_megas=[x.get("form_id") for x in assets if x.get("asset_kind")=="mega"]
    if set(asset_forms)!=set(x.get("form_key") for x in regional+convergent) or len(asset_forms)!=50:
        errors.append("sprite inventory does not cover each regional/convergent form exactly once")
    if set(asset_megas)!=mega_ids or len(asset_megas)!=30:
        errors.append("sprite inventory does not cover each new Mega form exactly once")
    for f in wave:
        if f.get("ability_id") not in ability_ids: errors.append(f"{f.get('form_id')} references missing ability {f.get('ability_id')}")
        if not f.get("mega_stone"): errors.append(f"{f.get('form_id')} has no Mega Stone")
    for asset in assets:
        for side in ("front_sprite","back_sprite"):
            entry=asset.get(side,{})
            path=entry.get("path","")
            if not path.startswith("graphics/pokemon/") or not path.endswith(".png"):
                errors.append(f"{asset.get('asset_key')} has invalid {side} path")
            if entry.get("canvas_px") != [64,64]: errors.append(f"{asset.get('asset_key')} {side} must use a 64x64 canvas")
        if not re.fullmatch(r"[a-z0-9_]+",asset.get("animation_set_key","")):
            errors.append(f"{asset.get('asset_key')} has invalid animation key")
    if manifest.get("implementation_status")!="asset_specification_only": errors.append("asset manifest must remain explicitly specification-only")
    return errors
def main():
    errors=validate(load("data/forms/forms.json"),load("data/systems/battle_mechanics.json"),load("data/abilities/abilities.json"),load("data/visuals/regional-mega-assets.json"))
    if errors:
        print("\n".join("ERROR: "+e for e in errors),file=sys.stderr);raise SystemExit(1)
    print("Regional and Mega asset inventory: OK (50 forms, 30 Megas, 80 visual specifications; concept art generated separately)")
if __name__=="__main__": main()
