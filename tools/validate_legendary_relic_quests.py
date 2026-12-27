#!/usr/bin/env python3
"""Validate seven added legendary relic quests and the simultaneous Unova dragon fusion."""
from __future__ import annotations
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
JOURNAL=ROOT/"data/systems/quest-journal.json"
PLAN=ROOT/"data/regions/legendary-expeditions-plan.json"
CATALOG=ROOT/"data/systems/legendary-relic-quests.json"
SPECIES=ROOT/"data/pokedex/species.json"
EXPECTED={"regigigas","solgaleo","lunala","xerneas","yveltal","cresselia"}
def validate(journal,plan,catalog,species_data):
 errors=[]
 quests={q.get("id"):q for q in journal.get("side_quests",[])}
 entries=catalog.get("items",[])
 if len(entries)!=7: errors.append("Expected seven additional relic quest entries")
 for e in entries:
  q=quests.get(e.get("quest_id"))
  if not q: errors.append(f"Missing quest {e.get('quest_id')}"); continue
  item=e.get("item_id")
  pr=next((r for r in q.get("rewards",[]) if r.get("kind")=="pokemon"),None)
  if not pr or pr.get("held_item_id")!=item: errors.append(f"{e['quest_id']} must award its Pokémon/fusion holding {item}")
  if q.get("boss_power_up",{}).get("awakening_item_id")!=item: errors.append(f"{e['quest_id']} boss must activate {item}")
  if not any(r.get("item_id")==item for r in q.get("rewards",[])): errors.append(f"{e['quest_id']} must list its relic reward")
  if len(q.get("objectives",[]))<2: errors.append(f"{e['quest_id']} needs at least two objectives")
 targets={e.get("species") for e in entries}
 if targets!={"dracosmico"}|EXPECTED: errors.append(f"Relic target roster mismatch: {sorted(targets)}")
 fusion=next((x for x in plan.get("fusion_arcs",[]) if x.get("id")=="unova_dragon_triad"),None)
 if not fusion: errors.append("Missing Unova dragon triad fusion arc")
 else:
  if set(fusion.get("participants",[]))!={"RESHIRAM","KYUREM","ZEKROM"}: errors.append("Fusion must include Reshiram, Kyurem and Zekrom")
  if fusion.get("fusion_rule")!="kyurem_fuses_with_reshiram_and_zekrom_simultaneously" or fusion.get("choice_required") is not False: errors.append("Kyurem must fuse with both dragons simultaneously, without a choice")
  if fusion.get("fusion_result")!="pokemon_dracosmico": errors.append("Fusion result must be Dracósmico")
 species_keys={x.get("species_key") for x in species_data.get("species",[])}
 if "pokemon_dracosmico" not in species_keys: errors.append("Dracósmico missing from species catalog")
 for participant in ("pokemon_reshiram","pokemon_kyurem","pokemon_zekrom"):
  if participant not in species_keys: errors.append(f"Fusion participant missing from species catalog: {participant}")
 quest=quests.get("side_legendary_dracosmico")
 contract=(quest or {}).get("fusion_contract",{})
 if set(contract.get("participants",[]))!={"pokemon_reshiram","pokemon_kyurem","pokemon_zekrom"}: errors.append("Dracósmico quest must reference all three canonical fusion participants")
 if contract.get("fusion_rule")!="kyurem_fuses_with_reshiram_and_zekrom_simultaneously" or contract.get("choice_required") is not False: errors.append("Dracósmico quest must enforce one simultaneous fusion with no branching choice")
 if contract.get("fusion_result")!="pokemon_dracosmico": errors.append("Dracósmico quest must resolve to the canonical fusion species")
 if not any(x.get("event")=="simultaneous_triad_fusion" for x in fusion.get("scene_sequence",[])) if fusion else True: errors.append("Fusion arc must document the simultaneous fusion scene")
 return errors
def main():
 data=[json.loads(p.read_text(encoding="utf-8")) for p in (JOURNAL,PLAN,CATALOG,SPECIES)]
 errors=validate(*data)
 if errors: raise SystemExit("\n".join("ERROR: "+e for e in errors))
 print("Additional legendary relic quests: OK (6 relic guardians + simultaneous three-dragon fusion; design only)")
if __name__=="__main__": main()
