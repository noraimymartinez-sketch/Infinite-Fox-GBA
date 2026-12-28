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
    kanto_block_04 = (root / "patches/beta/0012-kanto-nugget-bridge-route24-route25-rival.patch").read_text(encoding="utf-8")
    kanto_block_04 = (root / "patches/beta/0012-kanto-nugget-bridge-route25-rival.patch").read_text(encoding="utf-8")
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
    if "0012-kanto-nugget-bridge-route24-route25-rival.patch" not in series:
        errors.append("Beta patch series is missing the Nugget Bridge/Route 24/Route 25 patch.")
    if "0012-kanto-nugget-bridge-route25-rival.patch" not in series:
        errors.append("Beta patch series is missing the Nugget Bridge/Route 25/rival patch.")
    for token in (
        "TRAINER_COLTON_KANTO_ROUTE3", "TRAINER_BEN_KANTO_ROUTE3",
        "TRAINER_JANICE_KANTO_ROUTE3", "TRAINER_GREG_KANTO_ROUTE3",
        "TRAINER_SALLY_KANTO_ROUTE3", "TRAINER_JAMES_KANTO_ROUTE3",
        "TRAINER_MARCOS_MT_MOON", "TRAINER_JOSH_MT_MOON",
        "TRAINER_MIRIAM_MT_MOON", "TRAINER_JOVAN_MT_MOON",
        "TRAINER_DIANA_CERULEAN_GYM", "TRAINER_LUIS_CERULEAN_GYM",
        "TRAINER_MISTY_KANTO_GYM", "MAP_INFINITE_REGIONS_ROUTE3",
        "MAP_INFINITE_REGIONS_ROUTE4", "MAP_INFINITE_REGIONS_MT_MOON_1F",
        "MAP_INFINITE_REGIONS_CERULEAN_CITY", "MAP_INFINITE_REGIONS_CERULEAN_GYM",
        "INFINITE_REGIONS_KANTO_EVENT_CASCADE_BADGE",
        "INFINITE_REGIONS_KANTO_EVENT_CERULEAN_TM_REWARD",
        "INFINITE_REGIONS_KANTO_EVENT_MT_MOON_RESEARCH",
        "Special_InfiniteRegionsCascadeBadgeEarned",
        "Special_InfiniteRegionsCeruleanTmClaimed",
        "Special_InfiniteRegionsMtMoonResearchCompleted",
        "trainerbattle_single TRAINER_MISTY_KANTO_GYM",
        "checkitemspace ITEM_TM03", "giveitem ITEM_MOON_STONE",
    ):
        if token not in kanto_block_03:
            errors.append(f"Kanto block 3 patch is missing {token}.")
    for token in (
        "MAP_INFINITE_REGIONS_ROUTE24", "MAP_INFINITE_REGIONS_ROUTE25",
        "LAYOUT_ROUTE24", "LAYOUT_ROUTE25",
        "Route24_EventScript_Ethan", "Route24_EventScript_Shane",
        "Route25_EventScript_Franklin", "Route25_EventScript_Haley",
        "TRAINER_RIVAL_CERULEAN_BULBASAUR",
        "TRAINER_RIVAL_CERULEAN_CHARMANDER",
        "TRAINER_RIVAL_CERULEAN_SQUIRTLE",
        "INFINITE_REGIONS_KANTO_EVENT_STARTER_BULBASAUR",
        "INFINITE_REGIONS_KANTO_EVENT_STARTER_CHARMANDER",
        "INFINITE_REGIONS_KANTO_EVENT_STARTER_SQUIRTLE",
        "INFINITE_REGIONS_KANTO_EVENT_CERULEAN_RIVAL_DEFEATED",
        "Special_InfiniteRegionsStarterBulbasaurChosen",
        "Special_InfiniteRegionsStarterCharmanderChosen",
        "Special_InfiniteRegionsStarterSquirtleChosen",
        "Special_InfiniteRegionsCeruleanRivalDefeated",
        "Special_InfiniteRegionsCeruleanRivalCheck",
        "Special_InfiniteRegionsCascadeBadgeCheck",
        "trainerbattle_no_intro TRAINER_RIVAL_CERULEAN_BULBASAUR",
        "trainerbattle_no_intro TRAINER_RIVAL_CERULEAN_CHARMANDER",
        "trainerbattle_no_intro TRAINER_RIVAL_CERULEAN_SQUIRTLE",
    ):
        if token not in kanto_block_04:
            errors.append(f"Kanto block 4 patch is missing {token}.")
    route_maps = {}
    for path, expected_layout in (
        ("data/maps/Route24_InfiniteRegions/map.json", "LAYOUT_ROUTE24"),
        ("data/maps/Route25_InfiniteRegions/map.json", "LAYOUT_ROUTE25"),
    ):
        raw_map = extract_added_file_from_patch(kanto_block_04, path)
        try:
            map_data = json.loads(raw_map)
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {path}: {exc}.")
            continue
        route_maps[path] = map_data
        if map_data.get("region") != "REGION_KANTO" or map_data.get("layout") != expected_layout:
            errors.append(f"{path} must use its native Kanto layout.")
        if not map_data.get("name", "").endswith("_InfiniteRegions"):
            errors.append(f"{path} must use the InfiniteRegions map namespace.")
    route24_connections = route_maps.get("data/maps/Route24_InfiniteRegions/map.json", {}).get("connections", [])
    route25_connections = route_maps.get("data/maps/Route25_InfiniteRegions/map.json", {}).get("connections", [])
    if not any(c.get("map") == "MAP_INFINITE_REGIONS_CERULEAN_CITY" and c.get("direction") == "down" for c in route24_connections):
        errors.append("Route 24 must connect back to Cerulean City.")
    if not any(c.get("map") == "MAP_INFINITE_REGIONS_ROUTE25" and c.get("direction") == "right" for c in route24_connections):
        errors.append("Route 24 must connect to Route 25.")
    if not any(c.get("map") == "MAP_INFINITE_REGIONS_ROUTE24" and c.get("direction") == "left" for c in route25_connections):
        errors.append("Route 25 must connect back to Route 24.")
    if "Special_InfiniteRegionsCascadeBadgeCheck" not in kanto_block_04 or "Special_InfiniteRegionsCeruleanRivalDefeated" not in kanto_block_04:
        errors.append("The rival encounter must be badge-gated and saved in Kanto regional state.")
    if "Special_InfiniteRegionsStarterBulbasaurCheck" not in kanto_block_04 or "Special_InfiniteRegionsStarterCharmanderCheck" not in kanto_block_04:
        errors.append("The rival encounter must branch on the selected Kanto starter.")
    for path in (
        "data/maps/Route3_InfiniteRegions/map.json",
        "data/maps/Route4_InfiniteRegions/map.json",
        "data/maps/MtMoon1F_InfiniteRegions/map.json",
        "data/maps/CeruleanCity_InfiniteRegions/map.json",
        "data/maps/CeruleanGym_InfiniteRegions/map.json",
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
    if '"layout": "LAYOUT_CERULEAN_CITY_GYM"' not in kanto_block_03 or '"id": "MAP_INFINITE_REGIONS_CERULEAN_GYM"' not in kanto_block_03:
        errors.append("Cerulean Gym must use its native Kanto map ID and FRLG layout.")
    if "MAP_INFINITE_REGIONS_CERULEAN_GYM" not in kanto_block_03:
        errors.append("Cerulean City must connect to the custom Cerulean Gym map.")
    required_block_04_tokens = (
        "MAP_INFINITE_REGIONS_ROUTE24", "MAP_INFINITE_REGIONS_ROUTE25",
        "MAP_INFINITE_REGIONS_BILL_SEA_COTTAGE",
        "TRAINER_BLUE_KANTO_ROUTE24_BULBASAUR",
        "TRAINER_BLUE_KANTO_ROUTE24_CHARMANDER",
        "TRAINER_BLUE_KANTO_ROUTE24_SQUIRTLE",
        "TRAINER_CALE_KANTO_ROUTE24", "TRAINER_ALI_KANTO_ROUTE24",
        "TRAINER_TIMMY_KANTO_ROUTE24", "TRAINER_RELI_KANTO_ROUTE24",
        "TRAINER_ETHAN_KANTO_ROUTE24", "TRAINER_SHANE_KANTO_ROUTE24",
        "TRAINER_ROCKET_NUGGET_BRIDGE",
        "TRAINER_FRANKLIN_KANTO_ROUTE25", "TRAINER_JOEY_KANTO_ROUTE25",
        "TRAINER_WAYNE_KANTO_ROUTE25", "TRAINER_DAN_KANTO_ROUTE25",
        "TRAINER_KELSEY_KANTO_ROUTE25", "TRAINER_NOB_KANTO_ROUTE25",
        "TRAINER_FLINT_KANTO_ROUTE25", "TRAINER_CHAD_KANTO_ROUTE25",
        "TRAINER_HALEY_KANTO_ROUTE25",
        "INFINITE_REGIONS_KANTO_EVENT_STARTER_BULBASAUR",
        "INFINITE_REGIONS_KANTO_EVENT_STARTER_CHARMANDER",
        "INFINITE_REGIONS_KANTO_EVENT_STARTER_SQUIRTLE",
        "INFINITE_REGIONS_KANTO_EVENT_NUGGET_BRIDGE_REWARD",
        "Special_InfiniteRegionsKantoStarterBulbasaurCheck",
        "Special_InfiniteRegionsKantoStarterCharmanderCheck",
        "Special_InfiniteRegionsKantoStarterSquirtleCheck",
        "Special_InfiniteRegionsNuggetBridgeRewardCheck",
        "checkitemspace ITEM_NUGGET", "giveitem ITEM_NUGGET",
    )
    for token in required_block_04_tokens:
        if token not in kanto_block_04:
            errors.append(f"Kanto block 4 patch is missing {token}.")
    for path in (
        "data/maps/Route24_InfiniteRegions/map.json",
        "data/maps/Route25_InfiniteRegions/map.json",
        "data/maps/BillSeaCottage_InfiniteRegions/map.json",
    ):
        raw_map = extract_added_file_from_patch(kanto_block_04, path)
        try:
            map_data = json.loads(raw_map)
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {path}: {exc}.")
            continue
        if map_data.get("region") != "REGION_KANTO":
            errors.append(f"{path} must belong to REGION_KANTO.")
        if not map_data.get("name", "").endswith("_InfiniteRegions"):
            errors.append(f"{path} must use the InfiniteRegions map namespace.")
    if '"map": "MAP_INFINITE_REGIONS_ROUTE24", "offset": 12, "direction": "up"' not in kanto_block_04:
        errors.append("Cerulean City must connect north to Route 24.")
    if '"map": "MAP_INFINITE_REGIONS_CERULEAN_CITY", "offset": -12, "direction": "down"' not in kanto_block_04:
        errors.append("Route 24 must connect back to Cerulean City.")
    if '"map": "MAP_INFINITE_REGIONS_ROUTE25", "offset": 0, "direction": "right"' not in kanto_block_04:
        errors.append("Route 24 must connect east to Route 25.")
    if '"map": "MAP_INFINITE_REGIONS_ROUTE24", "offset": 0, "direction": "left"' not in kanto_block_04:
        errors.append("Route 25 must connect west to Route 24.")
    if "Route24_InfiniteRegions_EventScript_RivalBulbasaur" not in kanto_block_04 or "Route24_InfiniteRegions_EventScript_RivalCharmander" not in kanto_block_04 or "Route24_InfiniteRegions_EventScript_RivalSquirtle" not in kanto_block_04:
        errors.append("Route 24 must branch to all three starter-dependent rival teams.")
    if "0001-region-state-foundation.patch" not in series:
        errors.append("Beta patch series must retain its regional foundation.")
    return errors

def main() -> int:
    errors = validate()
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("Kanto beta content contract: OK (Pallet Town through Route 25 and the Cerulean rival encounter are patched; engine build and emulator validation remain pending).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
