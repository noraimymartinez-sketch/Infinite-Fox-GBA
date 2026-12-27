#!/usr/bin/env python3
"""Generate distinct, original first-pass pixel-art concepts for the 80 form assets.

These procedural sprites are production sketches, not final official artwork.
"""
from __future__ import annotations
import argparse, hashlib, json, struct
from pathlib import Path
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parents[1]
TYPE={
"normal":(190,180,150),"fire":(235,92,42),"water":(55,145,220),"electric":(238,196,45),
"grass":(85,170,75),"ice":(130,205,225),"fighting":(190,75,65),"poison":(160,90,180),
"ground":(190,145,80),"flying":(145,170,220),"psychic":(225,105,155),"bug":(155,175,55),
"rock":(165,145,105),"ghost":(115,95,155),"dragon":(105,100,205),"dark":(90,80,85),
"steel":(155,170,180),"fairy":(225,155,205)}
REGION={
"kanto":(80,170,205),"johto":(165,145,205),"hoenn":(75,185,145),
"sevii_islands":(55,175,190),"sinnoh":(175,215,235),"unova":(180,145,100),
"kalos":(220,145,185),"alola":(235,175,75)}
ARCH={
"rattata":"rodent","paras":"insect","ponyta":"equine","ledyba":"insect","mareep":"sheep",
"sneasel":"feline","cacnea":"cactus","numel":"camel","spheal":"seal","dunsparce":"serpent",
"wingull":"bird","stantler":"deer","burmy":"larva","buizel":"otter","trubbish":"sack",
"yamask":"ghost","flabebe":"flower","skiddo":"goat","yungoos":"mustelid","mareanie":"starfish",
"pokemon_terrashrew":"armadillo","pokemon_luminish":"plant","pokemon_pyrodude":"rockling",
"pokemon_chronhoot":"owl","pokemon_cryslug":"slug","pokemon_coralwood":"coraltree",
"pokemon_mosslot":"turtle","pokemon_ferron":"armored","pokemon_canopius":"sauropod",
"pokemon_reefola":"coral","pokemon_shellbyte":"crab","pokemon_frostfern":"fern",
"pokemon_thumpup":"hare","pokemon_glasscorp":"scorpion","pokemon_mossbuck":"deer",
"pokemon_voltick":"mite","pokemon_psylynx":"feline","pokemon_relicedge":"sword",
"pokemon_bloomidge":"moth","pokemon_basalup":"canine",
"raichu":"rodent","growlithe":"canine","vulpix":"fox","corsola":"coral","magnemite":"orb",
"phanpy":"elephant","slugma":"slug","noctowl":"owl","shinx":"feline","lapras":"plesiosaur",
"sandslash":"armadillo","golduck":"duck","arcanine":"canine","slowking":"biped",
"xatu":"bird","jumpluff":"plant","mightyena":"wolf","ludicolo":"duck","shiftry":"biped",
"torkoal":"turtle","luxray":"feline","roserade":"flower","floatzel":"otter",
"mismagius":"ghost","krookodile":"crocodile","zoroark":"fox","haxorus":"dragon",
"golurk":"golem","talonflame":"bird","aegislash":"sword","goodra":"slug",
"pangoro":"bear","decidueye":"owl","vikavolt":"beetle","mimikyu":"ghost",
"tsareena":"biped","mudsdale":"equine","cacturne":"cactus","walrein":"seal",
"braviary":"eagle","noctowl":"owl","ninetales":"fox","butterfree":"moth",
"marowak":"biped","aerodactyl":"pterosaur","arbok":"serpent","pinsir":"beetle",
"tauros":"bull","kingdra":"seahorse","flygon":"dragon","milotic":"serpent",
"vileplume":"flower","donphan":"elephant","gardevoir":"biped","rapidash":"equine",
"umbreon":"feline","dragonite":"dragon","machamp":"biped","jolteon":"feline",
"mossling":"plant","horizon_wyrm":"dragon"}
def mix(a,b,t): return tuple(max(0,min(255,round(x*(1-t)+y*t))) for x,y in zip(a,b))
def pal(types,region,seed):
    types=types or ["normal"]; base=TYPE.get(types[0],TYPE["normal"])
    secondary=TYPE.get(types[1],mix(base,(245,225,170),.35)) if len(types)>1 else mix(base,(245,225,170),.35)
    accent=REGION.get(region,(230,190,110))
    colors=[(0,0,0,0),(22,20,30,255),(*mix(base,(15,15,25),.72),255),
      (*base,255),(*mix(base,(255,255,255),.48),255),(*secondary,255),
      (*mix(secondary,(255,255,255),.4),255),(*accent,255),
      (245,225,175,255),(65,55,75,255),(*mix(accent,(20,20,30),.5),255),
      (220,105,85,255),(100,80,155,255),(245,190,65,255),
      (65,145,165,255),(235,230,220,255)]
    return colors
def rgb555(c):
    r,g,b=c[:3]; return struct.pack("<H",((r>>3)&31)|(((g>>3)&31)<<5)|(((b>>3)&31)<<10))
def draw(key,species,types,region,kind,side,mega_note=""):
    digest=hashlib.sha256((key+side).encode()).digest()
    colors=pal(types,region,digest[0])
    im=Image.new("P",(64,64),0); flat=[]
    for c in colors: flat.extend(c[:3])
    flat += [0]*(768-len(flat)); im.putpalette(flat)
    d=ImageDraw.Draw(im); arch=ARCH.get(species, "biped")
    # All silhouettes are authored from original geometric pixel-art primitives.
    back=side=="back"; mega=kind=="mega"
    outline,shadow,body,light,accent=1,2,3,4,7
    def ell(box,fill=body,ol=outline): d.ellipse(box,fill=fill,outline=ol)
    def poly(points,fill=body,ol=outline): d.polygon(points,fill=fill,outline=ol)
    def line(points,fill=outline,width=2): d.line(points,fill=fill,width=width)
    # Species-family anatomy
    if arch in ("rodent","feline","fox","canine","wolf","mustelid","hare","bear","bull","goat","deer","equine","camel","elephant","armadillo","otter","seal","plesiosaur","crocodile","sauropod","pterosaur"):
        if arch in ("equine","bull","deer","goat","camel","elephant","sauropod","pterosaur"):
            # long-legged quadruped; body and neck/head proportions vary by family
            ell((13,24,48,43),body); ell((35,12,52,31),body)
            line([(39,28),(38,45)],shadow,5)
            for x in (19,38):
                line([(x,38),(x-2,53)],outline,4); line([(x+2,38),(x+3,52)],shadow,2)
            if arch=="equine":
                poly([(38,15),(34,5),(40,9),(44,4),(47,17)],accent)
                for y in range(16,29,4): line([(36,y),(29,y-3)],accent,3)
            elif arch in ("deer","goat","bull"):
                line([(43,15),(40,4),(45,9),(49,2)],accent,3)
                line([(48,15),(52,5),(53,11)],accent,2)
            elif arch=="camel": ell((19,17,34,31),accent)
            elif arch=="elephant":
                line([(48,23),(55,31),(53,39)],shadow,4); poly([(42,24),(48,26),(47,31)],light)
            elif arch=="sauropod":
                line([(39,25),(42,8),(49,6)],body,7); ell((45,3,55,12),body)
                line([(19,38),(18,53)],outline,4); line([(30,39),(31,53)],outline,4)
            elif arch=="pterosaur":
                poly([(30,22),(3,12),(15,33),(32,34)],accent); poly([(35,22),(60,9),(50,34),(35,34)],accent)
        else:
            ell((13,24,49,45),body); ell((34,12,51,32),body)
            for x in (20,39): line([(x,39),(x-2,52)],outline,5)
            if arch in ("rodent","hare"):
                poly([(38,15),(35,3),(43,13)],accent); poly([(46,15),(51,4),(51,18)],accent)
                if arch=="hare": line([(16,42),(7,48),(4,44)],accent,3)
            elif arch in ("feline","fox","canine","wolf","mustelid"):
                poly([(38,15),(37,4),(45,12)],accent); poly([(47,15),(54,6),(53,18)],accent)
                line([(16,36),(7,31),(4,24)],shadow,4)
                if arch=="fox": line([(7,31),(2,25),(7,27)],accent,3)
            elif arch=="armadillo":
                for x in range(19,43,6): line([(x,27),(x+2,42)],accent,2)
            elif arch=="otter":
                ell((6,22,17,33),accent); line([(48,36),(57,30),(60,36)],accent,3)
            elif arch=="seal":
                ell((8,39,20,49),accent); ell((43,39,56,49),accent)
            elif arch=="plesiosaur":
                line([(15,35),(5,28),(2,20)],body,6); poly([(43,27),(57,19),(53,34)],accent)
    elif arch in ("bird","owl","duck","eagle","moth","beetle","insect","mite","scorpion","crab","starfish"):
        if arch in ("bird","owl","duck","eagle"):
            ell((18,20,46,49),body); ell((25,7,45,29),body)
            poly([(39,15),(45,5),(49,17)],accent); poly([(44,20),(57,23),(45,27)],13)
            poly([(20,27),(3,15),(9,37),(24,39)],secondary if False else 5)
            poly([(43,27),(61,14),(55,39),(43,40)],5)
            line([(28,46),(25,55)],outline,3); line([(39,46),(42,55)],outline,3)
            if arch=="owl": ell((27,13,36,24),8,outline); ell((37,13,46,24),8,outline)
        elif arch in ("moth","beetle","insect","mite"):
            poly([(26,22),(7,8),(3,30),(24,37)],5); poly([(38,22),(57,8),(61,30),(40,37)],5)
            ell((23,18,42,48),body); ell((25,7,40,26),body)
            for x in (25,40): line([(x,39),(x-9,50)],outline,2)
            line([(28,9),(21,2)],accent,2); line([(37,9),(44,2)],accent,2)
            if arch=="moth":
                ell((7,10,20,25),accent); ell((45,10,58,25),accent)
            if arch=="beetle": poly([(24,20),(32,14),(40,20),(36,39),(28,39)],accent)
        elif arch=="scorpion":
            ell((17,26,43,46),body); ell((24,10,39,31),body)
            for x in (19,25,38,44): line([(x,33),(x-7,42)],outline,2)
            line([(39,34),(51,28),(53,14),(48,7)],accent,4); poly([(45,7),(53,1),(55,11)],accent)
            poly([(24,18),(10,12),(12,27)],5)
        elif arch=="crab":
            ell((17,23,47,45),body); poly([(17,29),(5,19),(2,27),(13,34)],accent)
            poly([(47,29),(59,19),(62,27),(51,34)],accent)
            for x in (20,28,38,45): line([(x,40),(x-4,52)],outline,2)
        else:
            ell((20,20,44,44),body)
            for a in range(8):
                import math
                ang=a*math.pi/4
                x1=32+int(7*math.cos(ang)); y1=32+int(7*math.sin(ang))
                x2=32+int(26*math.cos(ang)); y2=32+int(26*math.sin(ang))
                line([(x1,y1),(x2,y2)],body,7)
    elif arch in ("plant","cactus","flower","fern","coraltree","coral"):
        ell((20,26,44,51),body)
        if arch=="cactus":
            poly([(23,45),(21,20),(26,12),(32,8),(38,13),(42,45)],body)
            line([(22,31),(12,27),(10,18)],accent,5); line([(41,31),(51,27),(52,17)],accent,5)
            for x in range(24,41,5): line([(x,18),(x-2,14)],light,1)
        elif arch=="flower":
            ell((19,22,45,49),body)
            for x,y in ((32,8),(19,17),(45,17),(21,33),(43,33)): ell((x-7,y-7,x+7,y+7),accent)
            ell((26,24,38,36),13)
        elif arch in ("coral","coraltree"):
            line([(32,50),(32,26)],body,7)
            for pts in [[(32,38),(20,28),(18,17)],[(32,34),(43,24),(46,12)],[(32,29),(28,17),(29,8)],[(22,30),(12,24),(9,15)]]:
                line(pts,accent,4); ell((pts[-1][0]-3,pts[-1][1]-3,pts[-1][0]+3,pts[-1][1]+3),light)
        else:
            for x in (17,27,37,47): ell((x-7,11+(x%3)*2,x+7,28+(x%3)*2),accent)
            line([(32,32),(32,52)],shadow,3)
            if arch=="fern":
                for y in range(18,43,6):
                    line([(32,y),(20,y-5)],accent,3); line([(32,y),(44,y-5)],accent,3)
    elif arch in ("serpent","dragon","seahorse"):
        line([(10,44),(18,34),(31,38),(43,27),(48,15)],body,12)
        ell((39,7,56,24),body)
        if arch=="dragon":
            poly([(43,10),(42,1),(48,8),(54,2),(53,13)],accent)
            poly([(25,35),(11,22),(28,26)],5)
        elif arch=="seahorse":
            poly([(43,9),(51,2),(52,12)],accent)
            line([(14,42),(7,49),(13,53)],accent,3)
        else:
            line([(47,18),(57,24),(53,31)],accent,3)
    elif arch in ("orb","rockling","slug","turtle","armored","golem","sword","ghost"):
        if arch=="sword":
            poly([(31,3),(39,29),(34,39),(30,31),(25,29)],light)
            line([(32,34),(32,52)],accent,5); line([(20,39),(44,39)],outline,4)
            ell((26,49,38,61),accent)
        elif arch=="ghost":
            poly([(18,47),(18,22),(25,12),(38,12),(47,23),(47,47),(40,42),(33,49),(25,42)],body)
            ell((24,22,29,28),8); ell((37,22,42,28),8)
        else:
            ell((12,15,52,53),body)
            if arch in ("turtle","armored","golem","rockling"):
                poly([(15,26),(22,12),(42,12),(50,28),(45,45),(19,45)],accent)
                for x in (20,43): line([(x,43),(x-3,55)],outline,4)
            if arch=="slug": ell((37,6,51,22),light); line([(42,15),(40,4)],accent,2)
            if arch=="orb":
                ell((7,25,57,39),accent); ell((25,6,39,18),light)
    elif arch in ("larva","sack"):
        if arch=="sack":
            poly([(17,15),(46,15),(52,49),(43,57),(20,54),(12,43)],body)
            line([(19,14),(32,5),(45,14)],accent,4)
            for x,y in ((23,31),(38,38),(29,47)): ell((x-3,y-3,x+3,y+3),accent)
        else:
            for x in (19,29,39,47): ell((x-7,24,x+7,43),body)
            ell((20,10,43,30),accent); line([(25,12),(20,4)],outline,2); line([(38,12),(43,4)],outline,2)
    else:
        ell((16,15,48,50),body); ell((22,5,42,27),body)
        poly([(21,12),(14,3),(27,9)],accent); poly([(42,12),(51,3),(45,16)],accent)
    # Rear-view markers differ from the frontal face and show back anatomy.
    if back:
        ell((27,18,37,31),shadow)
        line([(23,33),(41,33)],accent,3)
        if arch in ("bird","owl","duck","eagle","moth"): line([(20,28),(32,37),(44,28)],accent,2)
    else:
        ell((24,18,29,24),8); ell((37,18,42,24),8)
        line([(29,29),(37,29)],outline,1)
    # Regional motif and Mega additions: unique crest/armor/energy details.
    if region:
        d.rectangle((4,57,59,59),fill=accent)
        if region=="sevii_islands": ell((6,4,12,10),14); ell((51,4,57,10),14)
        elif region=="sinnoh": poly([(6,12),(10,3),(14,12)],15)
        elif region=="alola": line([(5,8),(12,3),(18,8)],13,2)
        elif region=="hoenn": line([(5,10),(10,5),(15,10)],14,2)
        elif region=="johto": ell((5,5,11,11),13)
        elif region=="kalos": ell((52,5,58,11),15)
        elif region=="unova": d.rectangle((5,6,10,12),fill=13)
    if mega:
        # Distinct crest, shoulder/side armor and energy accents.
        poly([(22,17),(27,5),(32,13),(38,4),(43,18)],13)
        poly([(14,30),(7,24),(12,40),(21,42)],accent)
        poly([(50,30),(57,24),(52,40),(43,42)],accent)
        for x in (16,48): ell((x-3,44,x+3,50),13)
    # Stable pixel-art highlights and a clear grounding shadow.
    d.ellipse((17,58,47,61),fill=2)
    return im,colors
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--output",default="build/concept-sprites")
    args=ap.parse_args(); out=Path(args.output); out.mkdir(parents=True,exist_ok=True)
    manifest=json.loads((ROOT/"data/visuals/regional-mega-assets.json").read_text(encoding="utf-8"))
    forms=json.loads((ROOT/"data/forms/forms.json").read_text(encoding="utf-8"))["forms"]
    battle=json.loads((ROOT/"data/systems/battle_mechanics.json").read_text(encoding="utf-8"))["mega_form_registry"]
    species=json.loads((ROOT/"data/pokedex/species.json").read_text(encoding="utf-8"))["species"]
    speciesmap={x["species_key"]:x for x in species}
    formmap={x["form_key"]:x for x in forms}; megamap={x["form_id"]:x for x in battle}
    index=[]
    for a in manifest["assets"]:
        if a["asset_kind"]=="mega":
            item=megamap[a["form_id"]]; species=(item.get("species_id") or item.get("project_species_id") or "mossling").lower()
            species_data=speciesmap.get(species,{})
            types=item.get("types") or species_data.get("types") or ["normal"]; region=None; note=item.get("design_note_es","")
            if species.startswith("ir_convergent_"): species=species.removeprefix("ir_convergent_")
            if species.startswith("ir_legendary_"): species=species.removeprefix("ir_legendary_")
            key=a["form_id"]; name=a["display_name_es"]
        else:
            item=formmap[a["form_key"]]; species=a.get("species_key") or item.get("species_key","unknown")
            types=item.get("types") or speciesmap.get(species,{}).get("types") or ["normal"]; region=item.get("region_key"); note=""
            key=a["form_key"]; name=a["display_name_es"]
        paths=[a["front_sprite"]["path"],a["back_sprite"]["path"],a["palette_path"]]
        palette=None
        for side,path in (("front",paths[0]),("back",paths[1])):
            img,palette=draw(key,species,types,region,a["asset_kind"],side,note)
            target=out/path; target.parent.mkdir(parents=True,exist_ok=True)
            img.save(target,optimize=False,transparency=0)
        palpath=out/paths[2]; palpath.parent.mkdir(parents=True,exist_ok=True)
        palpath.write_bytes(b"".join(rgb555(c) for c in palette))
        index.append({"key":key,"name":name,"kind":a["asset_kind"],"types":types,
          "species_key":species,"region_key":region,"front":paths[0],"back":paths[1],
          "palette":paths[2],"status":"species_family_pixel_art_concept_not_final"})
    (out/"asset-index.json").write_text(json.dumps({
      "format":"64x64 indexed PNG, 16 colors, index 0 transparent; RGB555 palettes",
      "canvas":[64,64],"transparent_index":0,"asset_count":len(index),
      "art_status":"distinct_species_family_concepts_require_artist_review","assets":index
    },ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    pngs=list(out.rglob("*.png")); pals=list(out.rglob("*.pal"))
    if len(index)!=80 or len(pngs)!=160 or len(pals)!=80:
        raise SystemExit(f"Wrong output count: assets={len(index)}, png={len(pngs)}, pal={len(pals)}")
    for path in pngs:
        with Image.open(path) as im:
            if im.size!=(64,64) or im.mode!="P" or im.info.get("transparency")!=0:
                raise SystemExit(f"Invalid indexed sprite: {path}")
    print(f"Generated {len(index)} species-family pixel-art concepts, {len(pngs)} PNGs and {len(pals)} palettes.")
if __name__=="__main__": main()
