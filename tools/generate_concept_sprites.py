#!/usr/bin/env python3
"""Generate first-pass 4bpp-compatible concept sprites and RGB555 palettes.

These are original placeholder concepts, not final species-faithful artwork.
They deliberately use only the project's own deterministic pixel-art shapes.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import struct
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
TYPE_COLORS = {
    "normal": (190, 180, 150), "fire": (235, 92, 42), "water": (55, 145, 220),
    "electric": (238, 196, 45), "grass": (85, 170, 75), "ice": (130, 205, 225),
    "fighting": (190, 75, 65), "poison": (160, 90, 180), "ground": (190, 145, 80),
    "flying": (145, 170, 220), "psychic": (225, 105, 155), "bug": (155, 175, 55),
    "rock": (165, 145, 105), "ghost": (115, 95, 155), "dragon": (105, 100, 205),
    "dark": (90, 80, 85), "steel": (155, 170, 180), "fairy": (225, 155, 205),
}
def clamp(v): return max(0, min(255, int(v)))
def mix(a, b, t): return tuple(clamp(x*(1-t)+y*t) for x,y in zip(a,b))
def palette_for(types, seed):
    base = TYPE_COLORS.get((types or ["normal"])[0], (160, 150, 145))
    second = TYPE_COLORS.get(types[1], base) if len(types or []) > 1 else mix(base, (245,220,160), .4)
    accent = mix(base, second, .5)
    dark = mix(base, (24, 22, 36), .78)
    light = mix(base, (255,255,255), .58)
    colors = [
        (0,0,0,0), (28,24,34,255), (*dark,255), (*base,255), (*light,255),
        (*accent,255), (*second,255), (*mix(second,(255,255,255),.45),255),
        (244,224,170,255), (80,65,75,255), (45,115,110,255),
        (205,110,85,255), (110,85,155,255), (235,185,70,255),
        (65,145,185,255), (235,225,215,255)
    ]
    return colors
def rgb555(color):
    r,g,b=color[:3]
    value=((r>>3)&31)|(((g>>3)&31)<<5)|(((b>>3)&31)<<10)
    return struct.pack("<H", value)
def draw_sprite(key, species, types, side):
    digest=hashlib.sha256((key+side).encode()).digest()
    p=palette_for(types,digest[0])
    img=Image.new("P",(32,32),0)
    flat=[]
    for rgba in p: flat.extend(rgba[:3])
    flat += [0]*(768-len(flat))
    img.putpalette(flat)
    d=ImageDraw.Draw(img)
    # Stable anatomy variation: compact, tall, broad, or winged silhouettes.
    shape=digest[1]%4
    cx=16+(digest[2]%3-1)
    body=(10,13,22,27) if shape in (0,2) else (9,12,23,27)
    if shape==1: body=(11,11,21,28)
    if shape==3: body=(8,15,24,26)
    # Tail and appendages are behind the body.
    tail_kind=digest[3]%4
    if tail_kind==0: d.line((cx+5,22,cx+12,18,cx+13,12),fill=1,width=3); d.line((cx+5,22,cx+12,18,cx+13,12),fill=5,width=1)
    elif tail_kind==1: d.polygon([(cx+4,22),(cx+13,17),(cx+14,22),(cx+7,25)],fill=2,outline=1)
    elif tail_kind==2: d.ellipse((cx+6,20,cx+15,27),fill=3,outline=1)
    else: d.line((cx+4,23,cx+12,26,cx+14,29),fill=1,width=3); d.line((cx+4,23,cx+12,26,cx+14,29),fill=5,width=1)
    if "flying" in (types or []) or digest[4]%5==0:
        d.polygon([(cx-5,17),(2,10),(5,21),(cx-3,23)],fill=6,outline=1)
        d.polygon([(cx+5,17),(30,10),(27,21),(cx+3,23)],fill=6,outline=1)
        d.line((cx-5,18,4,13),fill=7,width=1); d.line((cx+5,18,28,13),fill=7,width=1)
    # Feet and body.
    d.ellipse((cx-8,24,cx-2,30),fill=2,outline=1)
    d.ellipse((cx+2,24,cx+8,30),fill=2,outline=1)
    d.ellipse(body,fill=3,outline=1)
    d.ellipse((body[0]+2,body[1]+2,body[2]-2,body[3]-2),fill=4)
    # Head shape and ears/horns.
    head_y=5+(digest[5]%3)
    d.ellipse((cx-7,head_y,cx+7,head_y+12),fill=3,outline=1)
    ear=digest[6]%4
    if ear in (0,2):
        d.polygon([(cx-6,head_y+3),(cx-10,head_y-4),(cx-2,head_y+1)],fill=5,outline=1)
        d.polygon([(cx+6,head_y+3),(cx+10,head_y-4),(cx+2,head_y+1)],fill=5,outline=1)
    elif ear==1:
        d.polygon([(cx-4,head_y+1),(cx-2,head_y-6),(cx+1,head_y+1)],fill=6,outline=1)
        d.polygon([(cx+3,head_y+1),(cx+7,head_y-5),(cx+7,head_y+3)],fill=6,outline=1)
    else:
        d.ellipse((cx-10,head_y-2,cx-3,head_y+5),fill=5,outline=1)
        d.ellipse((cx+3,head_y-2,cx+10,head_y+5),fill=5,outline=1)
    if side=="front":
        d.point((cx-3,head_y+6),fill=1); d.point((cx+3,head_y+6),fill=1)
        d.line((cx-2,head_y+9,cx+2,head_y+9),fill=1,width=1)
        d.ellipse((cx-4,head_y+7,cx-2,head_y+9),fill=8)
        d.ellipse((cx+2,head_y+7,cx+4,head_y+9),fill=8)
    else:
        d.ellipse((cx-3,head_y+3,cx+3,head_y+9),fill=2)
        d.line((cx-4,head_y+13,cx+4,head_y+13),fill=5,width=2)
    # Region/Mega signature markings.
    for n in range(2+(digest[7]%3)):
        x= cx-5 + ((digest[8+n]%11))
        y= 16 + ((digest[12+n]%8))
        if side=="front": d.point((x,y),fill=5 if n%2==0 else 7)
        else: d.line((x-1,y,x+1,y),fill=5,width=1)
    if digest[9]%3==0:
        d.polygon([(cx-2,head_y-2),(cx,head_y-7),(cx+2,head_y-2)],fill=13,outline=1)
    # Upscale without smoothing; 64x64, indexed 16-color output.
    return img.resize((64,64),Image.Resampling.NEAREST),p
def load_inputs():
    forms=json.loads((ROOT/"data/forms/forms.json").read_text(encoding="utf-8"))["forms"]
    species=json.loads((ROOT/"data/pokedex/species.json").read_text(encoding="utf-8"))["species"]
    battle=json.loads((ROOT/"data/systems/battle_mechanics.json").read_text(encoding="utf-8"))["mega_form_registry"]
    manifest=json.loads((ROOT/"data/visuals/regional-mega-assets.json").read_text(encoding="utf-8"))
    types_by_species={x["species_key"]:x.get("types",["normal"]) for x in species}
    forms_by_key={x["form_key"]:x for x in forms}
    mega_by_id={x["form_id"]:x for x in battle}
    return manifest,forms_by_key,types_by_species,mega_by_id
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--output",default="build/concept-sprites")
    args=ap.parse_args()
    out=Path(args.output); out.mkdir(parents=True,exist_ok=True)
    manifest,forms,species_types,megas=load_inputs()
    index=[]
    for asset in manifest["assets"]:
        if asset["asset_kind"]=="mega":
            item=megas[asset["form_id"]]; types=item.get("types",["normal"]); key=asset["form_id"]; species=item.get("species_id","unknown")
        else:
            item=forms[asset["form_key"]]; species=item.get("species_key","unknown")
            types=item.get("types") or species_types.get(species,["normal"]); key=asset["form_key"]
        paths=[asset["front_sprite"]["path"],asset["back_sprite"]["path"],asset["palette_path"]]
        palette=None
        for side,relative in (("front",paths[0]),("back",paths[1])):
            image,palette=draw_sprite(key,species,types,side)
            target=out/relative
            target.parent.mkdir(parents=True,exist_ok=True)
            image.save(target,optimize=False,transparency=0)
        palpath=out/paths[2]; palpath.parent.mkdir(parents=True,exist_ok=True)
        palpath.write_bytes(b"".join(rgb555(c) for c in palette))
        index.append({"key":key,"name":item.get("name_es",item.get("display_name",key)),
                      "kind":asset["asset_kind"],"types":types,
                      "front":paths[0],"back":paths[1],"palette":paths[2],
                      "status":"concept_placeholder_not_final_species_art"})
    (out/"asset-index.json").write_text(json.dumps({
        "format":"GBA-compatible indexed PNG (16-color palette) + little-endian RGB555 .pal",
        "canvas":[64,64],"transparent_index":0,"asset_count":len(index),
        "art_status":"concept_placeholders_not_final_species_faithful_art",
        "assets":index
    },ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    expected=80
    pngs=list(out.rglob("*.png")); pals=list(out.rglob("*.pal"))
    if len(index)!=expected or len(pngs)!=expected*2 or len(pals)!=expected:
        raise SystemExit(f"Expected {expected} assets / {expected*2} PNGs / {expected} palettes; got {len(index)}/{len(pngs)}/{len(pals)}")
    for path in pngs:
        im=Image.open(path)
        if im.size!=(64,64) or im.mode!="P":
            raise SystemExit(f"Invalid GBA sprite: {path} {im.size} {im.mode}")
        if len(set(im.getdata()))>16:
            raise SystemExit(f"More than 16 palette indexes in {path}")
    print(f"Generated {len(index)} concept designs: {len(pngs)} indexed PNG sprites and {len(pals)} RGB555 palettes.")
if __name__=="__main__": main()
