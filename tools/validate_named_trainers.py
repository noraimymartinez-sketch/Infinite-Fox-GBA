import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PATH=ROOT/"data/trainers/trainer-named-instances-policy.json"
def validate(d):
 e=[]
 if d.get("schema_version")!=1: e.append("schema_version must be 1")
 rules=d.get("rules",{})
 for k in ("archetypes_are_reusable","each_character_has_unique_trainer_id","same_class_can_appear_multiple_times","repeated_class_requires_distinct_character_name","each_instance_requires_individual_team_dialogue_reward"):
  if rules.get(k) is not True:e.append(f"{k} must be true")
 ex=d.get("examples",[])
 if len(ex)<2:e.append("must include repeated-class examples")
 else:
  if {x.get("character_name_es") for x in ex} < {"Miguel","Juan"}:e.append("must include Miguel and Juan example names")
  if len({x.get("trainer_id") for x in ex})!=len(ex):e.append("example trainer IDs must be unique")
  if len({x.get("archetype_id") for x in ex})!=1:e.append("examples must demonstrate a repeated archetype")
 pools=d.get("name_pool_by_region",{})
 if len(pools)!=8:e.append("must provide name pools for all eight regions")
 for region,pool in pools.items():
  if len(pool)<8 or len(pool)!=len(set(pool)):e.append(f"{region}: name pool must contain at least eight unique names")
 return e
def main():
 try:d=json.loads(PATH.read_text(encoding="utf-8"))
 except Exception as x:print(x,file=sys.stderr);return 1
 e=validate(d)
 if e:print("\n".join(e),file=sys.stderr);return 1
 print("Named trainer instance policy: OK (design only)");return 0
if __name__=="__main__":raise SystemExit(main())
