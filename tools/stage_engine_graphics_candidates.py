#!/usr/bin/env python3
"""Stage concept sprites as pokeemerald-expansion-style import candidates.

This does NOT register species or write into a checked-out engine tree. It creates
reviewable PNG/JASC-PAL files plus a manifest for a later, version-pinned integration.
"""
from __future__ import annotations
import argparse, colorsys, json, re
from pathlib import Path
from PIL import Image

def safe_key(value: str) -> str:
    key=re.sub(r"[^a-z0-9_]+","_",value.lower()).strip("_")
    if not key: raise ValueError(f"Unsafe empty asset key: {value!r}")
    return key

def palette_lines(image: Image.Image, shiny: bool=False) -> str:
    raw=image.getpalette()
    if raw is None: raise ValueError("Expected indexed PNG palette")
    lines=["JASC-PAL","0100","16"]
    for i in range(16):
        rgb=tuple(raw[i*3:i*3+3])
        if i==0: rgb=(0,0,0)
        elif shiny:
            h,s,v=colorsys.rgb_to_hsv(*(x/255 for x in rgb))
            rgb=tuple(round(x*255) for x in colorsys.hsv_to_rgb((h+0.12)%1,min(1,s*0.92),min(1,v*1.05)))
        lines.append(f"{rgb[0]} {rgb[1]} {rgb[2]}")
    return "\n".join(lines)+"\n"

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--source",default="build/concept-sprites")
    p.add_argument("--output",default="build/engine-import-candidates")
    args=p.parse_args()
    src=Path(args.source);out=Path(args.output);out.mkdir(parents=True,exist_ok=True)
    index=json.loads((src/"asset-index.json").read_text(encoding="utf-8"))
    candidates=[]
    for item in index["assets"]:
        key=safe_key(item["key"]);folder=out/key;folder.mkdir(parents=True,exist_ok=True)
        front=Image.open(src/item["front"]).convert("P")
        back=Image.open(src/item["back"]).convert("P")
        for side,img in (("front",front),("back",back)):
            if img.size!=(64,64) or img.info.get("transparency")!=0:
                raise SystemExit(f"Invalid source sprite for {key}/{side}")
            img.save(folder/f"{side}.png",optimize=False,transparency=0)
        (folder/"normal.pal").write_text(palette_lines(front),encoding="ascii")
        (folder/"shiny.pal").write_text(palette_lines(front,shiny=True),encoding="ascii")
        icon=front.convert("RGBA").resize((32,32),Image.Resampling.NEAREST)
        icon.save(folder/"icon.png",optimize=False)
        alpha=front.convert("RGBA").getchannel("A").resize((16,16),Image.Resampling.NEAREST)
        footprint=alpha.point(lambda px:255 if px>0 else 0).convert("1")
        footprint.save(folder/"footprint.png")
        candidates.append({
          "key":key,"display_name_es":item["name"],"kind":item["kind"],
          "species_key":item.get("species_key"),"types":item.get("types",[]),
          "candidate_directory":key,
          "files":["front.png","back.png","normal.pal","shiny.pal","icon.png","footprint.png"],
          "suggested_engine_fields":{
            "frontPic":f"gMonFrontPic_{key}","backPic":f"gMonBackPic_{key}",
            "palette":f"gMonPalette_{key}","shinyPalette":f"gMonShinyPalette_{key}",
            "iconSprite":f"gMonIcon_{key}","footprint":f"gMonFootprint_{key}"
          },
          "registration_status":"NOT_REGISTERED",
          "art_status":"PROCEDURAL_CONCEPT_REQUIRES_HUMAN_REDRAW_AND_APPROVAL"
        })
    manifest={
      "title":"Pokémon Infinite Regions — engine import candidate pack",
      "status":"STAGING_ONLY_NOT_ENGINE_INTEGRATED",
      "format_notes":{
        "sprite_png":"64x64 indexed PNG, 16 palette entries total including transparent index 0",
        "palette":"JASC-PAL text; shiny palette is a generated placeholder recolor",
        "icon":"32x32 derived preview placeholder; verify against selected engine icon layout",
        "footprint":"16x16 binary silhouette placeholder; verify against engine footprint convention",
        "engine_compile":"The engine build must convert source PNG/PAL assets into its compressed graphics formats."
      },
      "asset_count":len(candidates),"assets":candidates
    }
    (out/"ENGINE-IMPORT-MANIFEST.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    readme="""# Paquete candidato de gráficos para pokeemerald-expansion

Este directorio es una zona de preparación. No se debe copiar íntegramente al motor ni asumir que los recursos ya están registrados.

Cada subcarpeta contiene front.png, back.png, normal.pal y shiny.pal, más icon.png y footprint.png derivados automáticamente. El archivo ENGINE-IMPORT-MANIFEST.json enumera las referencias sugeridas para revisar.

Los sprites son bocetos procedurales, no arte final. La paleta shiny, el icono y la huella son derivaciones provisionales. La guía pública de pokeemerald-expansion exige sprites indexados con un máximo de 15 colores visibles más transparencia, archivos de paleta normal/shiny y registro explícito en las tablas gráficas y gSpeciesInfo.

Antes de integrar: confirmar la versión exacta del motor, revisar cada recurso con el visualizador de sprites, asignar IDs reales, resolver las formas con las tablas de forma/Mega y compilar. Este paquete no contiene modificaciones C ni garantiza que las formas estén disponibles dentro del juego.
"""
    (out/"README.md").write_text(readme,encoding="utf-8")
    print(f"Staged {len(candidates)} import candidates with PNG, JASC palettes, icons, and footprints.")
if __name__=="__main__":main()
