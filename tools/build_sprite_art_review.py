#!/usr/bin/env python3
"""Build an art-direction and technical review report for the concept sprite pack."""
from __future__ import annotations
import argparse, hashlib, json
from collections import Counter
from pathlib import Path
from PIL import Image

SILHOUETTES = {
 "rattata":"roedor cuadrúpedo pequeño, incisivos, orejas grandes y cola larga",
 "paras":"insecto bajo con dos hongos separados sobre el caparazón",
 "ponyta":"cuadrúpedo equino con crin y cola de fuego en mechones",
 "ledyba":"insecto redondeado de seis patas, caparazón segmentado y antenas",
 "mareep":"oveja pequeña con lana en masas redondas y esfera en la cola",
 "sneasel":"bípedo felino esbelto con orejas puntiagudas y garras",
 "cacnea":"cactus bípedo con brazos espinosos",
 "numel":"camélido compacto con joroba reconocible",
 "spheal":"foca esférica con aletas pequeñas y hocico ancho",
 "dunsparce":"serpiente baja, alas pequeñas y cola perforadora",
 "wingull":"ave marina con alas extendidas y pico largo",
 "stantler":"ciervo cuadrúpedo con astas ramificadas",
 "burmy":"larva pequeña con capullo exterior dominante",
 "buizel":"mustélido bípedo con flotador de cuello y dos colas",
 "trubbish":"bolsa viviente con nudo superior y residuos",
 "yamask":"fantasma flotante con máscara separada del cuerpo",
 "flabebe":"hada diminuta junto a una flor grande",
 "skiddo":"cabra cuadrúpeda con cuernos y follaje en el lomo",
 "yungoos":"mangosta alargada con hocico prominente",
 "mareanie":"estrella de mar con brazos radiales",
 "pokemon_terrashrew":"excavador con garras anchas y placas minerales; diseño independiente",
 "pokemon_luminish":"planta luminosa con hojas redondeadas y órganos eléctricos",
 "pokemon_pyrodude":"criatura rocosa con grietas cálidas y extremidades cortas",
 "pokemon_chronhoot":"búho con disco facial circular y plumaje por capas",
 "pokemon_cryslug":"babosa cristalina de cuerpo bajo",
 "pokemon_coralwood":"árbol coralino con tronco compacto y ramas diferenciadas",
 "pokemon_mosslot":"anfibio acuático con hoja flotante",
 "pokemon_ferron":"criatura blindada con placas metálicas",
 "pokemon_canopius":"saurio vegetal con cuello largo y canopia de hojas",
 "pokemon_reefola":"criatura coralina con ramas marinas",
 "pokemon_shellbyte":"crustáceo con pinzas y caparazón tecnológico",
 "pokemon_frostfern":"planta de nieve con hojas de helecho y cristales",
 "pokemon_thumpup":"mamífero saltador con orejas largas y patas traseras potentes",
 "pokemon_glasscorp":"escorpión con pinzas y cola arqueada de cristal",
 "pokemon_mossbuck":"cérvido con astas vegetales y musgo",
 "pokemon_voltick":"insecto diminuto de seis patas y marcas eléctricas",
 "pokemon_psylynx":"felino con orejas altas y cola psíquica",
 "pokemon_relicedge":"espada espectral con hoja legible y ornamento flotante",
 "pokemon_bloomidge":"hada-insecto con alas pequeñas y pétalos",
 "pokemon_basalup":"cánido rocoso con patas fuertes y placas basálticas",
}
REGIONS = {
 "kanto":"acentos urbanos, volcánicos o minerales según la ficha",
 "johto":"motivos de bosque antiguo, santuario o crepúsculo",
 "hoenn":"motivos tropicales, lluviosos, volcánicos o vegetales",
 "sevii_islands":"motivos costeros, coralinos, tropicales o glaciares",
 "sinnoh":"motivos alpinos, nevados, de ruinas o minerales",
 "unova":"motivos urbanos, industriales o templados",
 "kalos":"motivos florales, elegantes o de reliquias",
 "alola":"motivos insulares, marinos y volcánicos",
}

def read(path):
 return json.loads(path.read_text(encoding="utf-8"))

def inspect(path):
 with Image.open(path) as im:
  im.load()
  values=list(im.getdata())
  pts=[(i%im.width,i//im.width) for i,v in enumerate(values) if v != 0]
  bounds=[min(x for x,y in pts),min(y for x,y in pts),max(x for x,y in pts)+1,max(y for x,y in pts)+1] if pts else None
  return {"width":im.width,"height":im.height,"mode":im.mode,
   "used_palette_indices":sorted(set(values)),"opaque_pixels":len(pts),
   "opaque_bounds_xyxy":bounds,"transparent_index":im.info.get("transparency"),
   "sha256":hashlib.sha256(path.read_bytes()).hexdigest()}

def main():
 p=argparse.ArgumentParser()
 p.add_argument("--root",default="build/concept-sprites")
 p.add_argument("--project-root",default=".")
 a=p.parse_args(); root=Path(a.root); project=Path(a.project_root)
 index=read(root/"asset-index.json")
 manifest=read(project/"data/visuals/regional-mega-assets.json")["assets"]
 forms=read(project/"data/forms/forms.json")["forms"]
 megas=read(project/"data/systems/battle_mechanics.json")["mega_form_registry"]
 by_form={x["form_key"]:x for x in forms}
 by_mega={x["form_id"]:x for x in megas}
 by_key={x.get("form_id") or x.get("form_key"):x for x in manifest}
 records=[]; hashes=Counter()
 for asset in index["assets"]:
  source=by_key.get(asset["key"],{})
  form=by_form.get(source.get("form_key"),{})
  mega=by_mega.get(source.get("form_id"),{})
  species=(source.get("species_key") or mega.get("species_id") or "unknown").lower()
  region=form.get("region_key","megaevolucion" if asset["kind"]=="mega" else "sin_region")
  front=inspect(root/asset["front"]); back=inspect(root/asset["back"])
  hashes[front["sha256"]]+=1; hashes[back["sha256"]]+=1
  anatomy=SILHOUETTES.get(species,"conservar los rasgos anatómicos reconocibles de la especie base")
  setting=REGIONS.get(region,"mantener identidad de especie y añadir una silueta transformada propia")
  brief=(f"{asset['name']}: {anatomy}. Tipos: {'/'.join(asset.get('types',[])) or 'por confirmar'}. "
   f"Dirección de entorno: {setting}. Dibujar frontal y trasero coherentes, contorno limpio, "
   "lectura clara a 64x64 y máximo 15 colores opacos.")
  flags=[]
  for side,info in (("front",front),("back",back)):
   if (info["width"],info["height"])!=(64,64): flags.append(side+"_canvas_not_64x64")
   if info["mode"]!="P": flags.append(side+"_not_indexed")
   if info["transparent_index"]!=0: flags.append(side+"_transparency_not_index_0")
  records.append({"key":asset["key"],"name":asset["name"],"kind":asset["kind"],
   "species_key":species,"form_key":source.get("form_key"),"region_key":region,
   "types":asset.get("types",[]),"front":{"path":asset["front"],**front},
   "back":{"path":asset["back"],**back},"palette":asset["palette"],
   "animation_set_key":source.get("animation_set_key"),"art_brief_es":brief,
   "review_gates":{"species_faithful_redraw":"pending","front_back_consistency":"pending",
    "palette_artist_review":"pending","battle_animation":"not_created","engine_import":"not_integrated"},
   "technical_flags":flags})
 duplicate_count=sum(1 for n in hashes.values() if n>1)
 report={"schema_version":1,"title_es":"Revisión artística y técnica del paquete de sprites",
  "status":"concept_placeholders_require_artist_review","asset_count":len(records),
  "front_back_png_count":len(records)*2,"duplicate_image_hash_count":duplicate_count,
  "note_es":"Las métricas verifican archivos; no certifican fidelidad artística, animación ni integración.",
  "assets":records}
 (root/"sprite-art-review.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 lines=["# Revisión de arte de sprites","",f"- Conjuntos: **{len(records)}**",
  f"- PNG frontales/traseros: **{len(records)*2}**",f"- Hashes repetidos: **{duplicate_count}**",
  "- Estado: **bocetos conceptuales; requieren redibujo y aprobación artística**","",
  "La revisión técnica no equivale a aprobación artística ni integración en el motor.",""]
 for item in records:
  lines += [f"## {item['name']} — {item['key']}","",item["art_brief_es"],"",
   f"- Frontal: {item['front']['path']} — {item['front']['opaque_pixels']} píxeles opacos.",
   f"- Trasero: {item['back']['path']} — {item['back']['opaque_pixels']} píxeles opacos.",
   "- Pendiente: redibujo fiel, coherencia de vistas, paleta aprobada, animación e importación.",""]
 (root/"SPRITE-ART-REVIEW.md").write_text("\n".join(lines),encoding="utf-8")
 print(f"Created art review for {len(records)} assets ({len(records)*2} PNGs); repeated hashes: {duplicate_count}.")

if __name__=="__main__":
 main()
