#!/usr/bin/env python3
"""Create original trainer/protagonist pixel-art concept sheets from project archetypes."""
from __future__ import annotations
import argparse,json,hashlib
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont

REGION={"kanto":(65,160,190),"johto":(145,115,190),"hoenn":(55,155,115),"sevii_islands":(45,155,175),"sinnoh":(160,205,225),"unova":(170,125,75),"kalos":(210,125,165),"alola":(225,160,55)}
def sprite(seed,region,kind,side="front",size=64):
    d=hashlib.sha256(seed.encode()).digest();c=REGION.get(region,(135,145,165))
    im=Image.new("P",(size,size),0);pal=[(0,0,0),(22,20,30),c,(235,205,160),(55,70,95),(220,220,225),(95,125,145),(175,90,75)]
    flat=[]
    for x in pal:flat.extend(x)
    flat += [0]*(768-len(flat));im.putpalette(flat)
    dr=ImageDraw.Draw(im);cx=size//2
    # Battle portrait-style trainer, deliberately original and simplified.
    if size==64:
        dr.ellipse((cx-12,5,cx+12,29),fill=3,outline=1)
        dr.polygon([(cx-13,13),(cx-15,4),(cx+14,4),(cx+13,14)],fill=2,outline=1)
        dr.rectangle((cx-5,17,cx-2,20),fill=1);dr.rectangle((cx+3,17,cx+6,20),fill=1)
        dr.polygon([(cx-12,29),(cx+12,29),(cx+22,58),(cx-22,58)],fill=4,outline=1)
        dr.polygon([(cx-12,31),(cx,42),(cx+12,31)],fill=2,outline=1)
        dr.rectangle((cx-5,43,cx+5,52),fill=5)
        if kind=="cartographer": dr.rectangle((cx+12,34,cx+23,48),fill=5,outline=1);dr.line((cx+14,38,cx+21,38),fill=2,width=1)
        elif kind=="restorer": dr.ellipse((cx+12,33,cx+23,44),fill=2,outline=1);dr.line((cx+17,42,cx+17,52),fill=3,width=2)
        elif kind=="engineer": dr.line((cx+14,31,cx+22,45),fill=7,width=3);dr.ellipse((cx+16,28,cx+23,35),fill=5,outline=1)
        else: dr.polygon([(cx+12,34),(cx+22,31),(cx+24,50),(cx+13,50)],fill=7,outline=1)
        if side=="back": dr.ellipse((cx-7,9,cx+7,23),fill=2);dr.line((cx-12,32,cx,44,cx+12,32),fill=5,width=2)
    else:
        # 32x32 overworld preview, one-tile-scale silhouette.
        dr.ellipse((11,2,21,12),fill=3,outline=1)
        dr.rectangle((9,7,23,10),fill=2)
        dr.rectangle((8,12,24,25),fill=4,outline=1)
        dr.rectangle((9,25,13,31),fill=1);dr.rectangle((19,25,23,31),fill=1)
        dr.rectangle((5,15,8,23),fill=2);dr.rectangle((24,15,27,23),fill=2)
        if side=="back":dr.rectangle((11,14,21,24),fill=2)
    return im
def main():
    p=argparse.ArgumentParser();p.add_argument("--output",default="build/character-concepts");a=p.parse_args()
    out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
    catalog=json.loads(Path("data/trainers/trainer-archetypes.json").read_text(encoding="utf-8"))
    assets=[]
    for item in catalog["archetypes"]:
        folder=out/item["id"];folder.mkdir(parents=True,exist_ok=True)
        for side in ("front","back"):
            sprite(item["id"],item["region"],item["battle_role"],side,64).save(folder/f"battle-{side}.png",transparency=0)
        sprite(item["id"],item["region"],item["battle_role"],"front",32).save(folder/"overworld.png",transparency=0)
        assets.append({"id":item["id"],"name_es":item["name_es"],"region":item["region"],"battle_front":f"{item['id']}/battle-front.png","battle_back":f"{item['id']}/battle-back.png","overworld":f"{item['id']}/overworld.png","status":"concept_placeholder"})
    for who in ("protagonista_masculino","protagonista_femenino"):
        folder=out/who;folder.mkdir(parents=True,exist_ok=True)
        for side in ("front","back"):
            sprite(who,"kanto","player",side,64).save(folder/f"battle-{side}.png",transparency=0)
        sprite(who,"kanto","player","front",32).save(folder/"overworld.png",transparency=0)
        assets.append({"id":who,"name_es":who.replace("_"," ").title(),"region":"kanto","category":"protagonist","battle_front":f"{who}/battle-front.png","battle_back":f"{who}/battle-back.png","overworld":f"{who}/overworld.png","status":"concept_placeholder"})
    npc_roles=[
      ("profesor_kanto","Profesor de laboratorio","kanto","research"),("guardabosques_kanto","Guardabosques","kanto","ranger"),
      ("archivera_johto","Archivista de leyendas","johto","scholar"),("artesano_johto","Artesano de objetos","johto","artisan"),
      ("meteorologa_hoenn","Meteoróloga","hoenn","research"),("buzo_hoenn","Buzo explorador","hoenn","diver"),
      ("capitana_sete","Capitana de ferry","sevii_islands","sailor"),("conservador_sete","Conservador de arrecifes","sevii_islands","ranger"),
      ("arqueologo_sinnoh","Arqueólogo","sinnoh","scholar"),("guia_sinnoh","Guía de montaña","sinnoh","ranger"),
      ("periodista_unova","Periodista","unova","reporter"),("tecnico_unova","Técnico ferroviario","unova","engineer"),
      ("investigadora_kalos","Investigadora","kalos","research"),("florista_kalos","Florista","kalos","artisan"),
      ("capitana_alola","Capitana insular","alola","sailor"),("sanadora_alola","Sanadora de arrecife","alola","healer")]
    for who,name,region,role in npc_roles:
        folder=out/who;folder.mkdir(parents=True,exist_ok=True)
        for side in ("front","back"):
            sprite(who,region,role,side,64).save(folder/f"battle-{side}.png",transparency=0)
        sprite(who,region,role,"front",32).save(folder/"overworld.png",transparency=0)
        assets.append({"id":who,"name_es":name,"region":region,"category":"npc","battle_front":f"{who}/battle-front.png","battle_back":f"{who}/battle-back.png","overworld":f"{who}/overworld.png","status":"concept_placeholder"})
    (out/"character-index.json").write_text(json.dumps({"status":"original_character_concepts_not_final_or_engine_integrated","trainer_class_count":len(catalog["archetypes"]),"player_concept_count":2,"npc_concept_count":16,"assets":assets},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Created {len(catalog['archetypes'])} trainer class and 2 protagonist concept sets.")
if __name__=="__main__":main()
