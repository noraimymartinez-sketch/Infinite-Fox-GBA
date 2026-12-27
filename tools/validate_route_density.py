import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PATH=ROOT/"data/trainers/route-trainer-coverage-policy.json"
def validate(d):
 e=[]
 normal=d.get("route_classes",{}).get("normal",{})
 expected={"short":(2,2),"medium":(3,3),"long":(4,4),"very_long":(5,5)}
 density=normal.get("density_by_length",{})
 for k,(target,maximum) in expected.items():
  x=density.get(k,{})
  if x.get("target")!=target or x.get("maximum")!=maximum:e.append(f"{k} route density must be {target}, maximum {maximum}")
 if normal.get("min_trainers")!=2:e.append("normal routes must retain at least two trainers")
 optional=d.get("route_classes",{}).get("optional",{})
 if optional.get("max_target_trainers")!=3:e.append("optional routes should not exceed three planned trainers")
 if not any("nombre propio" in x and "arquetipo" in x for x in d.get("placement_rules",[])):e.append("must permit repeated archetypes with distinct named characters")
 return e
def main():
 try:d=json.loads(PATH.read_text(encoding="utf-8"))
 except Exception as x:print(x,file=sys.stderr);return 1
 e=validate(d)
 if e:print("\n".join(e),file=sys.stderr);return 1
 print("Adaptive route trainer density policy: OK (design only)");return 0
if __name__=="__main__":raise SystemExit(main())
