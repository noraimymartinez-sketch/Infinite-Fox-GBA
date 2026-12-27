#!/usr/bin/env python3
"""Check that all planned forms are tracked without falsely claiming engine integration."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def validate(plan, battle, forms):
    errors = []
    megas = [x for x in battle["mega_form_registry"] if x.get("content_pack") == "original_mega_wave_3"]
    alternates = [x for x in forms["forms"] if x.get("form_kind") in {"regional", "convergent"} and x.get("implementation_status") == "design_only"]
    if len(plan["mega_forms"]) != len(megas):
        errors.append("integration map does not track every wave-3 Mega form")
    if len(plan["alternate_forms"]) != len(alternates):
        errors.append("integration map does not track every regional/convergent form")
    if {x["form_id"] for x in plan["mega_forms"]} != {x["form_id"] for x in megas}:
        errors.append("Mega form IDs differ from battle registry")
    if {x["form_key"] for x in plan["alternate_forms"]} != {x["form_key"] for x in alternates}:
        errors.append("alternate form keys differ from form registry")
    if plan["global_status"] != "planning_only_no_engine_source_in_project":
        errors.append("global status must not claim engine integration")
    if any(x["engine_status"] != "not_integrated" for x in plan["mega_forms"] + plan["alternate_forms"]):
        errors.append("design-only content must remain marked not integrated")
    required = {"mega_action", "mega_eligibility", "items_constants", "items_data", "species_constants", "species_data", "form_tables", "graphics", "battle_tests", "save_data"}
    if {x["id"] for x in plan["integration_points"]} != required:
        errors.append("integration-point inventory is incomplete or has unexpected entries")
    if len(plan["required_gates"]) < 7:
        errors.append("required integration gates are incomplete")
    return errors

def main():
    plan = load("data/project/engine-integration-map.json")
    battle = load("data/systems/battle_mechanics.json")
    forms = load("data/forms/forms.json")
    errors = validate(plan, battle, forms)
    if errors:
        raise SystemExit("\n".join("ERROR: " + x for x in errors))
    print(f"Engine integration map: OK ({len(plan['mega_forms'])} Mega forms, {len(plan['alternate_forms'])} alternate forms; all honestly marked not integrated)")

if __name__ == "__main__":
    main()
