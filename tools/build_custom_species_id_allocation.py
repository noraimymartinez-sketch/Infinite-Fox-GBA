#!/usr/bin/env python3
"""Build or verify deterministic proposed IDs for custom Pokémon species/forms."""
from __future__ import annotations
import argparse, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MAP_PATH=ROOT/"data/project/upstream-species-symbol-map.json"
ALLOCATION_PATH=ROOT/"data/project/custom-species-id-allocation.json"

def build_expected(mapping):
    entries=[]
    next_id=1573
    for item in mapping["project_species"]:
        if not item.get("requires_custom_species_registration"):
            continue
        entries.append({"id":next_id,"symbol":item["proposed_custom_symbol"],"kind":"custom_base_species","key":item["species_key"],"base_species_symbol":None,"base_species_id":None})
        next_id+=1
    for item in mapping["regional_forms"]:
        normalized_key=item["form_key"].removesuffix("_ir")
        entries.append({"id":next_id,"symbol":"SPECIES_"+normalized_key.upper()+"_IR","kind":"regional_form","key":item["form_key"],"base_species_symbol":item["base_species_symbol"],"base_species_id":item["base_species_id"]})
        next_id+=1
    project_species={x["species_key"]:x for x in mapping["project_species"]}
    for item in mapping["special_forms"]:
        base= item.get("base_species_symbol") or project_species.get(item["species_key"],{}).get("proposed_custom_symbol")
        normalized_key=item["form_key"].removesuffix("_ir")
        entries.append({"id":next_id,"symbol":"SPECIES_"+normalized_key.upper()+"_IR","kind":"awakening_form","key":item["form_key"],"base_species_symbol":base,"base_species_id":item.get("base_species_id")})
        next_id+=1
    for item in mapping["mega_forms"]:
        if not item.get("requires_custom_mega_species"):
            continue
        base_symbol=item.get("base_species_symbol") or item.get("custom_base_species_symbol")
        if not base_symbol:
            raise ValueError(f"{item['form_id']}: custom Mega has no base species symbol")
        base_name=base_symbol.removeprefix("SPECIES_")
        suffix=item["form_id"].removeprefix("mega_")
        if suffix.startswith(base_name.lower()):
            suffix=suffix[len(base_name):]
        suffix=suffix.removeprefix("_")
        symbol="SPECIES_"+base_name+"_MEGA"+("_"+suffix.upper() if suffix else "_IR")
        entries.append({"id":next_id,"symbol":symbol,"kind":"custom_mega_form","key":item["form_id"],"base_species_symbol":base_symbol,"base_species_id":item.get("base_species_id")})
        next_id+=1
    symbols=[x["symbol"] for x in entries]
    ids=[x["id"] for x in entries]
    if len(symbols)!=len(set(symbols)):
        raise ValueError("duplicate custom species symbols in allocation")
    if len(ids)!=len(set(ids)):
        raise ValueError("duplicate custom species IDs in allocation")
    if any(not x["base_species_symbol"] for x in entries if x["kind"]!="custom_base_species"):
        raise ValueError("one or more forms have no base species symbol")
    counts={
      "custom_base_species":sum(x["kind"]=="custom_base_species" for x in entries),
      "regional_forms":sum(x["kind"]=="regional_form" for x in entries),
      "awakening_forms":sum(x["kind"]=="awakening_form" for x in entries),
      "custom_mega_forms":sum(x["kind"]=="custom_mega_form" for x in entries),
      "total_custom_species_ids":len(entries),
      "first_proposed_id":entries[0]["id"] if entries else None,
      "last_proposed_id":entries[-1]["id"] if entries else None,
      "proposed_custom_end_id":next_id,
      "duplicate_symbols":0
    }
    return {
      "schema_version":1,
      "title_es":"Propuesta de asignación de IDs de especie personalizados",
      "upstream":{"repository":mapping["upstream"]["repository"],"commit":mapping["upstream"]["commit"],"source_path":mapping["upstream"]["source_path"],"last_upstream_species_symbol":"SPECIES_GLIMMORA_MEGA","last_upstream_species_id":1572,"custom_start_alias_id":1572,"source_symbol_count":mapping["source_symbol_count"]},
      "policy_es":"Asignación preliminar y determinista para revisión. Los IDs propuestos se calculan después del último ID upstream; no están escritos en species.h ni pueden usarse en una ROM hasta aplicar y compilar los cambios C.",
      "counts":counts,
      "entries":entries
    }

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check",action="store_true")
    p.add_argument("--write",action="store_true")
    a=p.parse_args()
    mapping=json.loads(MAP_PATH.read_text(encoding="utf-8"))
    expected=build_expected(mapping)
    if a.write:
        ALLOCATION_PATH.write_text(json.dumps(expected,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    if a.check:
        actual=json.loads(ALLOCATION_PATH.read_text(encoding="utf-8"))
        if actual!=expected:
            raise SystemExit("Custom species ID allocation is stale; regenerate with --write.")
    print(json.dumps(expected["counts"],ensure_ascii=False,sort_keys=True))
    print("Allocation proposal is internally consistent; C integration is not claimed.")
if __name__=="__main__":main()
