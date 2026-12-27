#!/usr/bin/env python3
"""Validate the machine-readable IV/EV design policy (not game-engine integration)."""
from __future__ import annotations
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
POLICY_PATH = ROOT / "data/project/ev-iv-policy.json"
EXPECTED_ROUTES = {"wild", "trainer", "gift", "scripted", "egg", "runtime_generated"}
EXPECTED_EV_POINTS = {"creation", "vitamins", "battle_ev_gain", "trainer_data", "save_load", "editor"}
EXPECTED_ACTORS = {"player", "opponent"}


def validate_policy(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["policy root must be an object"]
    if set(data) != {"schema_version", "iv_policy", "ev_policy", "implementation_status"}:
        errors.append("policy root has missing or unknown fields")
    if type(data.get("schema_version")) is not int or data.get("schema_version") != 1:
        errors.append("schema_version must be integer 1")
    if data.get("implementation_status") != "specification_only":
        errors.append("implementation_status must remain specification_only until engine integration is tested")

    iv = data.get("iv_policy")
    if not isinstance(iv, dict) or set(iv) != {"all_six_stats", "applies_to", "creation_routes"}:
        errors.append("iv_policy has invalid structure")
    else:
        if type(iv["all_six_stats"]) is not int or iv["all_six_stats"] != 31:
            errors.append("iv_policy.all_six_stats must be integer 31")
        actors = iv["applies_to"]
        if not isinstance(actors, list) or set(actors) != EXPECTED_ACTORS:
            errors.append("iv_policy.applies_to must include player and opponent")
        routes = iv["creation_routes"]
        if not isinstance(routes, list) or set(routes) != EXPECTED_ROUTES:
            errors.append("iv_policy.creation_routes must enumerate all six required routes")

    ev = data.get("ev_policy")
    if not isinstance(ev, dict) or set(ev) != {"max_per_stat", "max_nonzero_stats", "max_total", "applies_to", "enforcement_points"}:
        errors.append("ev_policy has invalid structure")
    else:
        expected = {"max_per_stat": 252, "max_nonzero_stats": 3, "max_total": 756}
        for key, value in expected.items():
            if type(ev[key]) is not int or ev[key] != value:
                errors.append(f"ev_policy.{key} must be integer {value}")
        actors = ev["applies_to"]
        if not isinstance(actors, list) or set(actors) != EXPECTED_ACTORS:
            errors.append("ev_policy.applies_to must include player and opponent")
        points = ev["enforcement_points"]
        if not isinstance(points, list) or set(points) != EXPECTED_EV_POINTS:
            errors.append("ev_policy.enforcement_points must enumerate all six enforcement points")
    return errors


def main() -> None:
    try:
        data = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read IV/EV policy: {exc}", file=sys.stderr)
        raise SystemExit(1)
    errors = validate_policy(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
    print("IV/EV policy contract: OK (specification only; engine not integrated)")


if __name__ == "__main__":
    main()
