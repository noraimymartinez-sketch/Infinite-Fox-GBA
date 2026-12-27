#!/usr/bin/env python3
"""Render review-only ability enum and AbilityInfo C fragments."""
import argparse,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MANIFEST=ROOT/"data/project/custom-ability-engine-allocation.json"
ENUM=ROOT/"data/project/abilities-custom-enum.proposal.inc"
INFO=ROOT/"data/project/abilities-custom-info.proposal.inc"
def render(data):
 entries=data["entries"]; upstream=data["upstream"]
 ids=[e["id"] for e in entries]; symbols=[e["symbol"] for e in entries]
 first=upstream["last_upstream_ability_id"]+1
 if ids!=list(range(first,first+len(entries))): raise ValueError("custom ability IDs must be contiguous after upstream")
 if len(symbols)!=len(set(symbols)): raise ValueError("duplicate ability symbols")
 for e in entries:
  if not e["symbol"].startswith("ABILITY_"): raise ValueError("invalid ability symbol")
  if not e["name_es"] or not e["description_es"]: raise ValueError("missing localized ability text")
  if e["handler_status"]!="not_implemented" or e["handler_symbol"] is not None: raise ValueError("proposal must not claim handlers")
  if e["behavior_contract_status"]!="proposal_requires_design_approval": raise ValueError("behavior contract not approved")
  if not 0<=e["ai_rating_proposal"]<=10: raise ValueError("AI rating proposal must be 0..10")
 enum=["/* GENERATED PROPOSAL ONLY: not included by the engine build. */",f"/* Upstream: {upstream['repository']} @ {upstream['commit']} */","/* Insert before ABILITIES_COUNT_GEN9 only after implementing and testing handlers. */"]
 info=["/* GENERATED PROPOSAL ONLY: AbilityInfo records; not included by the engine build. */","/* Spanish display text. AI ratings are provisional design values. */"]
 for e in entries:
  enum.append(f"    {e['symbol']} = {e['id']}, /* {e['ability_id']} */")
  name=e["name_es"].replace("\\","\\\\").replace('"','\\"')
  desc=e["description_es"].replace("\\","\\\\").replace('"','\\"')
  info.extend([f"    [{e['symbol']}] =","    {",f'        .name = _("{name}"),',f'        .description = COMPOUND_STRING("{desc}"),',f"        .aiRating = {e['ai_rating_proposal']},","    },",""])
 return "\\n".join(enum)+"\\n","\\n".join(info).rstrip()+"\\n"
def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("--write",action="store_true"); p.add_argument("--check",action="store_true"); a=p.parse_args()
 data=json.loads(MANIFEST.read_text(encoding="utf-8")); enum,info=render(data)
 for path,content in ((ENUM,enum),(INFO,info)):
  if a.write: path.write_text(content,encoding="utf-8")
  elif a.check and (not path.exists() or path.read_text(encoding="utf-8")!=content): raise SystemExit(f"{path.name} is stale; regenerate with --write")
 if a.write or a.check: print(f"Validated {len(data['entries'])} ability IDs and AbilityInfo proposals; handlers remain unimplemented.")
 else: print(enum+"\\n"+info,end="")
if __name__=="__main__": main()
