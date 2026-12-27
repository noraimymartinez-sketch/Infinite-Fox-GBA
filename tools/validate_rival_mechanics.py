#!/usr/bin/env python3
"""Validate staged rival battle-phenomena progression."""
import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FILE=ROOT/"data"/"systems"/"rival-mechanics-progression.json"
EXPECTED={"mega_evolution","z_moves","dynamax","gigantamax","terastallization"}
def validate(d):
 e=[]
 if d.get("schema_version")!=1 or d.get("implementation_status")!="design_only": e.append("Invalid schema or implementation status")
 rules=d.get("global_rules",{})
 for k in ("rival_never_uses_locked_mechanics","unlock_event_must_be_completed_by_player","one_major_phenomenon_per_trainer_battle","one_activation_per_trainer_battle","no_mechanic_stacking_on_same_pokemon"):
  if rules.get(k) is not True: e.append("Required rival rule missing: "+k)
 stages=d.get("progression",[]); ids=[x.get("mechanic") for x in stages if isinstance(x,dict)]
 if set(ids)!=EXPECTED or len(ids)!=len(EXPECTED): e.append("Each of the five mechanics must have one progression stage")
 for x in stages:
  if not x.get("unlock_event") or not x.get("first_region") or not x.get("first_use_context") or not x.get("trainer_tiers"): e.append("Every stage needs unlock, region, context and trainer tiers")
 return e
def main():
 try: d=json.loads(FILE.read_text(encoding="utf-8"))
 except (OSError,json.JSONDecodeError) as x: print("ERROR:",x,file=sys.stderr); raise SystemExit(1)
 errors=validate(d)
 if errors: print("\n".join("ERROR: "+x for x in errors),file=sys.stderr); raise SystemExit(1)
 print("Rival mechanics progression: OK (5 mechanics; design only)")
if __name__=="__main__": main()
