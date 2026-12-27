#!/usr/bin/env python3
"""Validate the eight-region campaign progression draft."""
from __future__ import annotations
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "data" / "regions" / "progression-plan.json"
REGIONS = {"kanto", "johto", "hoenn", "sevii_islands", "sinnoh", "unova", "kalos", "alola"}
ALLOWED_KINDS = {"start", "milestone", "league", "unlock", "postgame", "finale"}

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
    seen_unlocks: set[str] = set()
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
        if not isinstance(region, str) or region not in REGIONS:
            errors.append(f"{label}.region must be one of the eight campaign regions")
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
            unlocks = step.get("unlocks")
            if not isinstance(unlocks, list) or not unlocks or any(not isinstance(x, str) or x not in REGIONS for x in unlocks):
                errors.append(f"{label}.unlocks must be a non-empty list of known region keys")
            elif len(set(unlocks)) != len(unlocks):
                errors.append(f"{label}.unlocks must not contain duplicates")
            else:
                seen_unlocks.update(unlocks)
    if kinds and kinds[0] != "start":
        errors.append("The first progression step must be start")
    if kinds.count("start") != 1:
        errors.append("Progression must contain exactly one start step")
    if "league" not in kinds:
        errors.append("Progression must contain at least one league step")
    if "unlock" not in kinds:
        errors.append("Progression must contain at least one unlock step")
    if kinds.count("finale") != 1:
        errors.append("Progression must contain exactly one final finale step")
    if kinds and kinds[-1] != "finale":
        errors.append("The final progression step must be finale")
    regions = {s.get("region") for s in steps if isinstance(s, dict) and isinstance(s.get("region"), str)}
    if not REGIONS.issubset(regions):
        missing = sorted(REGIONS - regions)
        errors.append("Progression must include all eight regions; missing: " + ", ".join(missing))
    if not {"johto", "hoenn", "sevii_islands", "sinnoh", "unova", "kalos", "alola"}.issubset(seen_unlocks):
        missing = sorted({"johto", "hoenn", "sevii_islands", "sinnoh", "unova", "kalos", "alola"} - seen_unlocks)
        errors.append("Unlock steps must make every postgame region reachable; missing: " + ", ".join(missing))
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
    print(f"Eight-region progression draft: OK ({len(data['progression'])} steps; not engine implementation)")

if __name__ == "__main__":
    main()
