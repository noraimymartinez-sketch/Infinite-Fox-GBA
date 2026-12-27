import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
POLICY=ROOT/"data/trainers/trainer-moveset-strategy-policy.json"
ARCH=ROOT/"data/trainers/trainer-archetypes.json"
TEAMS=ROOT/"data/trainers/trainer-team-presets.json"
def validate(policy,archetypes,teams):
 e=[]
 roles={x["battle_role"] for x in archetypes["archetypes"]}
 if set(policy.get("roles",{}))!=roles:e.append("every trainer battle_role must have exactly one move strategy profile")
 team_roles={x["battle_role"] for x in teams["trainer_teams"]}
 if team_roles!=roles:e.append("team presets and archetype roles must match")
 if len(teams.get("trainer_teams",[]))!=len(archetypes.get("archetypes",[])):e.append("every archetype must have a trainer team preset")
 for t in teams.get("trainer_teams",[]):
  for diff,variant in t.get("difficulty_variants",{}).items():
   for member in variant.get("members",[]):
    moves=member.get("moves",[])
    if len(moves) not in (3,4):e.append(f"{t['archetype_id']}/{diff}/{member.get('species_key')}: requires 3 or 4 moves")
    if len(moves)!=len(set(moves)):e.append(f"{t['archetype_id']}/{diff}/{member.get('species_key')}: duplicate move")
    if not isinstance(member.get("battle_role"), str) or not member.get("battle_role").strip():e.append(f"{t['archetype_id']}: member must declare a tactical role")
 if policy.get("legality_requirements") is None or len(policy["legality_requirements"])<5:e.append("move legality requirements incomplete")
 return e
def main():
 try:
  p=json.loads(POLICY.read_text());a=json.loads(ARCH.read_text());t=json.loads(TEAMS.read_text())
 except Exception as x:print(x,file=sys.stderr);return 1
 e=validate(p,a,t)
 if e:print("\n".join(e),file=sys.stderr);return 1
 print("Trainer strategic moveset structure: OK; move legality still needs upstream engine audit");return 0
if __name__=="__main__":raise SystemExit(main())
