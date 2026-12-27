#!/usr/bin/env python3
"""Build contact sheets for generated trainer and animation concepts."""
import json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont

def main():
    root=Path("build/character-concepts")
    idx=json.loads((root/"character-index.json").read_text(encoding="utf-8"))
    cols=4;cw=180;ch=104;rows=(len(idx["assets"])+cols-1)//cols
    sheet=Image.new("RGB",(cols*cw,rows*ch),(28,30,38));d=ImageDraw.Draw(sheet);font=ImageFont.load_default()
    for n,item in enumerate(idx["assets"]):
        x=(n%cols)*cw;y=(n//cols)*ch
        d.rounded_rectangle((x+3,y+3,x+cw-3,y+ch-3),radius=6,fill=(45,48,59),outline=(90,96,110))
        for dx,key in ((10,"battle_front"),(52,"battle_back")):
            im=Image.open(root/item[key]).convert("RGBA").resize((38,38),Image.Resampling.NEAREST)
            sheet.paste(im,(x+dx,y+8),im)
        name=item["name_es"][:22]
        d.text((x+98,y+12),name,font=font,fill=(255,255,255))
        d.text((x+98,y+31),item["region"],font=font,fill=(190,205,220))
        d.text((x+98,y+52),"BORRADOR",font=font,fill=(255,145,125))
    sheet.save(root/"character-contact-sheet.png",optimize=True)
    anim=Path("build/animation-concepts");ai=json.loads((anim/"animation-index.json").read_text(encoding="utf-8"))
    cols=5;cw=140;ch=104;rows=(len(ai["assets"])+cols-1)//cols
    board=Image.new("RGB",(cols*cw,rows*ch),(28,30,38));dd=ImageDraw.Draw(board)
    for n,item in enumerate(ai["assets"]):
        x=(n%cols)*cw;y=(n//cols)*ch
        im=Image.open(anim/item["front_sheet"]).convert("RGBA")
        thumb=im.crop((0,0,256,320)).resize((64,80),Image.Resampling.NEAREST)
        board.paste(thumb,(x+4,y+4),thumb)
        dd.text((x+72,y+14),item["name"][:13],font=font,fill=(255,255,255))
        dd.text((x+72,y+34),"18 fotogramas",font=font,fill=(190,205,220))
        dd.text((x+72,y+54),"ESTUDIO",font=font,fill=(255,170,110))
    board.save(anim/"motion-study-contact-sheet.png",optimize=True)
    print("Created character and motion-study contact sheets.")
if __name__=="__main__":main()
