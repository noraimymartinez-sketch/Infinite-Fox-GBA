#!/usr/bin/env python3
"""Validate the staged pokeemerald-style graphics candidate pack."""
import argparse,json
from pathlib import Path
from PIL import Image

def main():
 p=argparse.ArgumentParser();p.add_argument("--root",default="build/engine-import-candidates");a=p.parse_args()
 root=Path(a.root);m=json.loads((root/"ENGINE-IMPORT-MANIFEST.json").read_text(encoding="utf-8"))
 if m["asset_count"]!=80 or len(m["assets"])!=80:raise SystemExit("Expected 80 candidate assets")
 for item in m["assets"]:
  folder=root/item["candidate_directory"]
  for name in item["files"]:
   f=folder/name
   if not f.is_file():raise SystemExit(f"Missing {f}")
  for name in ("front.png","back.png"):
   with Image.open(folder/name) as im:
    im.load()
    if im.mode!="P" or im.size!=(64,64) or im.info.get("transparency")!=0:raise SystemExit(f"Invalid {folder/name}")
    if max(im.getdata())>15:raise SystemExit(f"Palette index overflow: {folder/name}")
  for name in ("normal.pal","shiny.pal"):
   lines=(folder/name).read_text(encoding="ascii").splitlines()
   if len(lines)!=19 or lines[:2]!=["JASC-PAL","0100"] or lines[2]!="16":raise SystemExit(f"Invalid JASC palette: {folder/name}")
   for line in lines[3:]:
    vals=[int(x) for x in line.split()]
    if len(vals)!=3 or any(v<0 or v>255 for v in vals):raise SystemExit(f"Invalid RGB entry: {folder/name}")
  with Image.open(folder/"icon.png") as im:
   if im.size!=(32,32):raise SystemExit(f"Invalid icon size: {folder}")
  with Image.open(folder/"footprint.png") as im:
   if im.size!=(16,16) or im.mode!="1":raise SystemExit(f"Invalid footprint: {folder}")
  if item["registration_status"]!="NOT_REGISTERED":raise SystemExit("Candidate status must remain explicit")
 print("PASS: 80 staged candidates, 160 indexed battle sprites, 160 JASC palette files, 80 icons, and 80 footprints.")
if __name__=="__main__":main()
