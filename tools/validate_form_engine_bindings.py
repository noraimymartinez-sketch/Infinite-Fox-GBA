#!/usr/bin/env python3
"""Validate the form-to-engine binding manifest without inventing engine IDs."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def validate(forms_doc, bindings_doc):
    errors = []
    forms = [x for x in forms_doc["forms"] if x.get("form_kind") in {"regional", "convergent"}]
    bindings = bindings_doc.get("forms", [])
    form_keys = [x["form_key"] for x in forms]
    binding_keys = [x["form_key"] for x in bindings]
    if len(form_keys) != len(set(form_keys)):
        errors.append("duplicate form_key in forms registry")
    if len(binding_keys) != len(set(binding_keys)):
        errors.append("duplicate form_key in engine binding manifest")
    if set(form_keys) != set(binding_keys):
        errors.append("engine binding manifest must cover every regional/convergent form exactly once")
    by_key = {x["form_key"]: x for x in forms}
    for entry in forms:
        if entry["form_kind"] == "regional":
            if entry.get("implementation_status") != "design_only":
                errors.append(f"{entry['form_key']}: regional form must remain design_only")
            policy = entry.get("engine_data_policy", {})
            for field in ("base_stats", "abilities", "types"):
                if policy.get(field) not in {"copy_from_base_species", "use_form_types"}:
                    errors.append(f"{entry['form_key']}: missing valid {field} policy")
            if entry.get("types") and policy.get("types") != "use_form_types":
                errors.append(f"{entry['form_key']}: explicit types must use use_form_types policy")
        if entry["form_kind"] == "convergent" and entry.get("implementation_status") != "design_only":
            errors.append(f"{entry['form_key']}: convergent form must remain design_only")
    for binding in bindings:
        source = by_key.get(binding["form_key"])
        if source is None or binding.get("base_species_key") != source.get("species_key"):
            errors.append(f"{binding['form_key']}: binding source species does not match form registry")
        for field in ("species_constant_status", "species_info_status", "graphics_status", "tests_status"):
            if binding.get(field) not in {"not_assigned", "not_generated", "not_created"}:
                errors.append(f"{binding['form_key']}: unexpected completion claim for {field}")
    if bindings_doc.get("engine_binding_status") != "specification_only_no_c_source_generated":
        errors.append("manifest must honestly remain specification-only")
    return errors


def main():
    errors = validate(load("data/forms/forms.json"), load("data/project/form-engine-bindings.json"))
    if errors:
        raise SystemExit("\\n".join("ERROR: " + error for error in errors))
    print(f"Form-engine bindings: OK ({len(load('data/project/form-engine-bindings.json')['forms'])} forms; no engine IDs fabricated)")


if __name__ == "__main__":
    main()
