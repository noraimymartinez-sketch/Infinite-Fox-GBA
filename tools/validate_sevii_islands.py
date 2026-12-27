#!/usr/bin/env python3
"""Validate the Sevii Islands regional content plan."""
import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]\nFILE=ROOT/"data"/"regions"/"sevii-islands-plan.json"\nQUEST_FILE=ROOT/"data"/"systems"/"quest-journal.json"
def validate(d):
 e=[]
 if d.get("schema_version")!=1 or d.get("region_id")!="sevii_islands" or d.get("implementation_status")!="design_only": e.append("Invalid Sevii region identity or status")
 a=d.get("islands",[]); ids=[x.get("id") for x in a if isinstance(x,dict)]
 if len(a)!=7 or len(ids)!=7 or len(set(ids))!=7: e.append("Exactly seven unique major islands are required")
 if not all(x.get("name_es") and x.get("areas") and x.get("habitats") and x.get("unlock") for x in a if isinstance(x,dict)): e.append("Every island needs name, areas, habitats and unlock")
 if len(d.get("campaign_arcs",[]))<2: e.append("Exploration and Rocket-remnant arcs are required")
 if len(d.get("additional_locations",[]))<4: e.append("At least four additional island locations are required")
 return e
def main():
 try: d=json.loads(FILE.read_text(encoding="utf-8"))
 except (OSError,json.JSONDecodeError) as x: print(f"ERROR: {x}",file=sys.stderr); raise SystemExit(1)
 e=validate(d)
 if e: print("\\n".join("ERROR: "+x for x in e),file=sys.stderr); raise SystemExit(1)
 print("Sevii Islands plan: OK (7 islands; design only)")
if __name__=="__main__": main()
