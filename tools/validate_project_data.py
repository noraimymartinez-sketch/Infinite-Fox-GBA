#!/usr/bin/env python3
"""Validate project-owned configuration for Pokémon Infinite Regions."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "data" / "project" / "project-config.json"


def validate_config(data: Any) -> list[str]:
    """Return all configuration errors; an empty list means valid."""
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["The configuration root must be a JSON object"]

    required = {
        "project", "version", "base_game", "target_revision",
        "language", "regions", "gameplay_rules", "status",
    }
    missing = sorted(required - data.keys())
    if missing:
        errors.append("Missing top-level keys: " + ", ".join(missing))
        return errors

    for key in ("project", "version", "base_game", "target_revision", "language", "status"):
        if not isinstance(data[key], str) or not data[key].strip():
            errors.append(f"'{key}' must be a non-empty string")

    regions = data["regions"]
    rules = data["gameplay_rules"]
    if not isinstance(regions, dict):
        errors.append("'regions' must be a JSON object")
    else:
        main = regions.get("main")
        postgame = regions.get("postgame")
        if not isinstance(main, list) or any(not isinstance(x, str) for x in main):
            errors.append("'regions.main' must be a list of strings")
        elif main != ["Kanto"]:
            errors.append("The main region must currently be configured as ['Kanto']")
        if not isinstance(postgame, list) or any(not isinstance(x, str) for x in postgame):
            errors.append("'regions.postgame' must be a list of strings")
        elif not {"Johto", "Hoenn"}.issubset(set(postgame)):
            errors.append("Postgame regions must include Johto and Hoenn")

    if not isinstance(rules, dict):
        errors.append("'gameplay_rules' must be a JSON object")
    else:
        expected = {
            "perfect_ivs": True,
            "ev_cap_per_stat": 252,
            "ev_max_nonzero_stats": 3,
            "ev_total_cap": 756,
        }
        for key, value in expected.items():
            actual = rules.get(key)
            if type(actual) is not type(value) or actual != value:
                errors.append(f"'gameplay_rules.{key}' must be {str(value).lower() if isinstance(value, bool) else value}")

    return errors


def main() -> None:
    try:
        data = json.loads(CONFIG.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"ERROR: Missing configuration: {CONFIG.relative_to(ROOT)}", file=sys.stderr)
        raise SystemExit(1)
    except json.JSONDecodeError as exc:
        print(f"ERROR: Invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}", file=sys.stderr)
        raise SystemExit(1)

    errors = validate_config(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
    print("Project configuration: OK")


if __name__ == "__main__":
    main()
