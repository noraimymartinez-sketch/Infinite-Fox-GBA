#!/usr/bin/env python3
"""Validate references shared by species, forms, abilities, and regions."""
from __future__ import annotations
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
# Canonical species and abilities supplied by the pinned upstream game data.
BASE_GAME_SPECIES = {"raichu", "growlithe", "vulpix", "corsola", "magnemite", "phanpy", "slugma", "noctowl", "shinx", "lapras", "rattata", "paras", "ponyta", "ledyba", "mareep", "sneasel", "cacnea", "numel", "spheal", "dunsparce", "wingull", "stantler", "burmy", "buizel", "trubbish", "yamask", "flabebe", "skiddo", "yungoos", "mareanie", "sandshrew", "oddish", "geodude", "hoothoot", "sudowoodo", "lotad", "aron", "tropius", "krabby", "snover", "buneary", "skorupi", "deerling", "joltik", "espurr", "honedge", "cutiefly", "rockruff"}
BASE_GAME_ABILITIES = {"chlorophyll", "flower_veil", "levitate", "infiltrator", "solid_rock", "regenerator", "tough_claws", "swift_swim", "prankster", "flame_body", "sand_force", "lightning_rod", "sturdy", "overgrow"}
FILES = {
    "species": ROOT / "data/pokedex/species.json",
    "forms": ROOT / "data/forms/forms.json",
    "abilities": ROOT / "data/abilities/abilities.json",
    "regions": ROOT / "data/regions/regions.json",
}

def _keys(catalog: Any, collection: str, key_field: str, label: str, errors: list[str]) -> set[str]:
    if not isinstance(catalog, dict) or not isinstance(catalog.get(collection), list):
        errors.append(f"{label} catalog must contain a '{collection}' list")
        return set()
    result = set()
    for i, item in enumerate(catalog[collection]):
        if isinstance(item, dict) and isinstance(item.get(key_field), str):
            result.add(item[key_field])
        else:
            errors.append(f"{label}[{i}] has no valid {key_field}")
    return result

def validate_links(species: Any, forms: Any, abilities: Any, regions: Any) -> list[str]:
    errors: list[str] = []
    species_keys = _keys(species, "species", "species_key", "species", errors)
    ability_keys = _keys(abilities, "abilities", "ability_id", "abilities", errors)
    region_keys = _keys(regions, "regions", "region_key", "regions", errors)
    if not isinstance(species, dict) or not isinstance(species.get("species"), list):
        return errors
    for i, entry in enumerate(species["species"]):
        if not isinstance(entry, dict):
            continue
        refs = entry.get("abilities", [])
        if isinstance(refs, list):
            for key in refs:
                if key not in ability_keys and key not in BASE_GAME_ABILITIES:
                    errors.append(f"species[{i}] references unknown ability '{key}'")
    if not isinstance(forms, dict) or not isinstance(forms.get("forms"), list):
        errors.append("forms catalog must contain a 'forms' list")
        return errors
    for i, entry in enumerate(forms["forms"]):
        if not isinstance(entry, dict):
            continue
        species_key = entry.get("species_key")
        if species_key not in species_keys and species_key not in BASE_GAME_SPECIES:
            errors.append(f"forms[{i}] references unknown species '{species_key}'")
        if entry.get("form_kind") in {"regional", "convergent"}:
            region_key = entry.get("region_key")
            if region_key not in region_keys:
                errors.append(f"forms[{i}] references unknown region '{region_key}'")
    return errors

def main() -> None:
    loaded = {}
    for name, path in FILES.items():
        try:
            loaded[name] = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"ERROR: Cannot read {path.relative_to(ROOT)}: {exc}", file=sys.stderr)
            raise SystemExit(1)
    errors = validate_links(loaded["species"], loaded["forms"], loaded["abilities"], loaded["regions"])
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
    print("Cross-catalog references: OK")

if __name__ == "__main__":
    main()
