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
    kanto_block_05 = (root / "patches/beta/0013-bill-sea-cottage-ss-ticket.patch").read_text(encoding="utf-8")
    kanto_block_06 = (root / "patches/beta/0014-kanto-route5-route6-vermilion-blockout.patch").read_text(encoding="utf-8")
    milestone_harness = (root / "tests/region_state_harness.c").read_text(encoding="utf-8")
    errors = []
    listed_patches = [line.strip() for line in series.splitlines() if line.strip() and not line.lstrip().startswith("#")]
    if len(listed_patches) != 14:
        errors.append("Beta patch series must contain exactly fourteen ordered patches.")
    if sum(name.startswith("0012-") for name in listed_patches) != 1:
        errors.append("Beta patch series must contain exactly one canonical 0012 patch.")
    if sum(name.startswith("0014-") for name in listed_patches) != 1 or listed_patches[-1] != "0014-kanto-route5-route6-vermilion-blockout.patch":
        errors.append("Beta patch series must end with exactly one canonical 0014 Kanto Route 5/Route 6/Vermilion patch.")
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
        errors.append("Beta patch series is missing the Nugget Bridge/Route 25/rival patch.")
    if "0013-bill-sea-cottage-ss-ticket.patch" not in series:
        errors.append("Beta patch series is missing the Bill Sea Cottage/S.S. Ticket patch.")
    if "0014-kanto-route5-route6-vermilion-blockout.patch" not in series:
        errors.append("Beta patch series is missing the Route 5/Route 6/Vermilion blockout patch.")
    for token in (
        "MAP_INFINITE_REGIONS_ROUTE24", "MAP_INFINITE_REGIONS_ROUTE25",
        "MAP_INFINITE_REGIONS_BILL_SEA_COTTAGE",
        "LAYOUT_ROUTE24", "LAYOUT_ROUTE25", "LAYOUT_ROUTE25_SEA_COTTAGE",
        "CeruleanCity_InfiniteRegions_EventScript_Rival",
        "Route24_InfiniteRegions_EventScript_Rocket",
        "Route24_InfiniteRegions_EventScript_Ethan",
        "Route24_InfiniteRegions_EventScript_Shane",
        "Route25_InfiniteRegions_EventScript_Franklin",
        "Route25_InfiniteRegions_EventScript_Haley",
        "BillSeaCottage_InfiniteRegions_EventScript_Bill",
        "TRAINER_BLUE_CERULEAN_BULBASAUR",
        "TRAINER_BLUE_CERULEAN_CHARMANDER",
        "TRAINER_BLUE_CERULEAN_SQUIRTLE",
        "TRAINER_ROCKET_NUGGET_BRIDGE",
        "TRAINER_CALE_KANTO_ROUTE24", "TRAINER_ALI_KANTO_ROUTE24",
        "TRAINER_TIMMY_KANTO_ROUTE24", "TRAINER_RELI_KANTO_ROUTE24",
        "TRAINER_ETHAN_KANTO_ROUTE24", "TRAINER_SHANE_KANTO_ROUTE24",
        "TRAINER_FRANKLIN_KANTO_ROUTE25", "TRAINER_JOEY_KANTO_ROUTE25",
        "TRAINER_WAYNE_KANTO_ROUTE25", "TRAINER_DAN_KANTO_ROUTE25",
        "TRAINER_KELSEY_KANTO_ROUTE25", "TRAINER_NOB_KANTO_ROUTE25",
        "TRAINER_FLINT_KANTO_ROUTE25", "TRAINER_CHAD_KANTO_ROUTE25",
        "TRAINER_HALEY_KANTO_ROUTE25",
        "INFINITE_REGIONS_KANTO_EVENT_STARTER_BULBASAUR",
        "INFINITE_REGIONS_KANTO_EVENT_STARTER_CHARMANDER",
        "INFINITE_REGIONS_KANTO_EVENT_STARTER_SQUIRTLE",
        "INFINITE_REGIONS_KANTO_EVENT_NUGGET_BRIDGE_REWARD",
        "INFINITE_REGIONS_KANTO_EVENT_CERULEAN_RIVAL_DEFEATED",
        "Special_InfiniteRegionsKantoStarterBulbasaurChosen",
        "Special_InfiniteRegionsKantoStarterBulbasaurCheck",
        "Special_InfiniteRegionsKantoStarterCharmanderChosen",
        "Special_InfiniteRegionsKantoStarterCharmanderCheck",
        "Special_InfiniteRegionsKantoStarterSquirtleChosen",
        "Special_InfiniteRegionsKantoStarterSquirtleCheck",
        "Special_InfiniteRegionsNuggetBridgeRewardClaimed",
        "Special_InfiniteRegionsNuggetBridgeRewardCheck",
        "Special_InfiniteRegionsNuggetBridgeTrainersCheck",
        "Special_InfiniteRegionsCeruleanRivalDefeated",
        "Special_InfiniteRegionsCeruleanRivalCheck",
        "Special_InfiniteRegionsCascadeBadgeCheck",
        "trainerbattle_no_intro TRAINER_BLUE_CERULEAN_BULBASAUR",
        "trainerbattle_no_intro TRAINER_BLUE_CERULEAN_CHARMANDER",
        "trainerbattle_no_intro TRAINER_BLUE_CERULEAN_SQUIRTLE",
        "trainerbattle_single TRAINER_ROCKET_NUGGET_BRIDGE",
        "checkitemspace ITEM_NUGGET", "giveitem ITEM_NUGGET",
    ):
        if token not in kanto_block_04:
            errors.append(f"Kanto block 4 patch is missing {token}.")
    for token in (
        "INFINITE_REGIONS_KANTO_EVENT_BILL_RESCUED",
        "INFINITE_REGIONS_KANTO_EVENT_SS_TICKET_CLAIMED",
        "Special_InfiniteRegionsBillRescued",
        "Special_InfiniteRegionsBillRescuedCheck",
        "Special_InfiniteRegionsSSTicketClaimed",
        "Special_InfiniteRegionsSSTicketClaimedCheck",
        "BillSeaCottage_InfiniteRegions_EventScript_OfferTicket",
        "BillSeaCottage_InfiniteRegions_EventScript_NoTicketSpace",
        "checkitemspace ITEM_SS_TICKET",
        "giveitem_msg BillSeaCottage_InfiniteRegions_Text_TicketReceived, ITEM_SS_TICKET, 1",
    ):
        if token not in kanto_block_05:
            errors.append(f"Kanto block 5 patch is missing {token}.")
    route_maps = {}
    for path, expected_layout in (
        ("data/maps/Route24_InfiniteRegions/map.json", "LAYOUT_ROUTE24"),
        ("data/maps/Route25_InfiniteRegions/map.json", "LAYOUT_ROUTE25"),
        ("data/maps/BillSeaCottage_InfiniteRegions/map.json", "LAYOUT_ROUTE25_SEA_COTTAGE"),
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
    if (
        "Special_InfiniteRegionsCascadeBadgeCheck" not in kanto_block_04
        or "Special_InfiniteRegionsCeruleanRivalCheck" not in kanto_block_04
        or "Special_InfiniteRegionsCeruleanRivalDefeated" not in kanto_block_04
    ):
        errors.append("The Cerulean rival encounter must be badge-gated and persisted in Kanto regional state.")
    if (
        "Special_InfiniteRegionsKantoStarterBulbasaurCheck" not in kanto_block_04
        or "Special_InfiniteRegionsKantoStarterCharmanderCheck" not in kanto_block_04
        or "Special_InfiniteRegionsKantoStarterSquirtleCheck" not in kanto_block_04
    ):
        errors.append("The Cerulean City rival encounter must branch on the selected Kanto starter.")
    if (
        "Special_InfiniteRegionsNuggetBridgeTrainersCheck" not in kanto_block_04
        or "InfiniteRegions_HasTrainerBeenFought(TRAINER_SHANE_KANTO_ROUTE24)" not in kanto_block_04
    ):
        errors.append("The Nugget Bridge reward must require all six Route 24 trainers.")
    if (
        "Special_InfiniteRegionsNuggetBridgeRewardCheck" not in kanto_block_04
        or "Special_InfiniteRegionsNuggetBridgeRewardClaimed" not in kanto_block_04
    ):
        errors.append("The Nugget Bridge reward must be persisted and claimable only once.")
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
    for token in (
        "MAP_INFINITE_REGIONS_ROUTE5", "MAP_INFINITE_REGIONS_ROUTE6",
        "MAP_INFINITE_REGIONS_VERMILION_CITY",
        "MAP_INFINITE_REGIONS_UNDERGROUND_PATH_NORTH_ENTRANCE",
        "MAP_INFINITE_REGIONS_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL",
        "MAP_INFINITE_REGIONS_UNDERGROUND_PATH_SOUTH_ENTRANCE",
        "LAYOUT_ROUTE5", "LAYOUT_ROUTE6", "LAYOUT_VERMILION_CITY",
        "LAYOUT_UNDERGROUND_PATH_ENTRANCE", "LAYOUT_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL",
        "Route5_InfiniteRegions_MapScripts",
        "Route6_InfiniteRegions_MapScripts",
        "VermilionCity_InfiniteRegions_MapScripts",
        "UndergroundPathNorthEntrance_InfiniteRegions_MapScripts",
        "UndergroundPathNorthSouthTunnel_InfiniteRegions_MapScripts",
        "UndergroundPathSouthEntrance_InfiniteRegions_MapScripts",
    ):
        if token not in kanto_block_06:
            errors.append(f"Kanto block 6 patch is missing {token}.")
    block6_maps = {}
    for path, expected_layout in (
        ("data/maps/Route5_InfiniteRegions/map.json", "LAYOUT_ROUTE5"),
        ("data/maps/Route6_InfiniteRegions/map.json", "LAYOUT_ROUTE6"),
        ("data/maps/VermilionCity_InfiniteRegions/map.json", "LAYOUT_VERMILION_CITY"),
        ("data/maps/UndergroundPathNorthEntrance_InfiniteRegions/map.json", "LAYOUT_UNDERGROUND_PATH_ENTRANCE"),
        ("data/maps/UndergroundPathNorthSouthTunnel_InfiniteRegions/map.json", "LAYOUT_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL"),
        ("data/maps/UndergroundPathSouthEntrance_InfiniteRegions/map.json", "LAYOUT_UNDERGROUND_PATH_ENTRANCE"),
    ):
        raw_map = extract_added_file_from_patch(kanto_block_06, path)
        try:
            map_data = json.loads(raw_map)
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {path}: {exc}.")
            continue
        block6_maps[path] = map_data
        if map_data.get("region") != "REGION_KANTO" or map_data.get("layout") != expected_layout:
            errors.append(f"{path} must use its native Kanto layout.")
        if not map_data.get("name", "").endswith("_InfiniteRegions"):
            errors.append(f"{path} must use the InfiniteRegions map namespace.")
    r5 = block6_maps.get("data/maps/Route5_InfiniteRegions/map.json", {})
    r6 = block6_maps.get("data/maps/Route6_InfiniteRegions/map.json", {})
    vermilion = block6_maps.get("data/maps/VermilionCity_InfiniteRegions/map.json", {})
    north = block6_maps.get("data/maps/UndergroundPathNorthEntrance_InfiniteRegions/map.json", {})
    tunnel = block6_maps.get("data/maps/UndergroundPathNorthSouthTunnel_InfiniteRegions/map.json", {})
    south = block6_maps.get("data/maps/UndergroundPathSouthEntrance_InfiniteRegions/map.json", {})
    if not any(c.get("map") == "MAP_INFINITE_REGIONS_CERULEAN_CITY" and c.get("direction") == "up" for c in r5.get("connections", [])):
        errors.append("Route 5 must connect north to Cerulean City.")
    if not any(c.get("map") == "MAP_INFINITE_REGIONS_VERMILION_CITY" and c.get("direction") == "down" for c in r6.get("connections", [])):
        errors.append("Route 6 must connect south to Vermilion City.")
    if not any(c.get("map") == "MAP_INFINITE_REGIONS_ROUTE6" and c.get("direction") == "up" for c in vermilion.get("connections", [])):
        errors.append("Vermilion City must connect north to Route 6.")
    city_warps = vermilion.get("warp_events", [])
    implemented_city_destinations = {
        "MAP_INFINITE_REGIONS_VERMILION_GYM",
        "MAP_INFINITE_REGIONS_SS_ANNE_1F_CORRIDOR",
        "MAP_INFINITE_REGIONS_VERMILION_POKEMON_CENTER_1F",
        "MAP_INFINITE_REGIONS_VERMILION_MART",
        "MAP_INFINITE_REGIONS_VERMILION_FAN_CLUB",
        "MAP_INFINITE_REGIONS_VERMILION_FISHING_HOUSE",
    }
    if any(w.get("dest_map") not in implemented_city_destinations for w in city_warps):
        errors.append("Vermilion City may expose only the implemented gym, S.S. Anne and city-service interiors.")
    if not any(w.get("dest_map") == "MAP_INFINITE_REGIONS_VERMILION_GYM" for w in city_warps):
        errors.append("Vermilion City must connect to the implemented Vermilion Gym.")
    city_coord_events = vermilion.get("coord_events", [])
    if len(city_warps) != 5:
        errors.append("Vermilion City must expose only the gym and four implemented building entrances as unconditional warps.")
    if any(w.get("dest_map") == "MAP_INFINITE_REGIONS_SS_ANNE_1F_CORRIDOR" for w in city_warps):
        errors.append("S.S. Anne boarding must not bypass the ticket-gated harbor coordinate events.")
    boarding_events = [event for event in city_coord_events if event.get("script") == "VermilionCity_InfiniteRegions_EventScript_BoardSSAnne"]
    if len(boarding_events) != 3 or {(event.get("x"), event.get("y")) for event in boarding_events} != {(22, 33), (23, 33), (24, 33)}:
        errors.append("All three harbor approaches must use the ticket-gated S.S. Anne boarding event.")
    if any(item.get("status") != "implemented" for item in vermilion.get("vermilion_city_buildings", [])):
        errors.append("Every Vermilion city service listed in the contract must be implemented in patch 0014.")
    if not any(w.get("dest_map") == "MAP_INFINITE_REGIONS_UNDERGROUND_PATH_NORTH_ENTRANCE" for w in r5.get("warp_events", [])):
        errors.append("Route 5 must provide access to the northern Underground Path entrance.")
    if not any(w.get("dest_map") == "MAP_INFINITE_REGIONS_UNDERGROUND_PATH_SOUTH_ENTRANCE" for w in r6.get("warp_events", [])):
        errors.append("Route 6 must provide access to the southern Underground Path entrance.")
    if not any(w.get("dest_map") == "MAP_INFINITE_REGIONS_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL" for w in north.get("warp_events", [])):
        errors.append("The northern Underground Path entrance must connect to the tunnel.")
    if not any(w.get("dest_map") == "MAP_INFINITE_REGIONS_UNDERGROUND_PATH_NORTH_ENTRANCE" for w in tunnel.get("warp_events", [])) or not any(w.get("dest_map") == "MAP_INFINITE_REGIONS_UNDERGROUND_PATH_SOUTH_ENTRANCE" for w in tunnel.get("warp_events", [])):
        errors.append("The Underground Path tunnel must connect both entrances.")
    if not any(w.get("dest_map") == "MAP_INFINITE_REGIONS_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL" for w in south.get("warp_events", [])):
        errors.append("The southern Underground Path entrance must connect to the tunnel.")
    if "MAP_INFINITE_REGIONS_ROUTE5" not in kanto_block_06 or '"direction": "down"' not in kanto_block_06:
        errors.append("Cerulean City must connect south to Route 5.")
    vermilion_path = root / "data/regions/kanto/vermilion-ss-anne-block.json"
    try:
        vermilion = json.loads(vermilion_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"Vermilion/S.S. Anne content contract is missing or invalid: {exc}.")
        vermilion = {}
    required_maps = {
        "MAP_INFINITE_REGIONS_ROUTE5",
        "MAP_INFINITE_REGIONS_UNDERGROUND_PATH_NORTH_ENTRANCE",
        "MAP_INFINITE_REGIONS_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL",
        "MAP_INFINITE_REGIONS_UNDERGROUND_PATH_SOUTH_ENTRANCE",
        "MAP_INFINITE_REGIONS_ROUTE6",
        "MAP_INFINITE_REGIONS_VERMILION_CITY",
        "MAP_INFINITE_REGIONS_VERMILION_GYM",
        "MAP_INFINITE_REGIONS_SS_ANNE_1F_CORRIDOR",
        "MAP_INFINITE_REGIONS_SS_ANNE_2F_CORRIDOR",
        "MAP_INFINITE_REGIONS_SS_ANNE_B1F_CORRIDOR",
        "MAP_INFINITE_REGIONS_SS_ANNE_DECK",
        "MAP_INFINITE_REGIONS_SS_ANNE_CAPTAINS_OFFICE",
        "MAP_INFINITE_REGIONS_SS_ANNE_KITCHEN",
        "MAP_INFINITE_REGIONS_VERMILION_POKEMON_CENTER_1F",
        "MAP_INFINITE_REGIONS_VERMILION_MART",
        "MAP_INFINITE_REGIONS_VERMILION_FAN_CLUB",
        "MAP_INFINITE_REGIONS_VERMILION_FISHING_HOUSE",
    }
    actual_maps = {item.get("id") for item in vermilion.get("maps", [])}
    if actual_maps != required_maps:
        errors.append("Vermilion contract must list all seventeen implemented Kanto maps through the S.S. Anne and city services.")
    planned_layouts = {item.get("id"): item.get("layout") for item in vermilion.get("planned_maps", [])}
    expected_planned = {}
    if planned_layouts != expected_planned:
        errors.append("Vermilion planned maps must use the exact native FRLG layouts.")
    if vermilion.get("status") != "kanto_vermilion_content_implemented_validation_pending":
        errors.append("Vermilion contract status must report content implementation with build and emulator validation still pending.")
    trainer_ids = [item.get("id") for item in vermilion.get("trainers", [])]
    if len(trainer_ids) != len(set(trainer_ids)) or any(not item for item in trainer_ids):
        errors.append("Vermilion/S.S. Anne trainer IDs must be present and unique.")
    expected_route6 = {
        "TRAINER_KEIGO_KANTO_ROUTE6", "TRAINER_RICKY_KANTO_ROUTE6",
        "TRAINER_NANCY_KANTO_ROUTE6", "TRAINER_ELIJAH_KANTO_ROUTE6",
        "TRAINER_ISABELLE_KANTO_ROUTE6", "TRAINER_JEFF_KANTO_ROUTE6",
    }
    actual_route6 = {item.get("id") for item in vermilion.get("trainers", []) if item.get("id", "").endswith("_ROUTE6")}
    if actual_route6 != expected_route6:
        errors.append("Route 6 contract trainer IDs must match the six trainer IDs implemented in patch 0014.")
    route6_parties = {item.get("id"): item.get("party") for item in vermilion.get("trainers", []) if item.get("id") in expected_route6}
    expected_parties = {
        "TRAINER_KEIGO_KANTO_ROUTE6": ["Weedle Lv. 16", "Caterpie Lv. 16", "Weedle Lv. 16"],
        "TRAINER_RICKY_KANTO_ROUTE6": ["Squirtle Lv. 20"],
        "TRAINER_NANCY_KANTO_ROUTE6": ["Oddish Lv. 18", "Pidgey Lv. 18"],
        "TRAINER_ELIJAH_KANTO_ROUTE6": ["Weedle Lv. 18", "Kakuna Lv. 18", "Venonat Lv. 18"],
        "TRAINER_ISABELLE_KANTO_ROUTE6": ["Pidgey Lv. 18", "Nidoran F Lv. 18"],
        "TRAINER_JEFF_KANTO_ROUTE6": ["Spearow Lv. 16", "Raticate Lv. 16"],
    }
    if route6_parties != expected_parties:
        errors.append("Route 6 contract parties must match src/data/trainers.party in patch 0014.")
    expected_gym_ids = {"TRAINER_BAILY_KANTO_GYM", "TRAINER_DWAYNE_KANTO_GYM", "TRAINER_TUCKER_KANTO_GYM", "TRAINER_LT_SURGE_KANTO_GYM"}
    if not expected_gym_ids.issubset(set(trainer_ids)):
        errors.append("Vermilion Gym contract must include its three trainers and Lt. Surge.")
    gym_map_text = extract_added_file_from_patch(kanto_block_06, "data/maps/VermilionGym_InfiniteRegions/map.json")
    if not gym_map_text:
        errors.append("Patch 0014 must add the Vermilion Gym map.")
    else:
        try:
            gym_map = json.loads(gym_map_text)
            if gym_map.get("id") != "MAP_INFINITE_REGIONS_VERMILION_GYM" or gym_map.get("layout") != "LAYOUT_VERMILION_CITY_GYM":
                errors.append("Vermilion Gym must use its native FRLG gym layout and regional map ID.")
        except json.JSONDecodeError:
            errors.append("Vermilion Gym map JSON is invalid.")
    for token in ("Special_InfiniteRegionsThunderBadgeEarned", "Special_InfiniteRegionsThunderBadgeCheck", "Special_InfiniteRegionsThunderGymSwitchOne", "Special_InfiniteRegionsThunderGymDoorUnlocked", "TRAINER_BAILY_KANTO_GYM", "TRAINER_DWAYNE_KANTO_GYM", "TRAINER_TUCKER_KANTO_GYM", "INFINITE_REGIONS_SAVE_VERSION 3", "infiniteRegionsEventFlagsExtended[8][7]"):
        if token not in kanto_block_06:
            errors.append(f"Vermilion Gym patch is missing {token}.")
    rival_variants = {"TRAINER_BLUE_SS_ANNE_BULBASAUR", "TRAINER_BLUE_SS_ANNE_CHARMANDER", "TRAINER_BLUE_SS_ANNE_SQUIRTLE"}
    if not rival_variants.issubset(set(trainer_ids)):
        errors.append("S.S. Anne rival encounter must define all three Kanto starter variants.")
    if not {"INFINITE_REGIONS_KANTO_EVENT_HM01_CUT_OBTAINED", "INFINITE_REGIONS_KANTO_EVENT_THUNDER_BADGE"}.issubset(set(vermilion.get("regional_event_flags", []))):
        errors.append("HM01 Cut and Thunder Badge must have independent Kanto regional event flags.")
    cut_policy = vermilion.get("hm01_cut_policy", {})
    if cut_policy.get("requires_teaching_move_to_party") is not False or cut_policy.get("requires_badge") is not False or cut_policy.get("move_deleter_required") is not False:
        errors.append("HM01 Cut field access must not require teaching the move, a badge, or the Move Deleter.")
    if cut_policy.get("hm_move_can_be_forgotten_in_move_management_menu") is not True:
        errors.append("HM moves must remain forgettable through the Pokémon move-management menu.")
    for token in ("Special_InfiniteRegionsHM01CutCheck", "FIELD_MOVE_CUT", "kantoCutUnlocked", "Special_InfiniteRegionsHM01CutObtained", "P_CAN_FORGET_HIDDEN_MOVE         TRUE"):
        if token not in kanto_block_06:
            errors.append(f"HM01 Cut field integration is missing {token}.")
    for token in ("SSAnne1FCorridor_InfiniteRegions_EventScript_BoardingGate", "Special_InfiniteRegionsSSAnneDepartedCheck", "Special_InfiniteRegionsSSAnneRivalDefeated", "TRAINER_BLUE_SS_ANNE_BULBASAUR", "TRAINER_BLUE_SS_ANNE_CHARMANDER", "TRAINER_BLUE_SS_ANNE_SQUIRTLE", "Special_InfiniteRegionsSSAnneCaptainHelped", "Special_InfiniteRegionsSSAnneRivalDefeatedCheck", "ITEM_HM01", "removeitem ITEM_SS_TICKET, 1"):
        if token not in kanto_block_06:
            errors.append(f"S.S. Anne integration is missing {token}.")
    for token in ("pokemart VermilionMart_InfiniteRegions_Items", "Special_InfiniteRegionsFanClubVoucherClaimed", "ITEM_BIKE_VOUCHER", "Special_InfiniteRegionsOldRodClaimed", "ITEM_OLD_ROD", "EventScript_PkmnCenterNurse_Frlg"):
        if token not in kanto_block_06:
            errors.append(f"Vermilion city services are missing {token}.")
    for token in ("Step onto the pier to board.$", "The S.S. ANNE has departed.", "Special_InfiniteRegionsSSAnneDepartedCheck", "removeitem ITEM_SS_TICKET, 1", "Special_InfiniteRegionsSSAnneBoarded", "warp MAP_INFINITE_REGIONS_SS_ANNE_1F_CORRIDOR, 19, 2"):
        if token not in kanto_block_06:
            errors.append(f"S.S. Anne harbor messaging is missing {token}.")
    if not vermilion.get("ship_progression", {}).get("captain_requires_rival_defeated"):
        errors.append("S.S. Anne captain progression must require the rival encounter first.")
    if '"dest_map": "MAP_INFINITE_REGIONS_PALLET_TOWN_LAB"' not in kanto_block_06:
        errors.append("Pallet Town must connect to the implemented Oak Lab map.")
    required_kanto_events = {
        "INFINITE_REGIONS_KANTO_EVENT_STARTER_CHOSEN",
        "INFINITE_REGIONS_KANTO_EVENT_PEWTER_BADGE",
        "INFINITE_REGIONS_KANTO_EVENT_MUSEUM_REWARD",
        "INFINITE_REGIONS_KANTO_EVENT_VIRIDIAN_FOREST_SIDE_EVENT",
        "INFINITE_REGIONS_KANTO_EVENT_CASCADE_BADGE",
        "INFINITE_REGIONS_KANTO_EVENT_CERULEAN_TM_REWARD",
        "INFINITE_REGIONS_KANTO_EVENT_MT_MOON_RESEARCH",
        "INFINITE_REGIONS_KANTO_EVENT_STARTER_BULBASAUR",
        "INFINITE_REGIONS_KANTO_EVENT_STARTER_CHARMANDER",
        "INFINITE_REGIONS_KANTO_EVENT_STARTER_SQUIRTLE",
        "INFINITE_REGIONS_KANTO_EVENT_NUGGET_BRIDGE_REWARD",
        "INFINITE_REGIONS_KANTO_EVENT_CERULEAN_RIVAL_DEFEATED",
        "INFINITE_REGIONS_KANTO_EVENT_BILL_RESCUED",
        "INFINITE_REGIONS_KANTO_EVENT_SS_TICKET_CLAIMED",
        "INFINITE_REGIONS_KANTO_EVENT_THUNDER_GYM_SWITCH_ONE",
        "INFINITE_REGIONS_KANTO_EVENT_THUNDER_GYM_DOOR_UNLOCKED",
        "INFINITE_REGIONS_KANTO_EVENT_THUNDER_BADGE",
        "INFINITE_REGIONS_KANTO_EVENT_THUNDER_TM_CLAIMED",
        "INFINITE_REGIONS_KANTO_EVENT_HM01_CUT_OBTAINED",
        "INFINITE_REGIONS_KANTO_EVENT_SS_ANNE_RIVAL_DEFEATED",
        "INFINITE_REGIONS_KANTO_EVENT_SS_ANNE_CAPTAIN_HELPED",
        "INFINITE_REGIONS_KANTO_EVENT_SS_ANNE_BOARDED",
        "INFINITE_REGIONS_KANTO_EVENT_FAN_CLUB_VOUCHER",
        "INFINITE_REGIONS_KANTO_EVENT_OLD_ROD",
    }
    regional_events = vermilion.get("regional_event_flags", [])
    if not required_kanto_events.issubset(set(regional_events)):
        errors.append("Regional Kanto event flag contract must list every implemented event-state bit.")
    if len(regional_events) > 64:
        errors.append("Regional Kanto event flag contract exceeds the 64-bit per-region event capacity.")
    if not vermilion.get("validation_gates"):
        errors.append("Vermilion/S.S. Anne contract must define build and emulator validation gates.")
    if "0001-region-state-foundation.patch" not in series:
        errors.append("Beta patch series must retain its regional foundation.")
    return errors

def main() -> int:
    errors = validate()
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("Kanto beta content contract: OK (Pallet Town through Vermilion city services, gym, S.S. Anne, rival, captain and HM01 field integration are patched; engine build and emulator validation remain pending).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
