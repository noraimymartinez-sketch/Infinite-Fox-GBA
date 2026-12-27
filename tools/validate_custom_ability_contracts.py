#!/usr/bin/env python3
"""Validate custom ability design contracts and holder references."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(p): return json.loads((ROOT/p).read_text(encoding="utf-8"))
def main():
    manifest=load("data/project/custom-ability-engine-contracts.json")
    catalog=load("data/abilities/abilities.json")["abilities"]
    species=load("data/pokedex/species.json")["species"]
    engine=load("data/project/upstream-ability-symbol-map.json") if (ROOT/"data/project/upstream-ability-symbol-map.json").exists() else None
    ids=[x["ability_id"] for x in manifest["entries"]]
    errors=[]
    if len(ids)!=len(set(ids)): errors.append("Duplicate custom ability contract IDs")
    expected={"moonlight_guard","colossus_engine","solar_lance","lunar_eclipse","life_sanctuary","dusk_reaper","astral_dream"}
    if set(ids)!=expected: errors.append("Custom ability contract set does not match the seven known project-only abilities")
    for row in manifest["entries"]:
        ability=next((x for x in catalog if x["ability_id"]==row["ability_id"]),None)
        if ability is None: errors.append(f"{row['ability_id']}: missing from ability catalog")
        elif (row["name_es"],row["description_es"],row["effect_key"])!=(ability["name_es"],ability["description_es"],ability["effect_key"]):
            errors.append(f"{row['ability_id']}: catalog metadata mismatch")
        holders=sorted(x["species_key"] for x in species if row["ability_id"] in x.get("abilities",[]))
        recorded=sorted(x["species_key"] for x in row["holders"])
        if holders!=recorded: errors.append(f"{row['ability_id']}: holder references mismatch")
        if row["upstream_symbol_status"]!="not_present_in_pinned_engine_enum": errors.append(f"{row['ability_id']}: upstream status must be re-audited")
        if row["engine_handler_status"]!="not_implemented": errors.append(f"{row['ability_id']}: cannot claim handler implemented")
        if row["proposed_behavior"]["status"]!="proposal_requires_design_approval": errors.append(f"{row['ability_id']}: proposal status missing")
    if errors:
        print("\n".join("ERROR: "+x for x in errors)); raise SystemExit(1)
    print(f"PASS: {len(ids)} custom ability contracts match the ability catalog and species holders.")
    print("NOTE: behaviors are proposals; no battle handlers are implemented.")
if __name__=="__main__": main()
