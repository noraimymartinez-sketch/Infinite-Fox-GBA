#!/usr/bin/env python3
"""Build non-final motion-study sheets for the 80 creature concept sprites."""
from __future__ import annotations
import argparse,json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont

STATES=[("entrada",4),("reposo",2),("ataque",4),("daño",2),("debilitamiento",4),("retorno",2)]
def frame(src,state,i,count):
    base=src.convert("RGBA")
    canvas=Image.new("RGBA",(64,64),(0,0,0,0))
    if state=="entrada":
        scale=(34,42,54,64)[i]
        sprite=base.resize((scale,scale),Image.Resampling.NEAREST)
        canvas.alpha_composite(sprite,((64-scale)//2,58-scale))
    elif state=="reposo":
        sprite=base.copy()
        sprite=Image.new("RGBA",(64,64),(0,0,0,0))
        crop=base.crop((0,0,64,64))
        canvas.alpha_composite(crop,(0,0 if i==0 else -1))
    elif state=="ataque":
        dx=(-3,0,5,1)[i]
        sprite=base.resize((64+(4 if i==2 else 0),64-(4 if i==2 else 0)),Image.Resampling.NEAREST)
        canvas.alpha_composite(sprite,((64-sprite.width)//2+dx,64-sprite.height))
    elif state=="daño":
        dx=(-3,3)[i]
        canvas.alpha_composite(base,(dx,0))
    elif state=="debilitamiento":
        h=(64,54,42,28)[i]
        sprite=base.resize((64,h),Image.Resampling.NEAREST)
        canvas.alpha_composite(sprite,(0,64-h))
    else:
        scale=(58,42)[i]
        sprite=base.resize((scale,scale),Image.Resampling.NEAREST)
        canvas.alpha_composite(sprite,((64-scale)//2,64-scale))
    return canvas
def main():
    p=argparse.ArgumentParser();p.add_argument("--source",default="build/concept-sprites");p.add_argument("--output",default="build/animation-concepts")
    a=p.parse_args();src=Path(a.source);out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
    idx=json.loads((src/"asset-index.json").read_text(encoding="utf-8"));records=[]
    for asset in idx["assets"]:
        front=Image.open(src/asset["front"]).convert("RGBA")
        back=Image.open(src/asset["back"]).convert("RGBA")
        views={}
        for view,base in (("front",front),("back",back)):
            cells=[]
            for state,count in STATES:
                for n in range(count): cells.append((state,n,frame(base,state,n,count)))
            sheet=Image.new("RGBA",(4*64,5*64),(28,30,38,255))
            draw=ImageDraw.Draw(sheet);font=ImageFont.load_default()
            for n,(state,frame_no,img) in enumerate(cells):
                x=(n%4)*64;y=(n//4)*64
                sheet.alpha_composite(img,(x,y))
                if frame_no==0: draw.text((x+2,y+2),state[:8],font=font,fill=(255,255,255,255),stroke_width=1,stroke_fill=(0,0,0,255))
            path=f"{asset['key']}/{view}-motion-study.png";target=out/path;target.parent.mkdir(parents=True,exist_ok=True);sheet.save(target)
            views[view]=path
        records.append({"key":asset["key"],"name":asset["name"],"front_sheet":views["front"],"back_sheet":views["back"],"states":[{"state":s,"frames":n,"status":"procedural_motion_study_not_final_animation"} for s,n in STATES]})
    (out/"animation-index.json").write_text(json.dumps({"status":"motion_studies_only_not_engine_ready","asset_count":len(records),"frame_count_per_view":18,"canvas_per_frame":[64,64],"assets":records},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Created {len(records)*2} motion-study sheets with 18 frames each.")
if __name__=="__main__":main()
