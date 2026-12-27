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
 hm=d.get("hm_rules",{})
 forgetting=hm.get("forgetting",{})
 for k in ("hms_are_ordinary_forgettable_moves","can_forget_from_party_menu","can_forget_from_pc_menu","must_not_lock_move_slot"):
  if forgetting.get(k) is not True: e.append(f"HM forgetting {k} must be true")
 if forgetting.get("requires_move_deleter") is not False: e.append("HMs must not require Move Deleter")
 field=hm.get("field_use",{})
 for k in ("requires_teaching_move_to_pokemon","requires_badge","requires_move_known_by_party_pokemon","requires_hm_item_consumption"):
  if field.get(k) is not False: e.append(f"HM field use {k} must be false")
 if field.get("unlock_condition")!="corresponding_hm_obtained" or field.get("check_only_obtained_hm_flag") is not True: e.append("HM field use must depend only on obtained-HM flag")
 if not hm.get("hm_field_actions"): e.append("HM field actions list is empty")
 return e
def main():
 try:d=json.loads(PATH.read_text(encoding="utf-8"))
 except Exception as x: print(x,file=sys.stderr);return 1
 e=validate(d)
 if e: print("\n".join(e),file=sys.stderr);return 1
 print("Party-menu move teaching and HM policy: OK (design only)")
 return 0
if __name__=="__main__":raise SystemExit(main())
