#!/usr/bin/env python3
"""Validate alternate-form registry structure without third-party packages."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "forms" / "forms.json"
IDENTIFIER = re.compile(r"^[a-z0-9_]+$")
KINDS = {"regional", "seasonal", "gender", "cosmetic", "special"}

def validate_catalog(data: Any) -> list[str]:
    if not isinstance(data, dict):
        return ["Catalog root must be a JSON object"]
    errors: list[str] = []
    if data.get("schema_version") != 1:
        errors.append("'schema_version' must be 1")
    forms = data.get("forms")
    if not isinstance(forms, list):
        return errors + ["'forms' must be a list"]
    seen: set[str] = set()
    for i, form in enumerate(forms):
        p = f"forms[{i}]"
        if not isinstance(form, dict):
            errors.append(f"{p} must be an object")
            continue
        required = {"form_key", "species_key", "form_kind", "region_key", "name_es"}
        missing = sorted(required - form.keys())
        if missing:
            errors.append(f"{p} missing: {', '.join(missing)}")
            continue
        key = form["form_key"]
        if not isinstance(key, str) or not IDENTIFIER.fullmatch(key):
            errors.append(f"{p}.form_key must match [a-z0-9_]+")
        elif key in seen:
            errors.append(f"{p}.form_key duplicates '{key}'")
        else:
            seen.add(key)
        species = form["species_key"]
        if not isinstance(species, str) or not IDENTIFIER.fullmatch(species):
            errors.append(f"{p}.species_key must match [a-z0-9_]+")
        kind = form["form_kind"]
        if not isinstance(kind, str) or kind not in KINDS:
            errors.append(f"{p}.form_kind is invalid")
        region = form["region_key"]
        if kind == "regional" and (
            not isinstance(region, str) or not IDENTIFIER.fullmatch(region)
        ):
            errors.append(f"{p}.region_key is required for regional forms")
        elif kind in KINDS - {"regional"} and region is not None:
            errors.append(f"{p}.region_key must be null for non-regional forms")
        name = form["name_es"]
        if not isinstance(name, str) or not name.strip():
            errors.append(f"{p}.name_es must be a non-empty string")
    return errors

def main() -> None:
    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print("ERROR: Missing data/forms/forms.json", file=sys.stderr)
        raise SystemExit(1)
    except json.JSONDecodeError as exc:
        print(f"ERROR: Invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}", file=sys.stderr)
        raise SystemExit(1)
    errors = validate_catalog(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
    print(f"Form registry: OK ({len(data['forms'])} entries)")

if __name__ == "__main__":
    main()
