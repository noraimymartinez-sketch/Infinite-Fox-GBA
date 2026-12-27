#!/usr/bin/env python3
"""Validate the project species-symbol map against its source registries."""
from __future__ import annotations
import argparse, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(root,rel): return json.loads((root/rel).read_text(encoding="utf-8"))
def validate(root=ROOT):
    mapping=read(root,"data/project/upstream-species-symbol-map.json")
    forms=read(root,"data/forms/forms.json")["forms"]
    megas=read(root,"data/systems/battle_mechanics.json")["mega_form_registry"]
    dex=read(root,"data/pokedex/species.json")["species"]
    regional={x["form_key"]:x for x in mapping["regional_forms"]}
    convergent={x["form_key"]:x for x in mapping["convergent_forms"]}
    special={x["form_key"]:x for x in mapping["special_forms"]}
    mega={x["form_id"]:x for x in mapping["mega_forms"]}
    species={x["species_key"]:x for x in mapping["project_species"]}
    errors=[]
    expected_regional={x["form_key"] for x in forms if x.get("form_kind")=="regional"}
    expected_convergent={x["form_key"] for x in forms if x.get("form_kind")=="convergent"}
    expected_special={x["form_key"] for x in forms if x.get("form_kind")=="special"}
    expected_mega={x["form_id"] for x in megas}
    expected_species={x["species_key"] for x in dex}
    for label,actual,expected in [("regional forms",set(regional),expected_regional),("convergent forms",set(convergent),expected_convergent),("special forms",set(special),expected_special),("Mega forms",set(mega),expected_mega),("project species",set(species),expected_species)]:
        if actual!=expected: errors.append(f"{label}: missing={sorted(expected-actual)} extra={sorted(actual-expected)}")
    unresolved_regional=[k for k,v in regional.items() if not v.get("base_species_symbol") or v.get("base_species_id") is None]
    unresolved_mega_base=[k for k,v in mega.items() if not v.get("requires_custom_base_species") and (not v.get("base_species_symbol") or v.get("base_species_id") is None)]
    official_mega_missing=[k for k,v in mega.items() if str(v.get("canon_status","")).startswith("official") and not v.get("upstream_mega_species_symbols")]
    if unresolved_regional: errors.append("regional base symbols unresolved: "+", ".join(unresolved_regional))
    if unresolved_mega_base: errors.append("Mega base symbols unresolved: "+", ".join(unresolved_mega_base))
    if official_mega_missing: errors.append("official Mega target symbols unresolved: "+", ".join(official_mega_missing))
    for k,v in mega.items():
        if v.get("requires_custom_base_species") != (v.get("base_species_id") is None): errors.append(f"{k}: custom-base flag inconsistent")
        if v.get("requires_custom_mega_species") != (len(v.get("upstream_mega_species_symbols",[]))==0): errors.append(f"{k}: custom-Mega flag inconsistent")
    convergent_missing=[k for k,v in convergent.items() if not v.get("custom_species_record_exists")]
    if convergent_missing: errors.append("convergent forms without project species records: "+", ".join(convergent_missing))
    missing_mega_project=[k for k,v in mega.items() if v.get("missing_project_species_record",False)]
    if missing_mega_project: errors.append("Mega forms referencing absent project species records: "+", ".join(missing_mega_project))
    summary={"regional_forms":len(regional),"regional_base_symbols_resolved":len(regional)-len(unresolved_regional),"convergent_forms":len(convergent),"special_forms":len(special),"mega_registry":len(mega),"mega_base_symbols_resolved":sum(v.get("base_species_id") is not None for v in mega.values()),"official_mega_targets_resolved":sum(str(v.get("canon_status","")).startswith("official") and bool(v.get("upstream_mega_species_symbols")) for v in mega.values()),"custom_mega_targets_required":sum(v.get("requires_custom_mega_species",False) for v in mega.values()),"project_species_records":len(species),"custom_species_registrations_required":sum(v.get("requires_custom_species_registration",False) for v in species.values()),"unresolved_special_base_symbols":sum(v.get("base_species_id") is None for v in special.values()),"special_species_resolved_in_project":sum(v.get("base_species_id") is not None or v.get("project_species_record_exists") for v in special.values()),"mega_project_species_references_missing":sum(v.get("missing_project_species_record",False) for v in mega.values())}
    return summary,errors
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--root",type=Path,default=ROOT);a=p.parse_args()
    summary,errors=validate(a.root);print(json.dumps(summary,ensure_ascii=False,sort_keys=True))
    if errors: raise SystemExit("\n".join(errors))
    print("Species symbol map is internally consistent; no engine integration is implied.")
if __name__=="__main__":main()
