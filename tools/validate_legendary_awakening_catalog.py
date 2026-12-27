#!/usr/bin/env python3
"""Cross-check legendary awakening forms against species, relics, moves and abilities."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FILES={
 "forms":ROOT/"data/forms/forms.json",
 "species":ROOT/"data/pokedex/species.json",
 "abilities":ROOT/"data/abilities/abilities.json",
 "moves":ROOT/"data/moves/moves.json",
 "relics":ROOT/"data/systems/legendary-relic-quests.json",
 "visuals":ROOT/"data/visuals/legendary-awakening-assets.json",
}
EXPECTED={"awakening_regigigas","awakening_solgaleo","awakening_lunala","awakening_xerneas","awakening_yveltal","awakening_cresselia","awakening_dracosmico"}
def validate(data):
 errors=[]
 forms={x.get("form_key"):x for x in data["forms"].get("forms",[])}
 species={x.get("species_key"):x for x in data["species"].get("species",[])}
 abilities={x.get("ability_id") for x in data["abilities"].get("abilities",[])}
 moves={x.get("move_id") for x in data["moves"].get("moves",[])}
 relics={x.get("awakening_form_id"):x for x in data["relics"].get("items",[])}
 assets={x.get("form_key") for x in data["visuals"].get("assets",[])}
 if not EXPECTED.issubset(forms): errors.append("One or more required awakening forms are missing")
 if EXPECTED != set(relics): errors.append(f"Relic catalog awakening forms mismatch: {sorted(set(relics))}")
 if EXPECTED != assets: errors.append("Sprite asset specification must cover exactly the seven awakening forms")
 for key in sorted(EXPECTED):
  f=forms.get(key)
  if not f: continue
  if f.get("species_key") not in species: errors.append(f"{key}: missing species catalog entry")
  relic=relics.get(key)
  if relic and f.get("species_key") != "pokemon_" + relic.get("species"):
   errors.append(f"{key}: species key must match the quest reward species id")
  if f.get("ability_id") not in abilities: errors.append(f"{key}: missing ability {f.get('ability_id')}")
  if f.get("signature_move_id") not in moves: errors.append(f"{key}: missing signature move {f.get('signature_move_id')}")
  r=relics.get(key)
  if r and f.get("awakening_item_id")!=r.get("item_id"): errors.append(f"{key}: form relic does not match quest relic")
  if f.get("boss_activation")!="automatic_on_boss_intro": errors.append(f"{key}: boss activation must be automatic")
  stats=f.get("base_stats",{})
  if stats and sum(stats.values())>900: errors.append(f"{key}: awakening base-stat total exceeds 900")
 return errors
def main():
 data={k:json.loads(p.read_text(encoding="utf-8")) for k,p in FILES.items()}
 errors=validate(data)
 if errors: raise SystemExit("\n".join("ERROR: "+e for e in errors))
 print(f"Legendary awakening catalog: OK ({len(EXPECTED)} forms, species, abilities, moves, relics and visual specifications)")
if __name__=="__main__": main()
