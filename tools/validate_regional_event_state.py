#!/usr/bin/env python3
"""Validate the versioned, project-owned regional event-state format.

This validates a data contract only. It does not read or write game save files.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / "data/project/regional-event-state.example.json"
REGIONS = ("kanto", "johto", "hoenn")
CURRENT_SCHEMA_VERSION = 1


def validate_state(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["state root must be a JSON object"]
    if set(data) != {"schema_version", "regions"}:
        errors.append("state root must contain only schema_version and regions")

    version = data.get("schema_version")
    if type(version) is not int or version != CURRENT_SCHEMA_VERSION:
        errors.append(f"schema_version must be integer {CURRENT_SCHEMA_VERSION}")

    regions = data.get("regions")
    if not isinstance(regions, dict):
        errors.append("regions must be a JSON object")
        return errors
    if set(regions) != set(REGIONS):
        errors.append("regions must contain exactly kanto, johto, and hoenn")

    for region_name in REGIONS:
        if region_name not in regions:
            continue
        region = regions[region_name]
        if not isinstance(region, dict):
            errors.append(f"regions.{region_name} must be an object")
            continue
        if set(region) != {"completed_events", "flags"}:
            errors.append(f"regions.{region_name} must contain only completed_events and flags")

        events = region.get("completed_events")
        if not isinstance(events, list):
            errors.append(f"regions.{region_name}.completed_events must be a list")
        else:
            seen: set[str] = set()
            for index, event in enumerate(events):
                if not isinstance(event, str) or not event or any(
                    char not in "abcdefghijklmnopqrstuvwxyz0123456789_" for char in event
                ):
                    errors.append(f"regions.{region_name}.completed_events[{index}] must be a lowercase event key")
                elif event in seen:
                    errors.append(f"regions.{region_name}.completed_events contains duplicate '{event}'")
                else:
                    seen.add(event)

        flags = region.get("flags")
        if not isinstance(flags, dict):
            errors.append(f"regions.{region_name}.flags must be an object")
        else:
            for key, value in flags.items():
                if not isinstance(key, str) or not key or any(
                    char not in "abcdefghijklmnopqrstuvwxyz0123456789_" for char in key
                ):
                    errors.append(f"regions.{region_name}.flags contains invalid key {key!r}")
                if type(value) is not bool:
                    errors.append(f"regions.{region_name}.flags.{key} must be boolean")

    return errors


def main() -> None:
    try:
        data = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: Cannot read regional event-state example: {exc}", file=sys.stderr)
        raise SystemExit(1)
    errors = validate_state(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
    print("Regional event-state contract: OK")


if __name__ == "__main__":
    main()
