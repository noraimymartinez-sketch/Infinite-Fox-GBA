#!/usr/bin/env python3
"""Report blockers before alternate forms and Mega forms enter the GBA engine."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(relative: str):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def audit(forms_doc, species_doc, battle_doc, assets_doc):
    species_by_key = {item["species_key"]: item for item in species_doc["species"]}
    assets_by_form_key = {item["form_key"]: item for item in assets_doc["assets"] if item.get("form_key")}
    assets_by_form_id = {item["form_id"]: item for item in assets_doc["assets"] if item.get("form_id")}
    alternates = [
        item for item in forms_doc["forms"]
        if item.get("form_kind") in {"regional", "convergent"}
    ]
    regional = [item for item in alternates if item["form_kind"] == "regional"]
    convergent = [item for item in alternates if item["form_kind"] == "convergent"]
    megas = [
        item for item in battle_doc["mega_form_registry"]
        if item.get("content_pack") == "original_mega_wave_3"
    ]

    regional_missing_status = [x["form_key"] for x in regional if x.get("implementation_status") != "design_only"]
    regional_missing_stats = [
        x["form_key"] for x in regional
        if not x.get("base_stats") and x.get("engine_data_policy", {}).get("base_stats") != "copy_from_base_species"
    ]
    regional_missing_ability = [
        x["form_key"] for x in regional
        if not x.get("ability_id") and not x.get("abilities")
        and x.get("engine_data_policy", {}).get("abilities") != "copy_from_base_species"
    ]
    regional_missing_types = [
        x["form_key"] for x in regional
        if not x.get("types") and x.get("engine_data_policy", {}).get("types") != "copy_from_base_species"
    ]
    convergent_missing_species = [
        x["form_key"] for x in convergent
        if x.get("convergent_species_key", x["species_key"]) not in species_by_key
    ]
    convergent_missing_stats = [
        x["form_key"] for x in convergent
        if not species_by_key.get(x.get("convergent_species_key", x["species_key"]), {}).get("base_stats")
    ]
    convergent_missing_abilities = [
        x["form_key"] for x in convergent
        if not species_by_key.get(x.get("convergent_species_key", x["species_key"]), {}).get("abilities")
    ]
    mega_bad_budget = []
    mega_missing_ability = []
    mega_missing_stone = []
    for item in megas:
        delta = item.get("base_stat_delta", {})
        if len(delta) != 6 or sum(delta.values()) != item.get("stat_budget"):
            mega_bad_budget.append(item["form_id"])
        if not item.get("ability_id"):
            mega_missing_ability.append(item["form_id"])
        if not item.get("mega_stone"):
            mega_missing_stone.append(item["form_id"])

    missing_assets = sorted(
        [x["form_key"] for x in alternates if assets_by_form_key.get(x["form_key"], {}).get("production_status") != "created"]
        + [x["form_id"] for x in megas if assets_by_form_id.get(x["form_id"], {}).get("production_status") != "created"]
    )
    total_expected = len(alternates) + len(megas)
    return {
        "counts": {
            "regional_forms": len(regional),
            "convergent_forms": len(convergent),
            "original_mega_forms": len(megas),
            "expected_visual_asset_sets": total_expected,
        },
        "policies": {
            "regional_forms_using_base_species_data_policy": [
                x["form_key"] for x in regional
                if x.get("engine_data_policy", {}).get("base_stats") == "copy_from_base_species"
                and x.get("engine_data_policy", {}).get("abilities") == "copy_from_base_species"
            ]
        },
        "blockers": {
            "regional_forms_missing_design_status": regional_missing_status,
            "regional_forms_missing_base_stats_or_copy_policy": regional_missing_stats,
            "regional_forms_missing_ability_or_copy_policy": regional_missing_ability,
            "regional_forms_missing_types_or_copy_policy": regional_missing_types,
            "convergent_forms_missing_species_record": convergent_missing_species,
            "convergent_forms_missing_base_stats": convergent_missing_stats,
            "convergent_forms_missing_abilities": convergent_missing_abilities,
            "mega_forms_invalid_stat_budget": mega_bad_budget,
            "mega_forms_missing_ability": mega_missing_ability,
            "mega_forms_missing_stone": mega_missing_stone,
            "visual_assets_not_created": missing_assets,
        },
        "engine_status": "design_only_not_engine_integrated",
    }


def main():
    report = audit(
        load("data/forms/forms.json"),
        load("data/pokedex/species.json"),
        load("data/systems/battle_mechanics.json"),
        load("data/visuals/regional-mega-assets.json"),
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))
    print("\nLas políticas indican cómo preparar datos; no significan que existan registros C o una ROM compilada.")


if __name__ == "__main__":
    main()
