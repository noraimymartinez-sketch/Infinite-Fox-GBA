#!/usr/bin/env python3
"""Validate competitive trainer teams for all archetypes and difficulty modes."""
from __future__ import annotations
import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ARCH=ROOT/"data/trainers"/"trainer-archetypes.json"
TEAMS=ROOT/"data/trainers"/"trainer-team-presets.json"
DIFFICULTIES={"normal","dificil","experto"}
STATS={"hp","attack","defense","sp_attack","sp_defense","speed"}
def validate(data,archetypes):
 errors=[]
 if data.get("status")!="design_only_not_engine_integrated":errors.append("team data must remain marked design-only")
 entries=data.get("trainer_teams")
 if not isinstance(entries,list):return ["trainer_teams must be a list"]
 expected={x["id"] for x in archetypes};found=set()
 for t in entries:
  aid=t.get("archetype_id")
  if aid in found:errors.append(f"duplicate team record: {aid}")
  found.add(aid)
  if aid not in expected:errors.append(f"unknown archetype: {aid}")
  variants=t.get("difficulty_variants",{})
  if set(variants)!=DIFFICULTIES:errors.append(f"{aid} must define normal, dificil and experto")
  for d,v in variants.items():
   members=v.get("members",[])
   if len(members)!=v.get("team_size"):errors.append(f"{aid}/{d}: team_size mismatch")
   if not 1<=len(members)<=6:errors.append(f"{aid}/{d}: team size must be 1..6")
   seen=set()
   for j,m in enumerate(members):
    p=f"{aid}/{d}/members[{j}]";species=m.get("species_key")
    if not isinstance(species,str) or not species:errors.append(f"{p}: missing species_key")
    if species in seen:errors.append(f"{p}: duplicate species in team")
    seen.add(species)
    moves=m.get("moves",[])
    if not 1<=len(moves)<=4 or len(moves)!=len(set(moves)):errors.append(f"{p}: needs 1..4 unique moves")
    ev=m.get("ev_spread",{})
    if set(ev)!=STATS:errors.append(f"{p}: EV spread must contain six stats")
    else:
     vals=list(ev.values())
     if any(not isinstance(x,int) or x<0 or x>252 for x in vals):errors.append(f"{p}: EV values must be 0..252")
     if sum(vals)>756 or sum(1 for x in vals if x)>3:errors.append(f"{p}: EV spread exceeds project limits")
    if not m.get("held_item"):errors.append(f"{p}: missing held_item")
    if not m.get("ability_source"):errors.append(f"{p}: missing ability source")
    if m.get("battle_form"):
     mega_items={"mega_gardevoir":"gardevoirite","mega_charizard_y":"charizardite_y","mega_scizor":"scizorite","mega_metagross":"metagrossite","mega_lucario":"lucarionite","mega_diancie":"diancite"}
     form=m["battle_form"].get("form_key")
     if form not in mega_items or m.get("held_item")!=mega_items.get(form):errors.append(f"{p}: Mega form and Mega Stone must match")
    if m.get("z_move_access"):
     z_items={"decidueye":"decidium_z","mimikyu":"mimikium_z","tapu_koko":"tapunium_z","kommo_o":"kommonium_z","incineroar":"incinium_z","lycanroc_dusk":"lycanium_z","pokemon_zekrom":"dragonium_z","pokemon_lunala":"lunalium_z"}
     if m.get("held_item")!=z_items.get(species):errors.append(f"{p}: Z-Crystal must match its compatible user")
 if found!=expected:errors.append(f"team coverage mismatch: {len(found)} teams for {len(expected)} archetypes")
 return errors
def main():
 a=json.loads(ARCH.read_text(encoding="utf-8"));t=json.loads(TEAMS.read_text(encoding="utf-8"))
 e=validate(t,a["archetypes"])
 if e:print("\\n".join(e),file=sys.stderr);raise SystemExit(1)
 print(f"Trainer teams: OK ({len(t['trainer_teams'])} archetypes x 3 modes = {len(t['trainer_teams'])*3} teams; design-only)")
if __name__=="__main__":main()
