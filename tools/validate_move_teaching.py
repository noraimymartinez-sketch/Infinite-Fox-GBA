import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PATH=ROOT/"data/systems/move-teaching-menu.json"
def validate(d):
 e=[]
 if d.get("schema_version")!=1 or d.get("status")!="design_only_engine_integration_pending": e.append("invalid schema/status")
 if d.get("access",{}).get("entry_point")!="pokemon_party_menu" or d.get("access",{}).get("menu_label_es")!="Enseñar movimiento": e.append("must be available from Pokémon menu")
 r=d.get("rules",{})
 for k in ("never_offer_incompatible_moves","never_offer_locked_moves","verify_species_form_and_game_generation_compatibility","allow_cancel_without_changes","confirm_before_replacing","save_after_change"):
  if r.get(k) is not True: e.append(f"{k} must be true")
 if r.get("maximum_moves")!=4: e.append("maximum_moves must be four")
 if len(d.get("eligible_move_sources",[]))<4: e.append("all four legal move sources must be defined")
 return e
def main():
 try:d=json.loads(PATH.read_text(encoding="utf-8"))
 except Exception as x: print(x,file=sys.stderr);return 1
 e=validate(d)
 if e: print("\n".join(e),file=sys.stderr);return 1
 print("Party-menu move teaching policy: OK (design only)");return 0
if __name__=="__main__":raise SystemExit(main())
