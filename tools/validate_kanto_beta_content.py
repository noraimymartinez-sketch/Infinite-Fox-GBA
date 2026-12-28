#!/usr/bin/env python3
"""Validate the first Kanto beta content contract and its engine patch references."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def extract_added_file_from_patch(patch_text: str, path: str) -> str:
    marker = f"diff --git a/{path} b/{path}" + chr(10)
    if marker not in patch_text:
        return ""
    section = patch_text.split(marker, 1)[1].split(chr(10) + "diff --git ", 1)[0]
    lines = section.splitlines()
    try:
        hunk_index = next(i for i, line in enumerate(lines) if line.startswith("@@ "))
    except StopIteration:
        return ""
    return chr(10).join(line[1:] for line in lines[hunk_index + 1:] if line.startswith("+") and not line.startswith("+++"))

def validate(root: Path = ROOT) -> list[str]:
    content = json.loads((root / "data/regions/kanto/first-beta-content.json").read_text(encoding="utf-8"))
    series = (root / "patches/beta/series").read_text(encoding="utf-8")
    persistent = (root / "patches/beta/0002-persistent-regional-progression.patch").read_text(encoding="utf-8")
    map_patch = (root / "patches/beta/0004-kanto-pallet-town-and-route1.patch").read_text(encoding="utf-8")
    compatibility_patch = (root / "patches/beta/0005-emerald-kanto-map-blockout-compatibility.patch").read_text(encoding="utf-8")
    trainers = (root / "patches/beta/0003-kanto-trainer-parties.patch").read_text(encoding="utf-8")
    expansion = (root / "patches/beta/0006-viridian-lab-and-regional-travel-menu.patch").read_text(encoding="utf-8")
    starter_state = (root / "patches/beta/0007-kanto-pallet-town-namespaced-starter-state.patch").read_text(encoding="utf-8")
    kanto_milestones = (root / "patches/beta/0008-kanto-regional-milestone-flags.patch").read_text(encoding="utf-8")
    kanto_block_02 = (root / "patches/beta/0009-kanto-route2-viridian-forest-pewter-blockout.patch").read_text(encoding="utf-8")
    trainer_flags = (root / "patches/beta/0010-extended-trainer-defeat-flags.patch").read_text(encoding="utf-8")
    kanto_block_03 = (root / "patches/beta/0011-kanto-route3-mt-moon-cerulean-blockout.patch").read_text(encoding="utf-8")
    milestone_harness = (root / "tests/region_state_harness.c").read_text(encoding="utf-8")
    errors = []
    if content.get("region") != "KANTO" or content.get("starting_location") != "MAP_INFINITE_REGIONS_PALLET_TOWN":
        errors.append("Kanto beta must start in Pallet Town.")
    required_events = {"IR_PALLET_EVENT_PROFESSOR", "IR_PALLET_EVENT_TRAVEL_GUIDE", "IR_PALLET_EVENT_SIGN"}
    event_ids = {event.get("id") for event in content.get("pallet_town_events", [])}
    if not required_events.issubset(event_ids):
        errors.append("Pallet Town opening event contract is incomplete.")
    expected_trainers = {"TRAINER_TOMAS_KANTO_ROUTE1", "TRAINER_MIGUEL_KANTO_ROUTE1"}
    trainer_ids = {trainer.get("id") for trainer in content.get("route_1_trainers", [])}
    if trainer_ids != expected_trainers:
        errors.append("Route 1 trainer roster does not match the two initial Kanto trainers.")
    for trainer_id in expected_trainers:
        if trainer_id not in trainers:
            errors.append(f"Trainer party patch is missing {trainer_id}.")
    for patch_name in ("0001-region-state-foundation.patch", "0002-persistent-regional-progression.patch", "0003-kanto-trainer-parties.patch", "0004-kanto-pallet-town-and-route1.patch", "0005-emerald-kanto-map-blockout-compatibility.patch", "0006-viridian-lab-and-regional-travel-menu.patch", "0007-kanto-pallet-town-namespaced-starter-state.patch"):
        if patch_name not in series:
            errors.append(f"Beta patch series is missing {patch_name}.")
    for token in ("infiniteRegionsMagic", "infiniteRegionsUnlockedMask", "InfiniteRegions_PrepareTravel", "SetWarpDestination", "InfiniteRegions_SetEventFlag"):
        if token not in persistent:
            errors.append(f"Persistent regional patch is missing {token}.")
    for token in ("MAP_INFINITE_REGIONS_PALLET_TOWN", "MAP_INFINITE_REGIONS_ROUTE1", "WarpToTruck", "InfiniteRegions_Init", "ProfessorLirio", "trainerbattle_single", "TRAINER_TOMAS_KANTO_ROUTE1", "TRAINER_MIGUEL_KANTO_ROUTE1"):
        if token not in map_patch:
            errors.append(f"Kanto map patch is missing {token}.")
    for token in ("MAP_INFINITE_REGIONS_VIRIDIAN_CITY", "MAP_INFINITE_REGIONS_PALLET_TOWN_LAB", "Special_InfiniteRegionsTravel", "givemon SPECIES_BULBASAUR, 5", "givemon SPECIES_CHARMANDER, 5", "givemon SPECIES_SQUIRTLE, 5"):
        if token not in expansion:
            errors.append(f"Kanto expansion patch is missing {token}.")
    if "0008-kanto-regional-milestone-flags.patch" not in series:
        errors.append("Beta patch series is missing the Kanto milestone flag patch.")
    if "0009-kanto-route2-viridian-forest-pewter-blockout.patch" not in series:
        errors.append("Beta patch series is missing the Kanto Route 2/Forest/Pewter blockout patch.")
    if "0010-extended-trainer-defeat-flags.patch" not in series:
        errors.append("Beta patch series is missing the extended trainer defeat flag patch.")
    if "0011-kanto-route3-mt-moon-cerulean-blockout.patch" not in series:
        errors.append("Beta patch series is missing the Route 3/Mt. Moon/Cerulean patch.")
    for token in (
        "TRAINER_KANTO_ROUTE3_BEN", "TRAINER_KANTO_ROUTE3_JANICE",
        "TRAINER_KANTO_ROUTE3_GREG", "TRAINER_KANTO_ROUTE3_SALLY",
        "TRAINER_KANTO_ROUTE3_COLTON", "TRAINER_KANTO_ROUTE3_ROBIN",
        "TRAINER_KANTO_ROUTE4_CRISSY", "TRAINER_KANTO_MT_MOON_IRIS",
        "TRAINER_KANTO_MT_MOON_KENT", "TRAINER_KANTO_MT_MOON_MARCOS",
        "TRAINER_KANTO_CERULEAN_GYM_LUIS", "TRAINER_KANTO_CERULEAN_GYM_DIANA",
        "TRAINER_KANTO_MISTY", "MAP_INFINITE_REGIONS_ROUTE3",
        "MAP_INFINITE_REGIONS_ROUTE4", "MAP_INFINITE_REGIONS_MT_MOON_1F",
        "MAP_INFINITE_REGIONS_CERULEAN_CITY", "MAP_INFINITE_REGIONS_CERULEAN_CITY_GYM",
        "INFINITE_REGIONS_KANTO_EVENT_CERULEAN_BADGE",
        "INFINITE_REGIONS_KANTO_EVENT_CERULEAN_TM_REWARD",
        "INFINITE_REGIONS_KANTO_EVENT_MT_MOON_RESEARCH",
        "Special_InfiniteRegionsCeruleanBadgeEarned",
        "Special_InfiniteRegionsCeruleanTmClaimed",
        "Special_InfiniteRegionsMtMoonResearchCompleted",
        "Special_InfiniteRegionsCeruleanBadgeCheck",
        "Special_InfiniteRegionsCeruleanTmCheck",
        "Special_InfiniteRegionsMtMoonResearchCheck",
        "trainerbattle_single TRAINER_KANTO_MISTY",
        "checkitemspace ITEM_TM03", "giveitem ITEM_MOON_STONE",
    ):
        if token not in kanto_block_03:
            errors.append(f"Kanto block 3 patch is missing {token}.")
        if token.startswith("Special_") and token not in milestone_harness:
            errors.append(f"Regional harness does not exercise {token}.")
    for map_name in ("Route3_InfiniteRegions", "Route4_InfiniteRegions", "MtMoon1F_InfiniteRegions", "CeruleanCity_InfiniteRegions", "CeruleanCity_Gym_InfiniteRegions"):
        if f'"{map_name}"' not in kanto_block_03:
            errors.append(f"Kanto block 3 map group is missing {map_name}.")
        if f'data/maps/{map_name}/scripts.inc' not in kanto_block_03:
            errors.append(f"Kanto block 3 event scripts are not included for {map_name}.")
    for path in (
        "data/maps/Route3_InfiniteRegions/map.json",
        "data/maps/Route4_InfiniteRegions/map.json",
        "data/maps/MtMoon1F_InfiniteRegions/map.json",
        "data/maps/CeruleanCity_InfiniteRegions/map.json",
        "data/maps/CeruleanCity_Gym_InfiniteRegions/map.json",
    ):
        raw_map = extract_added_file_from_patch(kanto_block_03, path)
        try:
            map_data = json.loads(raw_map)
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {path}: {exc}.")
            continue
        if map_data.get("region") != "REGION_KANTO":
            errors.append(f"{path} must belong to REGION_KANTO.")
        if not map_data.get("name", "").endswith("_InfiniteRegions"):
            errors.append(f"{path} must use the InfiniteRegions map namespace.")
    if "MAP_INFINITE_REGIONS_PEWTER_CITY" not in kanto_block_03 or "MAP_INFINITE_REGIONS_ROUTE4" not in kanto_block_03:
        errors.append("Route 3 must connect to Pewter and Route 4.")
    if '"map": "MAP_INFINITE_REGIONS_ROUTE3", "offset": 10, "direction": "right"' not in kanto_block_03:
        errors.append("Pewter City must provide the reciprocal Route 3 connection.")
    if "MAP_INFINITE_REGIONS_ROUTE3" not in kanto_block_03 or "MAP_INFINITE_REGIONS_CERULEAN_CITY" not in kanto_block_03:
        errors.append("Route 4 must connect Route 3 with Cerulean City.")
    if "0001-region-state-foundation.patch" not in series:
        errors.append("Beta patch series must retain its regional foundation.")
    return errors

def main() -> int:
    errors = validate()
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("Kanto beta content contract: OK (Pallet Town through Cerulean City blockout and regional milestones are patched; engine build and emulator validation remain pending).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
