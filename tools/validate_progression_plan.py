#!/usr/bin/env python3
"""Validate the draft regional progression graph."""
from __future__ import annotations
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "data" / "regions" / "progression-plan.json"
ALLOWED_KINDS = {"start", "milestone", "league", "unlock", "postgame"}

def validate_plan(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["Plan root must be an object"]
    if data.get("schema_version") != 1:
        errors.append("'schema_version' must be 1")
    if data.get("status") != "design_draft_not_engine_implementation":
        errors.append("Plan status must clearly identify this as a design draft")
    if data.get("main_region") != "kanto":
        errors.append("Main region must be kanto")
    steps = data.get("progression")
    if not isinstance(steps, list) or not steps:
        return errors + ["'progression' must be a non-empty list"]
    ids: set[str] = set()
    kinds: list[str] = []
    unlock_step_seen = False
    for i, step in enumerate(steps):
        label = f"progression[{i}]"
        if not isinstance(step, dict):
            errors.append(f"{label} must be an object")
            continue
        for field in ("id", "region", "kind", "required", "description_es"):
            if field not in step:
                errors.append(f"{label} missing '{field}'")
        step_id = step.get("id")
        if not isinstance(step_id, str) or not step_id.strip():
            errors.append(f"{label}.id must be a non-empty string")
        elif step_id in ids:
            errors.append(f"{label}.id duplicates '{step_id}'")
        else:
            ids.add(step_id)
        region = step.get("region")
        if not isinstance(region, str) or region not in {"kanto", "johto", "hoenn"}:
            errors.append(f"{label}.region must be kanto, johto or hoenn")
        kind = step.get("kind")
        if not isinstance(kind, str) or kind not in ALLOWED_KINDS:
            errors.append(f"{label}.kind is invalid")
        else:
            kinds.append(kind)
        if not isinstance(step.get("required"), bool):
            errors.append(f"{label}.required must be boolean")
        if not isinstance(step.get("description_es"), str) or not step["description_es"].strip():
            errors.append(f"{label}.description_es must be non-empty")
        if kind == "unlock":
            unlock_step_seen = True
            unlocks = step.get("unlocks")
            if not isinstance(unlocks, list) or any(not isinstance(x, str) for x in unlocks) or set(unlocks) != {"johto", "hoenn"}:
                errors.append(f"{label}.unlocks must contain johto and hoenn")
        if isinstance(region, str) and region in {"johto", "hoenn"} and kind == "postgame" and not unlock_step_seen:
            errors.append(f"{label}: postgame region appears before the unlock step")
    if kinds and kinds[0] != "start":
        errors.append("The first progression step must be start")
    if kinds.count("league") != 1:
        errors.append("Progression must contain exactly one league step")
    if kinds.count("unlock") != 1:
        errors.append("Progression must contain exactly one unlock step")
    if kinds and kinds[-1] != "postgame":
        errors.append("The final progression step must be postgame")
    regions = {s.get("region") for s in steps if isinstance(s, dict) and isinstance(s.get("region"), str)}
    if not {"kanto", "johto", "hoenn"}.issubset(regions):
        errors.append("Progression must include Kanto, Johto and Hoenn")
    return errors

def main() -> None:
    try:
        data = json.loads(PLAN.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: Cannot read progression plan: {exc}", file=sys.stderr)
        raise SystemExit(1)
    errors = validate_plan(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
    print(f"Regional progression draft: OK ({len(data['progression'])} steps; not engine implementation)")

if __name__ == "__main__":
    main()
