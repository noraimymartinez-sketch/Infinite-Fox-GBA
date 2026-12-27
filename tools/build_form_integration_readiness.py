#!/usr/bin/env python3
"""Build a readiness audit across the project's form registries."""
from __future__ import annotations
import argparse, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def load(root, rel):
    return json.loads((root / rel).read_text(encoding="utf-8"))

def build_report(root=ROOT):
    forms=load(root,"data/forms/forms.json")["forms"]
    species=load(root,"data/pokedex/species.json")["species"]
    megas=load(root,"data/systems/battle_mechanics.json")["mega_form_registry"]
    bindings=load(root,"data/project/form-engine-bindings.json")["forms"]
    visuals=load(root,"data/visuals/regional-mega-assets.json")["assets"]
    dex={x["species_key"] for x in species}
    regional=[x for x in forms if x.get("form_kind")=="regional"]
    convergent=[x for x in forms if x.get("form_kind")=="convergent"]
    special=[x for x in forms if x.get("form_kind")=="special"]
    bindkeys={x["form_key"] for x in bindings}
    visual_formkeys={x.get("form_key") for x in visuals if x.get("asset_kind") in ("regional","convergent")}
    visual_megakeys={x.get("form_id") for x in visuals if x.get("asset_kind")=="mega"}
    convergent_checks=[]
    for x in convergent:
        key=x.get("convergent_species_key") or x.get("species_key")
        convergent_checks.append({"form_key":x["form_key"],"species_key":key,"custom_species_record_found":key in dex})
    special_checks=[{"form_key":x["form_key"],"species_key":x.get("species_key"),"custom_species_record_found":x.get("species_key") in dex} for x in special]
    regional_checks=[{"form_key":x["form_key"],"base_species_key":x.get("species_key"),"project_dex_record_found":x.get("species_key") in dex,"upstream_base_species_lookup_required":x.get("species_key") not in dex} for x in regional]
    mega_checks=[{"form_id":x["form_id"],"base_species_constant":x.get("species_id"),"project_species_key":x.get("project_species_id"),"visual_concept_present":x["form_id"] in visual_megakeys,"engine_status":x.get("engine_status","not_declared")} for x in megas]
    formkeys={x["form_key"] for x in regional+convergent}
    return {
      "schema_version":1,
      "upstream":{"repository":"rh-hideout/pokeemerald-expansion","pinned_commit":"2821e2c716f1052d1b58e3e8180cd43a30b8b103","checkout_verified":False},
      "counts":{"forms":len(forms),"regional":len(regional),"convergent":len(convergent),"special":len(special),"custom_species":len(species),"mega_registry":len(megas),"form_bindings":len(bindings),"visual_assets":len(visuals),"regional_convergent_visuals":sum(x.get("asset_kind") in ("regional","convergent") for x in visuals),"mega_visuals":sum(x.get("asset_kind")=="mega" for x in visuals)},
      "regional_base_species_resolution":regional_checks,
      "convergent_species_resolution":convergent_checks,
      "special_species_resolution":special_checks,
      "mega_base_species_resolution":mega_checks,
      "consistency":{"missing_form_bindings":sorted(formkeys-bindkeys),"extra_form_bindings":sorted(bindkeys-formkeys),"missing_form_visuals":sorted(formkeys-visual_formkeys),"missing_mega_visuals":sorted(x["form_id"] for x in megas if x["form_id"] not in visual_megakeys),"unresolved_convergent_species":[x["form_key"] for x in convergent_checks if not x["custom_species_record_found"]],"unresolved_special_species":[x["form_key"] for x in special_checks if not x["custom_species_record_found"]]},
      "status":"design_and_asset_audit_only_no_engine_ids_or_c_registration",
      "next_steps_es":["Resolver especies base regionales y Mega contra el checkout upstream fijado.","Completar y validar registros de especies convergentes.","Definir las 17 formas especiales y sus reglas de cambio.","Generar registros C solo tras comprobar el esquema exacto del motor.","Añadir gráficos completos y pruebas de compilación por grupo."]
    }

def write_report(report,out):
    out.mkdir(parents=True,exist_ok=True)
    (out/"form-integration-readiness.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    c=report["counts"]; q=report["consistency"]
    lines=["# Auditoría de preparación de formas","","Este informe compara registros del proyecto. No demuestra integración en el motor ni confirma que el checkout upstream esté disponible.","","## Inventario",f"- Formas: {c['forms']} ({c['regional']} regionales, {c['convergent']} convergentes y {c['special']} especiales).",f"- Especies propias: {c['custom_species']}.",f"- Registros Mega: {c['mega_registry']}.",f"- Enlaces de formas: {c['form_bindings']}.",f"- Conceptos gráficos: {c['visual_assets']} ({c['regional_convergent_visuals']} regionales/convergentes y {c['mega_visuals']} Mega).","","## Consistencia",f"- Enlaces ausentes: {len(q['missing_form_bindings'])}.",f"- Enlaces sobrantes: {len(q['extra_form_bindings'])}.",f"- Formas sin concepto gráfico: {len(q['missing_form_visuals'])}.",f"- Mega sin concepto gráfico: {len(q['missing_mega_visuals'])}.",f"- Convergentes sin registro propio: {len(q['unresolved_convergent_species'])}.",f"- Especiales sin registro propio: {len(q['unresolved_special_species'])}.","","## Interpretación","Las especies base regionales y Mega deben resolverse contra el código upstream. Que no estén duplicadas en el Pokédex personalizado no es automáticamente un error. Los conceptos gráficos cubren solo una parte del catálogo Mega y no son arte final.","","## Próximos bloqueos"]
    lines.extend("- "+x for x in report["next_steps_es"])
    (out/"FORM-INTEGRATION-READINESS.md").write_text("\n".join(lines)+"\n",encoding="utf-8")

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--output",type=Path,default=ROOT/"build/form-integration-readiness"); a=p.parse_args()
    r=build_report(); write_report(r,a.output); print(json.dumps(r["counts"],sort_keys=True)); print("Audit generated; engine integration is not claimed.")
if __name__=="__main__": main()
