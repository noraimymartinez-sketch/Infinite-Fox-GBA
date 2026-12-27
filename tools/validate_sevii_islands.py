#!/usr/bin/env python3
"""Validate the Sevii Islands regional content plan."""
import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FILE=ROOT/"data"/"regions"/"sevii-islands-plan.json"
QUEST_FILE=ROOT/"data"/"systems"/"quest-journal.json"
def validate(d):
 e=[]
 if d.get("schema_version")!=1 or d.get("region_id")!="sevii_islands" or d.get("implementation_status")!="design_only": e.append("Invalid Sevii region identity or status")
 a=d.get("islands",[]); ids=[x.get("id") for x in a if isinstance(x,dict)]
 if len(a)!=7 or len(ids)!=7 or len(set(ids))!=7: e.append("Exactly seven unique major islands are required")
 if not all(x.get("name_es") and x.get("areas") and x.get("habitats") and x.get("unlock") for x in a if isinstance(x,dict)): e.append("Every island needs name, areas, habitats and unlock")
 if len(d.get("campaign_arcs",[]))<2: e.append("Exploration and Rocket-remnant arcs are required")
 if len(d.get("additional_locations",[]))<4: e.append("At least four additional island locations are required")
 try:
  q=json.loads(QUEST_FILE.read_text(encoding="utf-8")); qids={x.get("id") for x in q.get("side_quests",[])}
  sevii={x.get("id") for x in q.get("side_quests",[]) if x.get("region")=="sevii_islands"}
  referenced={qid for arc in d.get("campaign_arcs",[]) for qid in arc.get("quest_ids",[])}
  if not referenced.issubset(qids): e.append("Region plan references missing quest IDs")
  if len(sevii)!=len(referenced) or not sevii.issubset(referenced): e.append("Every Sevii quest must be assigned to a campaign arc")
 except (OSError,json.JSONDecodeError) as x: e.append("Unable to validate quest references: "+str(x))
 return e
def main():
 try: d=json.loads(FILE.read_text(encoding="utf-8"))
 except (OSError,json.JSONDecodeError) as x: print(f"ERROR: {x}",file=sys.stderr); raise SystemExit(1)
 e=validate(d)
 if e: print("\n".join("ERROR: "+x for x in e),file=sys.stderr); raise SystemExit(1)
 print("Sevii Islands plan: OK (7 islands; design only)")
if __name__=="__main__": main()
