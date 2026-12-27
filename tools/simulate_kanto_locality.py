#!/usr/bin/env python3
"""Design-level simulator for the first Kanto locality's isolated event state.

This operates on JSON data only. It is not linked to Emerald's save system.
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PLAN_PATH = ROOT / "data/regions/kanto-pallet-town-event-plan.json"
STATE_EXAMPLE_PATH = ROOT / "data/project/regional-event-state.example.json"


class EventBlocked(ValueError):
    """Raised when an event's prerequisites or flags are not satisfied."""


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def complete_event(state: dict, event: dict) -> dict:
    """Return a copied state with one event completed, or raise EventBlocked."""
    result = copy.deepcopy(state)
    region = result["regions"]["kanto"]
    event_id = event["id"]
    if event_id in region["completed_events"]:
        raise EventBlocked(f"event already completed: {event_id}")
    missing_events = [
        item for item in event["prerequisites"]
        if item not in region["completed_events"]
    ]
    if missing_events:
        raise EventBlocked(f"missing event prerequisites: {', '.join(missing_events)}")
    missing_flags = [
        flag for flag in event["requires_flags"]
        if region["flags"].get(flag) is not True
    ]
    if missing_flags:
        raise EventBlocked(f"missing required flags: {', '.join(missing_flags)}")
    region["completed_events"].append(event_id)
    for flag in event["sets_flags"]:
        region["flags"][flag] = True
    return result


def run_full_sequence(plan: dict, state: dict) -> dict:
    result = copy.deepcopy(state)
    for event in plan["events"]:
        result = complete_event(result, event)
    return result


def self_test() -> None:
    plan = load_json(PLAN_PATH)
    initial = load_json(STATE_EXAMPLE_PATH)
    untouched = copy.deepcopy(initial)

    # Later story stages must be blocked until earlier events have completed.
    try:
        complete_event(initial, plan["events"][2])
    except EventBlocked:
        pass
    else:
        raise AssertionError("starter selection should be blocked at a fresh save")

    final = run_full_sequence(plan, initial)
    if final["regions"]["kanto"]["completed_events"] != [
        event["id"] for event in plan["events"]
    ]:
        raise AssertionError("not all Kanto events were persisted in order")
    if initial != untouched:
        raise AssertionError("simulation mutated the original state object")

    # JSON save/load round trip must preserve the Kanto progress and other regions.
    restored = json.loads(json.dumps(final))
    if restored != final:
        raise AssertionError("JSON save/load round trip changed regional state")
    for region in ("johto", "hoenn"):
        if restored["regions"][region] != initial["regions"][region]:
            raise AssertionError(f"Kanto event changed {region} state")

    print("Kanto event-state simulation: OK (JSON model only; no game save integration)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="simulate the complete first-locality event sequence")
    args = parser.parse_args()
    if not args.self_test:
        parser.error("use --self-test")
    try:
        self_test()
    except (OSError, json.JSONDecodeError, KeyError, TypeError, AssertionError, EventBlocked) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
