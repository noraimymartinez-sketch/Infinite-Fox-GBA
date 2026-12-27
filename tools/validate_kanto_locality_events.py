#!/usr/bin/env python3
"""Validate a project-owned first Kanto locality event plan.

This is a data/design validator. It does not compile map scripts or alter saves.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PLAN_PATH = ROOT / "data/regions/kanto-pallet-town-event-plan.json"
KEY_RE = re.compile(r"^[a-z][a-z0-9_]*$")


def validate(plan: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(plan, dict):
        return ["plan root must be a JSON object"]
    required = {
        "schema_version", "region", "locality_id", "map_key", "map_source",
        "entry_event", "implementation_status", "events", "notes"
    }
    if set(plan) != required:
        errors.append("plan must contain exactly the documented top-level fields")
    if type(plan.get("schema_version")) is not int or plan.get("schema_version") != 1:
        errors.append("schema_version must be integer 1")
    if plan.get("region") != "kanto":
        errors.append("region must be kanto")
    for field in ("locality_id", "map_key", "entry_event"):
        value = plan.get(field)
        if not isinstance(value, str) or not KEY_RE.fullmatch(value):
            errors.append(f"{field} must be a lowercase identifier")
    if plan.get("implementation_status") != "design_only":
        errors.append("implementation_status must remain design_only until engine integration")
    if not isinstance(plan.get("map_source"), str) or not plan.get("map_source"):
        errors.append("map_source must explain the asset provenance/status")

    events = plan.get("events")
    if not isinstance(events, list) or not events:
        errors.append("events must be a non-empty list")
        return errors
    ids: list[str] = []
    by_id: dict[str, dict] = {}
    for index, event in enumerate(events):
        if not isinstance(event, dict) or set(event) != {
            "id", "prerequisites", "requires_flags", "sets_flags"
        }:
            errors.append(f"events[{index}] must contain id, prerequisites, requires_flags, sets_flags")
            continue
        event_id = event.get("id")
        if not isinstance(event_id, str) or not KEY_RE.fullmatch(event_id):
            errors.append(f"events[{index}].id must be a lowercase identifier")
            continue
        if event_id in by_id:
            errors.append(f"duplicate event id: {event_id}")
            continue
        ids.append(event_id)
        by_id[event_id] = event
        for field in ("prerequisites", "requires_flags", "sets_flags"):
            values = event.get(field)
            if not isinstance(values, list) or any(
                not isinstance(value, str) or not KEY_RE.fullmatch(value) for value in values
            ):
                errors.append(f"{event_id}.{field} must be a list of lowercase identifiers")
            elif len(values) != len(set(values)):
                errors.append(f"{event_id}.{field} contains duplicates")

    if ids and plan.get("entry_event") != ids[0]:
        errors.append("entry_event must be the first event in the ordered plan")
    completed: set[str] = set()
    available_flags: set[str] = set()
    for event_id in ids:
        event = by_id[event_id]
        prereqs = event.get("prerequisites", [])
        required_flags = event.get("requires_flags", [])
        writes = event.get("sets_flags", [])
        if not all(isinstance(x, str) for x in prereqs + required_flags + writes):
            continue
        for prerequisite in prereqs:
            if prerequisite not in by_id:
                errors.append(f"{event_id} references unknown prerequisite {prerequisite}")
            elif prerequisite not in completed:
                errors.append(f"{event_id} prerequisite {prerequisite} must appear earlier")
        for flag in required_flags:
            if flag not in available_flags:
                errors.append(f"{event_id} requires flag not set by an earlier event: {flag}")
        if any(flag in available_flags for flag in writes):
            errors.append(f"{event_id} writes a flag already assigned by an earlier event")
        completed.add(event_id)
        available_flags.update(writes)

    if plan.get("entry_event") not in by_id:
        errors.append("entry_event does not exist")
    if not isinstance(plan.get("notes"), list) or not plan.get("notes"):
        errors.append("notes must be a non-empty list")
    identifiers = [plan.get("locality_id"), plan.get("map_key"), plan.get("entry_event")]
    for event in events:
        if isinstance(event, dict):
            identifiers.extend([event.get("id")])
            for field in ("prerequisites", "requires_flags", "sets_flags"):
                values = event.get(field, [])
                if isinstance(values, list):
                    identifiers.extend(values)
    if any(isinstance(value, str) and (value.startswith("VAR_") or re.fullmatch(r"0x40[0-9A-Fa-f]{2}", value)) for value in identifiers):
        errors.append("plan identifiers must not embed upstream variable IDs or numeric save slots")
    return errors


def main() -> int:
    try:
        plan = json.loads(PLAN_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read Kanto locality event plan: {exc}", file=sys.stderr)
        return 1
    errors = validate(plan)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("Kanto Pallet Town event plan: OK (design only; engine integration pending)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
