import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PATH=ROOT/"data/systems/hm-field-usage.json"
def validate(d):
 e=[]
 if d.get("schema_version")!=1 or d.get("status")!="design_only_engine_integration_pending": e.append("invalid schema/status")
 r=d.get("core_rules",{})
 required_true=("hm_moves_are_fully_forgettable","obtained_hm_flags_persist","forgetting_hm_does_not_revoke_field_access")
 for k in required_true:
  if r.get(k) is not True:e.append(f"{k} must be true")
 required_false=("forgetting_requires_move_deleter","field_action_requires_teaching_to_party_pokemon","field_action_requires_badge","field_action_requires_known_move","hm_items_are_consumed")
 for k in required_false:
  if r.get(k) is not False:e.append(f"{k} must be false")
 if r.get("field_action_unlock_condition")!="obtain_corresponding_hm":e.append("field action must unlock when corresponding HM is obtained")
 actions=d.get("field_actions",[])
 if len(actions)<8:e.append("expected at least eight HM field actions")
 moves=[x.get("move") for x in actions]
 flags=[x.get("hm_flag") for x in actions]
 if len(moves)!=len(set(moves)):e.append("duplicate HM field action")
 if len(flags)!=len(set(flags)):e.append("duplicate HM obtained flag")
 if any(not x for x in moves+flags):e.append("every field action needs a move and persistent HM flag")
 return e
def main():
 try:d=json.loads(PATH.read_text(encoding="utf-8"))
 except Exception as x:print(x,file=sys.stderr);return 1
 e=validate(d)
 if e:print("\\n".join(e),file=sys.stderr);return 1
 print("HM field access policy: OK (design only)");return 0
if __name__=="__main__":raise SystemExit(main())
