#!/usr/bin/env python3
"""Validate project-owned JSON configuration without external dependencies."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "data" / "project" / "project-config.json"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    try:
        data = json.loads(CONFIG.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"Missing configuration: {CONFIG.relative_to(ROOT)}")
    except json.JSONDecodeError as exc:
        fail(f"Invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}")

    required = {
        "project", "version", "base_game", "target_revision",
        "language", "regions", "gameplay_rules", "status"
    }
    missing = sorted(required - data.keys())
    if missing:
        fail("Missing top-level keys: " + ", ".join(missing))

    regions = data["regions"]
    rules = data["gameplay_rules"]
    if not isinstance(regions, dict) or not isinstance(rules, dict):
        fail("'regions' and 'gameplay_rules' must be JSON objects")

    if regions.get("main") != ["Kanto"]:
        fail("The main region must currently be configured as ['Kanto']")
    if not {"Johto", "Hoenn"}.issubset(set(regions.get("postgame", []))):
        fail("Postgame regions must include Johto and Hoenn")

    if rules.get("perfect_ivs") is not True:
        fail("perfect_ivs must be true")
    if rules.get("ev_cap_per_stat") != 252:
        fail("ev_cap_per_stat must be 252")
    if rules.get("ev_max_nonzero_stats") != 3:
        fail("ev_max_nonzero_stats must be 3")
    if rules.get("ev_total_cap") != 756:
        fail("ev_total_cap must be 756")

    print("Project configuration: OK")


if __name__ == "__main__":
    main()
