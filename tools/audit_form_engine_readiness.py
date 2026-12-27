#!/usr/bin/env python3
"""Report what is still missing before alternate forms and Mega forms can enter the GBA engine."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(relative: str):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def audit(forms_doc, species_doc, battle_doc, assets_doc):
    species_by_key = {item["species_key"]: item for item in species_doc["species"]}
    assets_by_form = {item["form_key"]: item for item in assets_doc["assets"] if item.get("form_key")}
    alternates = [
        item for item in forms_doc["forms"]
        if item.get("form_kind") in {"regional", "convergent"}
        and item.get("implementation_status") == "design_only"
    ]
    regional = [item for item in alternates if item["form_kind"] == "regional"]
    convergent = [item for item in alternates if item["form_kind"] == "convergent"]
    megas = [
        item for item in battle_doc["mega_form_registry"]
        if item.get("content_pack") == "original_mega_wave_3"
    ]

    regional_missing_stats = [x["form_key"] for x in regional if not x.get("base_stats")]
    regional_missing_ability = [x["form_key"] for x in regional if not x.get("ability_id") and not x.get("abilities")]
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
        key for key in [x["form_key"] for x in alternates] + [x["form_id"] for x in megas]
        if (
            assets_by_form.get(key, {}).get("production_status") != "created"
            and not any(a.get("form_key") == key and a.get("production_status") == "created" for a in assets_doc["assets"])
        )
    )
    # Mega assets use the mega form ID as their form_key in this project manifest.
    total_expected = len(alternates) + len(megas)
    return {
        "counts": {
            "regional_forms": len(regional),
            "convergent_forms": len(convergent),
            "original_mega_forms": len(megas),
            "expected_visual_asset_sets": total_expected,
        },
        "blockers": {
            "regional_forms_missing_base_stats": regional_missing_stats,
            "regional_forms_missing_ability": regional_missing_ability,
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
    print("\nEsta auditoría informa de bloqueos; no declara que el contenido esté integrado.")


if __name__ == "__main__":
    main()
