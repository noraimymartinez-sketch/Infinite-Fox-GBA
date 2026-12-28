#!/usr/bin/env python3
"""Validate the first Kanto beta content contract and its engine patch references."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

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
        errors.append("Beta patch series is missing the Route 3/Mt. Moon/Cerulean blockout patch.")
    for token in (
        "TRAINER_FLAGS_LEGACY_COUNT 864", "TRAINER_FLAGS_EXTENDED_COUNT 1184",
        "MAX_TRAINERS_COUNT_EMERALD (TRAINER_FLAGS_LEGACY_COUNT + TRAINER_FLAGS_EXTENDED_COUNT)",
        "TRAINER_FLAGS_START + TRAINER_FLAGS_LEGACY_COUNT - 1",
        "infiniteRegionsTrainerFlags", "INFINITE_REGIONS_SAVE_VERSION 2",
        "InfiniteRegions_HasTrainerBeenFought", "InfiniteRegions_SetTrainerDefeated",
        "InfiniteRegions_ClearTrainerDefeated", "HasTrainerBeenFought(temp->params.opponentA)",
    ):
        if token not in trainer_flags:
            errors.append(f"Extended trainer flag patch is missing {token}.")
    for token in (
        "MAP_INFINITE_REGIONS_ROUTE2", "MAP_INFINITE_REGIONS_VIRIDIAN_FOREST",
        "MAP_INFINITE_REGIONS_PEWTER_CITY", "MAP_INFINITE_REGIONS_PEWTER_MUSEUM_1F",
        "MAP_INFINITE_REGIONS_PEWTER_MUSEUM_2F", "MAP_INFINITE_REGIONS_PEWTER_GYM",
        "TRAINER_LUCAS_KANTO_ROUTE2", "TRAINER_MAYA_KANTO_ROUTE2",
        "TRAINER_KEVIN_KANTO_FOREST", "TRAINER_LUIS_KANTO_FOREST",
        "TRAINER_SARA_KANTO_FOREST", "TRAINER_GUIDE_PEWTER_GYM",
        "TRAINER_BROCK_KANTO_GYM", "TRAINERS_COUNT_EMERALD     864", "Special_InfiniteRegionsPewterBadgeEarned",
        "Special_InfiniteRegionsMuseumRewardClaimed", "Special_InfiniteRegionsForestEventCompleted",
    ):
        if token not in kanto_block_02:
            errors.append(f"Kanto block 2 patch is missing {token}.")
    for forbidden in ("FLAG_BADGE01_GET", "FLAG_DEFEATED_BROCK", "VAR_MAP_SCENE_PEWTER_CITY"):
        if forbidden in kanto_block_02:
            errors.append(f"Kanto block 2 must not reuse global story state: {forbidden}.")

    def extract_added_file(path: str) -> str:
        marker = f"diff --git a/{path} b/{path}" + chr(10)
        if marker not in kanto_block_02:
            errors.append(f"Kanto block 2 patch does not create {path}.")
            return ""
        section = kanto_block_02.split(marker, 1)[1].split(chr(10) + "diff --git ", 1)[0]
        lines = section.splitlines()
        try:
            hunk_index = next(i for i, line in enumerate(lines) if line.startswith("@@ "))
        except StopIteration:
            errors.append(f"Kanto block 2 patch has no file hunk for {path}.")
            return ""
        return chr(10).join(line[1:] for line in lines[hunk_index + 1:] if line.startswith("+") and not line.startswith("+++"))

    def extract_added_file_from_patch(patch_text: str, path: str) -> str:
        marker = f"diff --git a/{path} b/{path}" + chr(10)
        if marker not in patch_text:
            errors.append(f"Patch does not create {path}.")
            return ""
        section = patch_text.split(marker, 1)[1].split(chr(10) + "diff --git ", 1)[0]
        lines = section.splitlines()
        try:
            hunk_index = next(i for i, line in enumerate(lines) if line.startswith("@@ "))
        except StopIteration:
            errors.append(f"Patch has no file hunk for {path}.")
            return ""
        return chr(10).join(line[1:] for line in lines[hunk_index + 1:] if line.startswith("+") and not line.startswith("+++"))

    map_paths = [
        "data/maps/Route2_InfiniteRegions/map.json",
        "data/maps/ViridianForest_InfiniteRegions/map.json",
        "data/maps/PewterCity_InfiniteRegions/map.json",
        "data/maps/PewterCity_Museum1F_InfiniteRegions/map.json",
        "data/maps/PewterCity_Museum2F_InfiniteRegions/map.json",
        "data/maps/PewterCity_Gym_InfiniteRegions/map.json",
    ]
    parsed_maps = {}
    for path in map_paths:
        raw_map = extract_added_file(path)
        try:
            map_data = json.loads(raw_map)
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {path}: {exc}.")
            continue
        parsed_maps[map_data.get("id")] = map_data
        if map_data.get("region") != "REGION_KANTO":
            errors.append(f"{path} must belong to REGION_KANTO.")
        if not map_data.get("name", "").endswith("_InfiniteRegions"):
            errors.append(f"{path} must use the InfiniteRegions map namespace.")
    if len(parsed_maps) != 6:
        errors.append("Kanto block 2 must create exactly six unique maps.")
    known_destinations = set(parsed_maps) | {"MAP_INFINITE_REGIONS_VIRIDIAN_CITY"}
    for map_id, map_data in parsed_maps.items():
        for warp in map_data.get("warp_events", []):
            if warp.get("dest_map") not in known_destinations:
                errors.append(f"{map_id} has an unresolved warp destination: {warp.get('dest_map')}.")
    for map_name in (
        "Route2_InfiniteRegions", "ViridianForest_InfiniteRegions", "PewterCity_InfiniteRegions",
        "PewterCity_Museum1F_InfiniteRegions", "PewterCity_Museum2F_InfiniteRegions",
        "PewterCity_Gym_InfiniteRegions",
    ):
        if map_name not in kanto_block_02:
            errors.append(f"Kanto block 2 map group is missing {map_name}.")
        include_path = f'data/maps/{map_name}/scripts.inc'
        if include_path not in kanto_block_02:
            errors.append(f"data/event_scripts.s does not include {include_path}.")
    route2 = parsed_maps.get("MAP_INFINITE_REGIONS_ROUTE2", {})
    route2_connections = {c.get("map") for c in route2.get("connections", [])}
    if not {"MAP_INFINITE_REGIONS_PEWTER_CITY", "MAP_INFINITE_REGIONS_VIRIDIAN_CITY"}.issubset(route2_connections):
        errors.append("Route 2 must connect Viridian City and Pewter City.")
    expected_script_paths = [
        "data/maps/Route2_InfiniteRegions/scripts.inc",
        "data/maps/ViridianForest_InfiniteRegions/scripts.inc",
        "data/maps/PewterCity_InfiniteRegions/scripts.inc",
        "data/maps/PewterCity_Museum1F_InfiniteRegions/scripts.inc",
        "data/maps/PewterCity_Museum2F_InfiniteRegions/scripts.inc",
        "data/maps/PewterCity_Gym_InfiniteRegions/scripts.inc",
    ]
    for path in expected_script_paths:
        if not extract_added_file(path).strip():
            errors.append(f"Kanto block 2 is missing event scripts for {path}.")
    for token in ("INFINITE_REGIONS_KANTO_EVENT_PEWTER_BADGE", "INFINITE_REGIONS_KANTO_EVENT_MUSEUM_REWARD", "INFINITE_REGIONS_KANTO_EVENT_VIRIDIAN_FOREST_SIDE_EVENT", "Special_InfiniteRegionsPewterBadgeEarned", "Special_InfiniteRegionsPewterBadgeCheck", "Special_InfiniteRegionsMuseumRewardClaimed", "Special_InfiniteRegionsMuseumRewardCheck", "Special_InfiniteRegionsForestEventCompleted", "Special_InfiniteRegionsForestEventCheck"):
        if token not in kanto_milestones:
            errors.append(f"Kanto milestone patch is missing {token}.")
        if token not in milestone_harness and token.startswith("Special_"):
            errors.append(f"Regional state harness does not exercise {token}.")
    for token in ("INFINITE_REGIONS_KANTO_EVENT_STARTER_CHOSEN", "Special_InfiniteRegionsStarterChosen", "Special_InfiniteRegionsStarterChosenCheck", "InfiniteRegions_SetEventFlag", "FLAG_SYS_POKEMON_GET"):
        if token not in starter_state:
            errors.append(f"Kanto namespaced starter patch is missing {token}.")
    starter_additions = "\n".join(line[1:] for line in starter_state.splitlines() if line.startswith("+") and not line.startswith("+++"))
    if "FLAG_HIDE_LITTLEROOT_TOWN_BIRCHS_LAB_POKEBALL" in starter_additions:
        errors.append("Kanto starter patch must not reuse Hoenn lab hide flags.")
    if "VAR_STARTER_MON" in starter_additions or "VAR_REPEL_STEP_COUNT" in starter_additions:
        errors.append("Kanto starter patch must not allocate Emerald/FRLG story variables.")
    for token in ('region == "REGION_KANTO"', 'map_name.find("_InfiniteRegions")', "LAYOUT_LITTLEROOT_TOWN", "LAYOUT_ROUTE104"):
        if token not in compatibility_patch:
            errors.append(f"Emerald map compatibility patch is missing {token}.")

    if "0011-kanto-route3-mt-moon-cerulean-blockout.patch" not in series:
        errors.append("Beta patch series is missing the Kanto Route 3/Mt. Moon/Cerulean blockout patch.")
    required_block_03 = (
        "MAP_INFINITE_REGIONS_ROUTE3", "MAP_INFINITE_REGIONS_MT_MOON_1F",
        "MAP_INFINITE_REGIONS_ROUTE4", "MAP_INFINITE_REGIONS_CERULEAN_CITY",
        "MAP_INFINITE_REGIONS_CERULEAN_GYM", "TRAINER_COLTON_KANTO_ROUTE3",
        "TRAINER_MARCOS_MT_MOON", "TRAINER_MISTY_KANTO_GYM",
        "Special_InfiniteRegionsCascadeBadgeEarned", "INFINITE_REGIONS_KANTO_EVENT_CASCADE_BADGE",
    )
    for token in required_block_03:
        if token not in kanto_block_03:
            errors.append(f"Kanto block 3 patch is missing {token}.")
    for forbidden in ("FLAG_BADGE02_GET", "FLAG_DEFEATED_MISTY", "VAR_MAP_SCENE_CERULEAN_CITY"):
        if forbidden in kanto_block_03:
            errors.append(f"Kanto block 3 must not reuse global story state: {forbidden}.")

    def extract_block_03_file(path: str) -> str:
        marker = f"diff --git a/{path} b/{path}" + chr(10)
        if marker not in kanto_block_03:
            errors.append(f"Kanto block 3 patch does not create {path}.")
            return ""
        section = kanto_block_03.split(marker, 1)[1].split(chr(10) + "diff --git ", 1)[0]
        lines = section.splitlines()
        try:
            hunk_index = next(i for i, line in enumerate(lines) if line.startswith("@@ "))
        except StopIteration:
            errors.append(f"Kanto block 3 patch has no file hunk for {path}.")
            return ""
        return chr(10).join(line[1:] for line in lines[hunk_index + 1:] if line.startswith("+") and not line.startswith("+++"))

    block_03_maps = {
        "data/maps/Route3_InfiniteRegions/map.json": ("MAP_INFINITE_REGIONS_ROUTE3", "LAYOUT_ROUTE3"),
        "data/maps/MtMoon1F_InfiniteRegions/map.json": ("MAP_INFINITE_REGIONS_MT_MOON_1F", "LAYOUT_MT_MOON_1F"),
        "data/maps/Route4_InfiniteRegions/map.json": ("MAP_INFINITE_REGIONS_ROUTE4", "LAYOUT_ROUTE4"),
        "data/maps/CeruleanCity_InfiniteRegions/map.json": ("MAP_INFINITE_REGIONS_CERULEAN_CITY", "LAYOUT_CERULEAN_CITY"),
        "data/maps/CeruleanCity_Gym_InfiniteRegions/map.json": ("MAP_INFINITE_REGIONS_CERULEAN_GYM", "LAYOUT_CERULEAN_CITY_GYM"),
    }
    parsed_block_03 = {}
    for path, (expected_id, expected_layout) in block_03_maps.items():
        try:
            map_data = json.loads(extract_block_03_file(path))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {path}: {exc}.")
            continue
        parsed_block_03[map_data.get("id")] = map_data
        if map_data.get("id") != expected_id or map_data.get("layout") != expected_layout:
            errors.append(f"{path} must use its native Kanto map ID and layout.")
        if map_data.get("region") != "REGION_KANTO" or not map_data.get("name", "").endswith("_InfiniteRegions"):
            errors.append(f"{path} must be a namespaced Kanto map.")
    if len(parsed_block_03) != 5:
        errors.append("Kanto block 3 must create exactly five unique maps.")
    known_block_03 = set(parsed_block_03) | {
        "MAP_INFINITE_REGIONS_PEWTER_CITY", "MAP_INFINITE_REGIONS_ROUTE3",
        "MAP_INFINITE_REGIONS_ROUTE4", "MAP_INFINITE_REGIONS_CERULEAN_CITY",
        "MAP_INFINITE_REGIONS_MT_MOON_1F",
    }
    for map_id, map_data in parsed_block_03.items():
        for warp in map_data.get("warp_events", []):
            if warp.get("dest_map") not in known_block_03:
                errors.append(f"{map_id} has an unresolved block 3 warp destination: {warp.get('dest_map')}.")
        for connection in map_data.get("connections") or []:
            if connection.get("map") not in known_block_03:
                errors.append(f"{map_id} has an unresolved block 3 connection: {connection.get('map')}.")
    route3 = parsed_block_03.get("MAP_INFINITE_REGIONS_ROUTE3", {})
    route4 = parsed_block_03.get("MAP_INFINITE_REGIONS_ROUTE4", {})
    cerulean = parsed_block_03.get("MAP_INFINITE_REGIONS_CERULEAN_CITY", {})
    if not {"MAP_INFINITE_REGIONS_PEWTER_CITY", "MAP_INFINITE_REGIONS_ROUTE4"}.issubset({c.get("map") for c in route3.get("connections", [])}):
        errors.append("Route 3 must connect Pewter City and Route 4.")
    if not {"MAP_INFINITE_REGIONS_ROUTE3", "MAP_INFINITE_REGIONS_CERULEAN_CITY"}.issubset({c.get("map") for c in route4.get("connections", [])}):
        errors.append("Route 4 must connect Route 3 and Cerulean City.")
    if "MAP_INFINITE_REGIONS_ROUTE4" not in {c.get("map") for c in cerulean.get("connections", [])}:
        errors.append("Cerulean City must connect back to Route 4.")
    for name in ("Route3_InfiniteRegions", "MtMoon1F_InfiniteRegions", "Route4_InfiniteRegions", "CeruleanCity_InfiniteRegions", "CeruleanCity_Gym_InfiniteRegions"):
        if f"data/maps/{name}/scripts.inc" not in kanto_block_03:
            errors.append(f"Kanto block 3 is missing event script include for {name}.")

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
        "trainerbattle_single TRAINER_KANTO_MISTY",
        "checkitemspace ITEM_TM03", "giveitem ITEM_MOON_STONE",
    ):
        if token not in kanto_block_03:
            errors.append(f"Kanto block 3 patch is missing {token}.")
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
    print("Kanto beta content contract: OK (Pallet Town through Pewter City blockout and regional milestone flags are patched; engine build and emulator validation remain pending).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
