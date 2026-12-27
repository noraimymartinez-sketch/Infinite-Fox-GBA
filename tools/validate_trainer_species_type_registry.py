#!/usr/bin/env python3
"""Validate the upstream-derived species type registry used by trainer audits."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/trainers/trainer-species-type-registry.json"
EXPECTED_KEYS = {
    "aerodactyl", "amoonguss", "arcanine_hisui", "arctozolt", "barraskewda",
    "baxcalibur", "cetitan", "charizard", "clefable", "clodsire", "corviknight",
    "cresselia", "decidueye", "diancie", "dragapult", "dragonite", "excadrill",
    "farigiraf", "ferrothorn", "garchomp", "gardevoir", "garganacl", "gengar",
    "gholdengo", "glimmora", "gliscor", "great_tusk", "grimmsnarl", "hatterene",
    "heatran", "hydreigon", "incineroar", "indeedee_f", "iron_hands",
    "iron_valiant", "kingambit", "kingdra", "klefki", "kommo_o",
    "landorus_therian", "lilligant_hisui", "lucario", "lycanroc_dusk",
    "metagross", "mimikyu", "ninetales_alola", "pelipper", "pincurchin",
    "primarina", "raichu_alola", "rillaboom", "rotom_wash", "sableye",
    "scizor", "seismitoad", "skarmory", "slowking_galar", "tapu_koko",
    "torkoal", "toxapex", "tyranitar", "ursaluna", "urshifu_rapid_strike",
    "venusaur", "volcarona", "walking_wake", "weavile", "whimsicott", "zapdos",
}
VALID_TYPES = {
    "normal", "fighting", "flying", "poison", "ground", "rock", "bug",
    "ghost", "steel", "fire", "water", "grass", "electric", "psychic",
    "ice", "dragon", "dark", "fairy",
}

def validate():
    data = json.loads(PATH.read_text(encoding="utf-8"))
    assert data["audit_id"] == "trainer-species-type-registry"
    assert data["status"] == "source_resolved_static_species_types_not_battle_simulation"
    assert data["upstream"]["repository"] == "rh-hideout/pokeemerald-expansion"
    assert data["upstream"]["ref"] == "master"
    assert data["upstream"]["commit_pinned"] is False
    assert len(data["upstream"]["files"]) == 9
    rows = data["species"]
    keys = [row["species_key"] for row in rows]
    assert len(keys) == len(set(keys))
    assert set(keys) == EXPECTED_KEYS
    for row in rows:
        assert row["species_symbol"].startswith("SPECIES_")
        assert 1 <= len(row["types"]) <= 2
        assert set(row["types"]) <= VALID_TYPES
        assert row["source_file"].startswith("src/data/pokemon/species_info/")
        assert len(row["source_blob_sha"]) == 40
        assert row["source_expression"]
    summary = data["summary"]
    assert summary["species_count"] == 69
    assert summary["direct_species_info"] == 66
    assert summary["family_type_macro_resolved"] == 3
    assert summary["unresolved"] == 0
    return summary

if __name__ == "__main__":
    result = validate()
    print(f"Trainer species type registry: OK ({result['species_count']} species, {result['unresolved']} unresolved).")
