#!/usr/bin/env python3
"""Generate original indexed icon/effect concept assets for the battle UI."""
from __future__ import annotations
import argparse,json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont

COLORS={"normal":(190,180,150),"fire":(235,92,42),"water":(55,145,220),"electric":(238,196,45),"grass":(85,170,75),"ice":(130,205,225),"fighting":(190,75,65),"poison":(160,90,180),"ground":(190,145,80),"flying":(145,170,220),"psychic":(225,105,155),"bug":(155,175,55),"rock":(165,145,105),"ghost":(115,95,155),"dragon":(105,100,205),"dark":(90,80,85),"steel":(155,170,180),"fairy":(225,155,205)}
STATUSES={"burn":(235,92,42),"poison":(160,90,180),"paralysis":(238,196,45),"sleep":(105,100,155),"freeze":(130,205,225),"confusion":(225,105,155),"infatuation":(225,155,205),"badly_poisoned":(115,65,145)}
MECHANICS={"mega":(235,190,70),"z_move":(225,105,155),"dynamax":(220,85,95),"gigantamax":(175,70,95),"terastal":(100,190,220)}
EFFECTS={"impact":(240,220,175),"flame_burst":(235,92,42),"water_splash":(55,145,220),"leaf_swirl":(85,170,75),"electric_arc":(238,196,45),"shadow_pulse":(115,95,155)}
def icon(name,color,kind):
    im=Image.new("P",(32,32),0);p=[(0,0,0),(24,20,32),color,tuple(min(255,x+65) for x in color),(245,230,190),(75,65,85)]
    flat=[]
    for x in p:flat.extend(x)
    flat += [0]*(768-len(flat));im.putpalette(flat)
    d=ImageDraw.Draw(im)
    if kind=="type":
        d.ellipse((4,4,27,27),fill=2,outline=1,width=2);d.polygon([(8,19),(16,6),(24,19),(16,26)],fill=3,outline=1);d.point((16,15),fill=4)
    elif kind=="status":
        d.rounded_rectangle((5,5,26,26),radius=5,fill=2,outline=1,width=2)
        if name in ("burn","freeze"):d.polygon([(16,6),(10,17),(16,24),(22,16)],fill=3,outline=1)
        elif name=="paralysis":d.line([(18,5),(11,17),(17,17),(13,27)],fill=4,width=3)
        elif name=="sleep":d.ellipse((9,8,23,22),fill=3,outline=1);d.ellipse((14,5,26,18),fill=2)
        else:d.ellipse((11,11,20,20),fill=4,outline=1)
    elif kind=="mechanic":
        d.ellipse((3,3,28,28),fill=2,outline=1,width=2)
        for a in range(4):d.line((16,4,16,28),fill=3,width=2) if a%2==0 else d.line((4,16,28,16),fill=3,width=2)
        d.polygon([(16,7),(23,16),(16,25),(9,16)],outline=4)
    else:
        d.ellipse((5,5,26,26),fill=2,outline=1,width=2)
        d.line((16,2,16,30),fill=3,width=2);d.line((2,16,30,16),fill=3,width=2)
        d.line((6,6,26,26),fill=4,width=1);d.line((26,6,6,26),fill=4,width=1)
    return im
def main():
    p=argparse.ArgumentParser();p.add_argument("--output",default="build/battle-ui-concepts");a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
    entries=[]
    groups=[("types",COLORS,"type"),("statuses",STATUSES,"status"),("phenomena",MECHANICS,"mechanic"),("move_effects",EFFECTS,"effect")]
    for group,items,kind in groups:
        for name,color in items.items():
            path=f"{group}/{name}.png";target=out/path;target.parent.mkdir(parents=True,exist_ok=True)
            icon(name,color,kind).save(target,transparency=0)
            entries.append({"id":name,"group":group,"path":path,"size_px":[32,32],"status":"concept_placeholder"})
    cols=8;cw=64;ch=52;rows=(len(entries)+cols-1)//cols
    sheet=Image.new("RGB",(cols*cw,rows*ch),(28,30,38));d=ImageDraw.Draw(sheet);font=ImageFont.load_default()
    for n,item in enumerate(entries):
        x=(n%cols)*cw;y=(n//cols)*ch
        im=Image.open(out/item["path"]).convert("RGBA").resize((32,32),Image.Resampling.NEAREST)
        sheet.paste(im,(x+16,y+1),im);d.text((x+2,y+35),item["id"][:10],font=font,fill=(235,235,240))
    sheet.save(out/"battle-ui-contact-sheet.png",optimize=True)
    (out/"battle-ui-index.json").write_text(json.dumps({"status":"ui_effect_concepts_not_final_or_engine_integrated","icon_count":len(entries),"groups":{g:len(items) for g,items,_ in groups},"assets":entries},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Created {len(entries)} battle UI icon/effect concepts.")
if __name__=="__main__":main()
