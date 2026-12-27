#!/usr/bin/env python3
"""Validate Hoenn's postgame route design; this does not implement game events."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAN_PATH = ROOT / "data/regions/hoenn-route-plan.json"

def load_plan(path: Path = PLAN_PATH) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)

def validate(plan: dict) -> list[str]:
    errors: list[str] = []
    entry = plan.get("entry", {})
    if entry.get("id") != "hoenn_postgame" or entry.get("requirement") != "kanto_league":
        errors.append("Hoenn debe requerir completar la Liga de Kanto.")
    gyms = plan.get("gyms", [])
    ids = [f"hoenn_gym_{i:02d}" for i in range(1, 9)]
    if [g.get("order") for g in gyms] != list(range(1, 9)):
        errors.append("Los gimnasios de Hoenn deben estar ordenados del 1 al 8.")
    if [g.get("id") for g in gyms] != ids:
        errors.append("Los IDs de gimnasio de Hoenn deben ser consecutivos del 01 al 08.")
    for index, gym in enumerate(gyms):
        expected = ["hoenn_postgame"] if index == 0 else [ids[index - 1]]
        if gym.get("prerequisites") != expected:
            errors.append(f"Prerrequisitos incorrectos en {gym.get('id', index)}.")
    league = plan.get("league", {})
    if league.get("id") != "hoenn_league":
        errors.append("Falta el identificador hoenn_league.")
    if league.get("prerequisites") != ids:
        errors.append("La Liga de Hoenn debe requerir las ocho medallas.")
    return errors

def main() -> int:
    errors = validate(load_plan())
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("Plan de ruta de Hoenn válido (diseño; no implementación del motor).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
