#!/usr/bin/env python3
"""Validate the 30 original Mega Stone records against the Mega form registry."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data/systems/mega-stone-catalog.json"
MECHANICS = ROOT / "data/systems/battle_mechanics.json"

def validate():
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    mechanics = json.loads(MECHANICS.read_text(encoding="utf-8"))
    expected = {
        x["form_id"]: x
        for x in mechanics["mega_form_registry"]
        if x.get("content_pack") == "original_mega_wave_3"
    }
    records = catalog["mega_stones"]
    by_form = {x["mega_form_id"]: x for x in records}
    assert catalog["implementation_status"] == "design_only"
    assert len(expected) == 30, f"Expected 30 wave-3 Mega forms, got {len(expected)}"
    assert len(records) == 30, f"Expected 30 stones, got {len(records)}"
    assert len(by_form) == len(records), "Duplicate Mega form mapping"
    assert set(by_form) == set(expected), "Stone catalog does not cover the exact wave-3 Mega set"
    ids = [x["stone_id"] for x in records]
    assert len(ids) == len(set(ids)), "Duplicate Mega Stone IDs"
    for form_id, mega in expected.items():
        stone = by_form[form_id]
        assert stone["stone_id"] == mega["mega_stone"], f"Stone mismatch for {form_id}"
        assert stone["compatible_species_id"] == mega["species_id"], f"Species mismatch for {form_id}"
        assert stone["region_origin"] == mega["region_origin"], f"Region mismatch for {form_id}"
        assert stone["implementation_status"] == "design_only"
        assert stone["acquisition"]["guaranteed_once"] is True
        assert stone["completion_source"]["prerequisite"] == "main_champions"
    print(f"Validated {len(records)} original Mega Stones; design-only, no engine item IDs asserted.")

if __name__ == "__main__":
    validate()
