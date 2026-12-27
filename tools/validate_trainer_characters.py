import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PATH=ROOT/"data/trainers/trainer-character-instances.json"
ARCH=ROOT/"data/trainers/trainer-archetypes.json"
def validate(data,archetypes):
 e=[]
 chars=data.get("characters",[])
 ids=[x.get("trainer_id") for x in chars]
 if len(ids)!=len(set(ids)):e.append("trainer_id values must be unique")
 if len(chars)!=2*len(archetypes.get("archetypes",[])):e.append("each archetype must have exactly two named character instances")
 by={}
 for x in chars:
  by.setdefault(x.get("archetype_id"),[]).append(x)
  if not x.get("character_name_es") or not x.get("display_name_es"):e.append("every instance needs a name and display name")
  if not x.get("dialogue_id") or not x.get("reward_id"):e.append("every instance needs dialogue and reward IDs")
  if x.get("placement_status")!="awaiting_route_assignment":e.append("unplaced instances must be marked as awaiting route assignment")
  if x.get("team_id")!=x.get("archetype_id"):e.append("team_id must resolve to its archetype preset")
 for a in archetypes.get("archetypes",[]):
  group=by.get(a["id"],[])
  if len(group)!=2:e.append(f"{a['id']}: expected two named characters")
  elif len({x["character_name_es"] for x in group})!=2:e.append(f"{a['id']}: repeated class needs distinct names")
  if any(x.get("region")!=a["region"] for x in group):e.append(f"{a['id']}: character region mismatch")
 if set(by)!={x["id"] for x in archetypes.get("archetypes",[])}:e.append("character instances must cover all archetypes exactly")
 return e
def main():
 try:d=json.loads(PATH.read_text());a=json.loads(ARCH.read_text())
 except Exception as x:print(x,file=sys.stderr);return 1
 e=validate(d,a)
 if e:print("\n".join(e),file=sys.stderr);return 1
 print(f"Named trainer characters: OK ({len(d['characters'])} instances; design only)");return 0
if __name__=="__main__":raise SystemExit(main())
