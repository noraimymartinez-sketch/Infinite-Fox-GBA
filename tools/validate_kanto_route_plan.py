#!/usr/bin/env python3
"""Validate the Kanto route design without claiming engine implementation."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAN_PATH = ROOT / "data/regions/kanto-route-plan.json"


def load_plan(path: Path = PLAN_PATH) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def validate(plan: dict) -> list[str]:
    errors: list[str] = []
    gyms = plan.get("gyms", [])
    expected_ids = [f"kanto_gym_{i:02d}" for i in range(1, 9)]

    if [gym.get("order") for gym in gyms] != list(range(1, 9)):
        errors.append("Los gimnasios deben estar ordenados del 1 al 8.")
    if [gym.get("id") for gym in gyms] != expected_ids:
        errors.append("Los IDs de gimnasio deben ser consecutivos del 01 al 08.")

    for index, gym in enumerate(gyms):
        expected_prereqs = ["kanto_start"] if index == 0 else [expected_ids[index - 1]]
        if gym.get("prerequisites") != expected_prereqs:
            errors.append(f"Prerrequisitos incorrectos en {gym.get('id', index)}.")

    league = plan.get("league", {})
    if league.get("id") != "kanto_league":
        errors.append("Falta el identificador kanto_league.")
    if league.get("prerequisites") != expected_ids:
        errors.append("La Liga debe requerir las ocho medallas.")
    if set(league.get("completion_unlocks", [])) != {"johto_postgame", "hoenn_postgame"}:
        errors.append("La Liga debe desbloquear Johto y Hoenn.")

    postgame = {item.get("id"): item for item in plan.get("postgame", [])}
    for key, region in (("johto_postgame", "johto"), ("hoenn_postgame", "hoenn")):
        item = postgame.get(key)
        if not item or item.get("region") != region or item.get("entry_requirement") != "kanto_league":
            errors.append(f"Configuración postgame incorrecta: {key}.")

    return errors


def main() -> int:
    errors = validate(load_plan())
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("Plan de ruta de Kanto válido (diseño; no implementación del motor).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
