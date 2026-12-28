import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from validate_kanto_beta_content import validate

class KantoBetaContentTests(unittest.TestCase):
    def test_first_kanto_beta_contract_is_complete(self):
        self.assertEqual(validate(), [])

    def test_route3_mt_moon_and_cerulean_block_is_present(self):
        patch = (Path(__file__).resolve().parents[1] / "patches/beta/0011-kanto-route3-mt-moon-cerulean-blockout.patch").read_text(encoding="utf-8")
        for token in ("TRAINER_COLTON_KANTO_ROUTE3", "TRAINER_MARCOS_MT_MOON", "TRAINER_MISTY_KANTO_GYM", "MAP_INFINITE_REGIONS_ROUTE3", "MAP_INFINITE_REGIONS_MT_MOON_1F", "MAP_INFINITE_REGIONS_CERULEAN_GYM", "Special_InfiniteRegionsCeruleanTmClaimed", "Special_InfiniteRegionsMtMoonResearchCompleted"):
            self.assertIn(token, patch)



    def test_nugget_bridge_route25_and_bill_cottage_block_is_present(self):
        patch = (Path(__file__).resolve().parents[1] / "patches/beta/0012-kanto-nugget-bridge-route24-route25-rival.patch").read_text(encoding="utf-8")
        for token in (
            "MAP_INFINITE_REGIONS_ROUTE24", "MAP_INFINITE_REGIONS_ROUTE25",
            "MAP_INFINITE_REGIONS_BILL_SEA_COTTAGE",
            "TRAINER_BLUE_CERULEAN_BULBASAUR",
            "TRAINER_BLUE_CERULEAN_CHARMANDER",
            "TRAINER_BLUE_CERULEAN_SQUIRTLE",
            "TRAINER_ROCKET_NUGGET_BRIDGE",
            "Special_InfiniteRegionsNuggetBridgeRewardClaimed",
            "Special_InfiniteRegionsNuggetBridgeTrainersCheck",
            "InfiniteRegions_HasTrainerBeenFought(TRAINER_SHANE_KANTO_ROUTE24)",
            "Special_InfiniteRegionsCascadeBadgeCheck",
            "Special_InfiniteRegionsCeruleanRivalDefeated",
            "CeruleanCity_InfiniteRegions_EventScript_Rival",
            "checkitemspace ITEM_NUGGET", "giveitem ITEM_NUGGET",
            "BillSeaCottage_InfiniteRegions_EventScript_Bill",
        ):
            self.assertIn(token, patch)
        from validate_kanto_beta_content import extract_added_file_from_patch
        for path in (
            "data/maps/Route24_InfiniteRegions/map.json",
            "data/maps/Route25_InfiniteRegions/map.json",
            "data/maps/BillSeaCottage_InfiniteRegions/map.json",
        ):
            raw = extract_added_file_from_patch(patch, path)
            self.assertTrue(raw.startswith("{"))
            self.assertEqual(__import__("json").loads(raw)["region"], "REGION_KANTO")

    def test_bill_sea_cottage_rescue_and_ticket_reward_are_present(self):
        patch = (Path(__file__).resolve().parents[1] / "patches/beta/0013-bill-sea-cottage-ss-ticket.patch").read_text(encoding="utf-8")
        for token in ("INFINITE_REGIONS_KANTO_EVENT_BILL_RESCUED", "INFINITE_REGIONS_KANTO_EVENT_SS_TICKET_CLAIMED", "Special_InfiniteRegionsBillRescued", "Special_InfiniteRegionsSSTicketClaimed", "checkitemspace ITEM_SS_TICKET", "giveitem_msg BillSeaCottage_InfiniteRegions_Text_TicketReceived, ITEM_SS_TICKET, 1", "BillSeaCottage_InfiniteRegions_EventScript_NoTicketSpace"):
            self.assertIn(token, patch)

    def test_route5_route6_underground_path_and_vermilion_block_is_present(self):
        patch = (Path(__file__).resolve().parents[1] / "patches/beta/0014-kanto-route5-route6-vermilion-blockout.patch").read_text(encoding="utf-8")
        from validate_kanto_beta_content import extract_added_file_from_patch
        expected = {
            "data/maps/Route5_InfiniteRegions/map.json": "LAYOUT_ROUTE5",
            "data/maps/Route6_InfiniteRegions/map.json": "LAYOUT_ROUTE6",
            "data/maps/VermilionCity_InfiniteRegions/map.json": "LAYOUT_VERMILION_CITY",
            "data/maps/UndergroundPathNorthEntrance_InfiniteRegions/map.json": "LAYOUT_UNDERGROUND_PATH_ENTRANCE",
            "data/maps/UndergroundPathNorthSouthTunnel_InfiniteRegions/map.json": "LAYOUT_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL",
            "data/maps/UndergroundPathSouthEntrance_InfiniteRegions/map.json": "LAYOUT_UNDERGROUND_PATH_ENTRANCE",
        }
        for path, layout in expected.items():
            raw = extract_added_file_from_patch(patch, path)
            self.assertTrue(raw.startswith("{"))
            data = __import__("json").loads(raw)
            self.assertEqual(data["region"], "REGION_KANTO")
            self.assertEqual(data["layout"], layout)
            if path == "data/maps/VermilionCity_InfiniteRegions/map.json":
                self.assertEqual(data["warp_events"][0]["dest_map"], "MAP_INFINITE_REGIONS_VERMILION_GYM")
                self.assertEqual(len(data["coord_events"]), 3)
                self.assertTrue(all(event["script"] == "VermilionCity_InfiniteRegions_EventScript_BoardSSAnne" for event in data["coord_events"]))
        for token in (
            "MAP_INFINITE_REGIONS_ROUTE5", "MAP_INFINITE_REGIONS_ROUTE6",
            "MAP_INFINITE_REGIONS_VERMILION_CITY",
            "MAP_INFINITE_REGIONS_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL",
        ):
            self.assertIn(token, patch)

    def test_vermilion_route6_gym_ss_anne_and_cut_contract(self):
        import json
        path = Path(__file__).resolve().parents[1] / "data/regions/kanto/vermilion-ss-anne-block.json"
        contract = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(len(contract["maps"]), 17)
        self.assertEqual(len(contract["planned_maps"]), 0)
        route6 = {item["id"] for item in contract["trainers"] if item["id"].endswith("_ROUTE6")}
        self.assertEqual(route6, {"TRAINER_KEIGO_KANTO_ROUTE6", "TRAINER_RICKY_KANTO_ROUTE6", "TRAINER_NANCY_KANTO_ROUTE6", "TRAINER_ELIJAH_KANTO_ROUTE6", "TRAINER_ISABELLE_KANTO_ROUTE6", "TRAINER_JEFF_KANTO_ROUTE6"})
        self.assertIn("TRAINER_LT_SURGE_KANTO_GYM", {item["id"] for item in contract["trainers"]})
        self.assertTrue({"TRAINER_BLUE_SS_ANNE_BULBASAUR", "TRAINER_BLUE_SS_ANNE_CHARMANDER", "TRAINER_BLUE_SS_ANNE_SQUIRTLE"}.issubset({item["id"] for item in contract["trainers"]}))
        self.assertTrue({"INFINITE_REGIONS_KANTO_EVENT_THUNDER_BADGE", "INFINITE_REGIONS_KANTO_EVENT_THUNDER_GYM_SWITCH_ONE", "INFINITE_REGIONS_KANTO_EVENT_THUNDER_GYM_DOOR_UNLOCKED", "INFINITE_REGIONS_KANTO_EVENT_THUNDER_TM_CLAIMED"}.issubset(set(contract["regional_event_flags"])))
        self.assertFalse(contract["hm01_cut_policy"]["requires_teaching_move_to_party"])
        self.assertFalse(contract["hm01_cut_policy"]["requires_badge"])
        self.assertTrue(contract["hm01_cut_policy"]["hm_move_can_be_forgotten_in_move_management_menu"])
        self.assertIn("INFINITE_REGIONS_KANTO_EVENT_HM01_CUT_OBTAINED", contract["regional_event_flags"])
        self.assertIn("INFINITE_REGIONS_KANTO_EVENT_THUNDER_BADGE", contract["regional_event_flags"])

    def test_underground_path_warp_indices_are_reciprocal(self):
        patch = (Path(__file__).resolve().parents[1] / "patches/beta/0014-kanto-route5-route6-vermilion-blockout.patch").read_text(encoding="utf-8")
        from validate_kanto_beta_content import extract_added_file_from_patch
        import json
        names = (
            "Route5_InfiniteRegions",
            "Route6_InfiniteRegions",
            "UndergroundPathNorthEntrance_InfiniteRegions",
            "UndergroundPathNorthSouthTunnel_InfiniteRegions",
            "UndergroundPathSouthEntrance_InfiniteRegions",
        )
        maps = {
            name: json.loads(extract_added_file_from_patch(patch, f"data/maps/{name}/map.json"))
            for name in names
        }
        self.assertEqual(len(maps["Route5_InfiniteRegions"]["warp_events"]), 1)
        self.assertEqual(maps["Route5_InfiniteRegions"]["warp_events"][0]["dest_warp_id"], "1")
        north = maps["UndergroundPathNorthEntrance_InfiniteRegions"]["warp_events"]
        self.assertEqual(len(north), 4)
        self.assertTrue(all(w["dest_map"] == "MAP_INFINITE_REGIONS_ROUTE5" and w["dest_warp_id"] == "0" for w in north[:3]))
        self.assertEqual((north[3]["dest_map"], north[3]["dest_warp_id"]), ("MAP_INFINITE_REGIONS_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL", "0"))
        tunnel = maps["UndergroundPathNorthSouthTunnel_InfiniteRegions"]["warp_events"]
        self.assertEqual((tunnel[0]["dest_map"], tunnel[0]["dest_warp_id"]), ("MAP_INFINITE_REGIONS_UNDERGROUND_PATH_NORTH_ENTRANCE", "3"))
        self.assertEqual((tunnel[1]["dest_map"], tunnel[1]["dest_warp_id"]), ("MAP_INFINITE_REGIONS_UNDERGROUND_PATH_SOUTH_ENTRANCE", "3"))
        south = maps["UndergroundPathSouthEntrance_InfiniteRegions"]["warp_events"]
        self.assertEqual(len(south), 4)
        self.assertTrue(all(w["dest_map"] == "MAP_INFINITE_REGIONS_ROUTE6" and w["dest_warp_id"] == "0" for w in south[:3]))
        self.assertEqual((south[3]["dest_map"], south[3]["dest_warp_id"]), ("MAP_INFINITE_REGIONS_UNDERGROUND_PATH_NORTH_SOUTH_TUNNEL", "1"))
        route6 = maps["Route6_InfiniteRegions"]["warp_events"]
        self.assertEqual((route6[0]["dest_map"], route6[0]["dest_warp_id"]), ("MAP_INFINITE_REGIONS_UNDERGROUND_PATH_SOUTH_ENTRANCE", "1"))

    def test_extended_trainer_flags_preserve_emerald_system_flag_offsets(self):
        patch = (Path(__file__).resolve().parents[1] / "patches/beta/0010-extended-trainer-defeat-flags.patch").read_text(encoding="utf-8")
        self.assertIn("TRAINER_FLAGS_START + TRAINER_FLAGS_LEGACY_COUNT - 1", patch)
        self.assertIn("MAX_TRAINERS_COUNT_EMERALD (TRAINER_FLAGS_LEGACY_COUNT + TRAINER_FLAGS_EXTENDED_COUNT)", patch)
        added_lines = "\n".join(line[1:] for line in patch.splitlines() if line.startswith("+") and not line.startswith("+++"))
        self.assertNotIn("TRAINER_FLAGS_START + MAX_TRAINERS_COUNT - 1", added_lines)
        self.assertIn("#define TRAINERS_COUNT_EMERALD     2048", added_lines)
        self.assertIn("#define MAX_TRAINERS_COUNT_EMERALD (TRAINER_FLAGS_LEGACY_COUNT + TRAINER_FLAGS_EXTENDED_COUNT)", added_lines)

if __name__ == "__main__":
    unittest.main()

    def test_vermilion_gym_engine_patch_is_complete_for_this_increment(self):
        patch = (Path(__file__).resolve().parents[1] / "patches/beta/0014-kanto-route5-route6-vermilion-blockout.patch").read_text(encoding="utf-8")
        from validate_kanto_beta_content import extract_added_file_from_patch
        gym_map = __import__("json").loads(extract_added_file_from_patch(patch, "data/maps/VermilionGym_InfiniteRegions/map.json"))
        self.assertEqual(gym_map["id"], "MAP_INFINITE_REGIONS_VERMILION_GYM")
        self.assertEqual(gym_map["layout"], "LAYOUT_VERMILION_CITY_GYM")
        self.assertEqual(len(gym_map["warp_events"]), 3)
        city_map = __import__("json").loads(extract_added_file_from_patch(patch, "data/maps/VermilionCity_InfiniteRegions/map.json"))
        self.assertEqual(city_map["warp_events"][0]["dest_map"], "MAP_INFINITE_REGIONS_VERMILION_GYM")
        self.assertEqual(gym_map["warp_events"][0]["dest_map"], "MAP_INFINITE_REGIONS_VERMILION_CITY")
        for token in (
            "TRAINER_BAILY_KANTO_GYM", "TRAINER_DWAYNE_KANTO_GYM",
            "TRAINER_TUCKER_KANTO_GYM", "TRAINER_LT_SURGE_KANTO_GYM",
            "Special_InfiniteRegionsThunderBadgeEarned",
            "Special_InfiniteRegionsThunderGymDoorUnlocked",
            "infiniteRegionsEventFlagsExtended[8][7]",
            "INFINITE_REGIONS_SAVE_VERSION 3",
        ):
            self.assertIn(token, patch)

    def test_kanto_cut_is_unlocked_by_hm01_and_not_by_a_badge_or_party_move(self):
        patch = (Path(__file__).resolve().parents[1] / "patches/beta/0014-kanto-route5-route6-vermilion-blockout.patch").read_text(encoding="utf-8")
        self.assertIn("Special_InfiniteRegionsHM01CutCheck", patch)
        self.assertIn("InfiniteRegions_GetCurrentRegion() == INFINITE_REGIONS_REGION_KANTO", patch)
        self.assertIn("kantoCutUnlocked", patch)
        self.assertIn("FIELD_MOVE_CUT + MENU_FIELD_MOVES", patch)
        self.assertIn("sPartyMenuInternal->numActions < 5", patch)
        self.assertIn("INFINITE_REGIONS_KANTO_EVENT_HM01_CUT_OBTAINED", patch)
        self.assertIn("P_CAN_FORGET_HIDDEN_MOVE         TRUE", patch)

    def test_patch_0014_unified_diff_hunk_counts_are_consistent(self):
        import re
        patch = (Path(__file__).resolve().parents[1] / "patches/beta/0014-kanto-route5-route6-vermilion-blockout.patch").read_text(encoding="utf-8")
        lines = patch.splitlines()
        for index, line in enumerate(lines):
            match = re.match(r"^@@ -(\\d+)(?:,(\\d+))? \\+(\\d+)(?:,(\\d+))? @@", line)
            if match is None:
                continue
            old_count = 0
            new_count = 0
            for changed in lines[index + 1:]:
                if changed.startswith("@@ ") or changed.startswith("diff --git "):
                    break
                if changed.startswith(" ") or changed.startswith("-"):
                    old_count += 1
                if changed.startswith(" ") or changed.startswith("+"):
                    new_count += 1
            self.assertEqual(old_count, int(match.group(2) or 1), line)
            self.assertEqual(new_count, int(match.group(4) or 1), line)

    def test_ss_anne_ship_story_maps_trainers_and_boarding_contract(self):
        import json
        patch = (Path(__file__).resolve().parents[1] / "patches/beta/0014-kanto-route5-route6-vermilion-blockout.patch").read_text(encoding="utf-8")
        from validate_kanto_beta_content import extract_added_file_from_patch
        expected = {
            "data/maps/SSAnne1FCorridor_InfiniteRegions/map.json": ("MAP_INFINITE_REGIONS_SS_ANNE_1F_CORRIDOR", "LAYOUT_SSANNE_1F_CORRIDOR"),
            "data/maps/SSAnne2FCorridor_InfiniteRegions/map.json": ("MAP_INFINITE_REGIONS_SS_ANNE_2F_CORRIDOR", "LAYOUT_SSANNE_2F_CORRIDOR"),
            "data/maps/SSAnneB1FCorridor_InfiniteRegions/map.json": ("MAP_INFINITE_REGIONS_SS_ANNE_B1F_CORRIDOR", "LAYOUT_SSANNE_B1F_CORRIDOR"),
            "data/maps/SSAnneDeck_InfiniteRegions/map.json": ("MAP_INFINITE_REGIONS_SS_ANNE_DECK", "LAYOUT_SSANNE_DECK"),
            "data/maps/SSAnneCaptainsOffice_InfiniteRegions/map.json": ("MAP_INFINITE_REGIONS_SS_ANNE_CAPTAINS_OFFICE", "LAYOUT_SSANNE_CAPTAINS_OFFICE"),
            "data/maps/SSAnneKitchen_InfiniteRegions/map.json": ("MAP_INFINITE_REGIONS_SS_ANNE_KITCHEN", "LAYOUT_SSANNE_KITCHEN"),
        }
        for path, (map_id, layout) in expected.items():
            data = json.loads(extract_added_file_from_patch(patch, path))
            self.assertEqual((data["id"], data["layout"]), (map_id, layout))
            if map_id == "MAP_INFINITE_REGIONS_SS_ANNE_2F_CORRIDOR":
                self.assertEqual(data["coord_events"], [])
        for trainer_id in (
            "TRAINER_SAILOR_DYLAN_SS_ANNE", "TRAINER_SAILOR_HARRY_SS_ANNE",
            "TRAINER_GENTLEMAN_THOMAS_SS_ANNE", "TRAINER_GENTLEMAN_ARTHUR_SS_ANNE",
            "TRAINER_LADY_JULIA_SS_ANNE", "TRAINER_FISHERMAN_DALE_SS_ANNE",
            "TRAINER_SAILOR_EDWARD_SS_ANNE", "TRAINER_GENTLEMAN_BROOKS_SS_ANNE",
            "TRAINER_BLUE_SS_ANNE_BULBASAUR", "TRAINER_BLUE_SS_ANNE_CHARMANDER",
            "TRAINER_BLUE_SS_ANNE_SQUIRTLE",
        ):
            self.assertIn("=== " + trainer_id + " ===", patch)
        self.assertIn("removeitem ITEM_SS_TICKET, 1", patch)
        self.assertIn("Special_InfiniteRegionsSSAnneDepartedCheck", patch)
        self.assertIn("Special_InfiniteRegionsSSAnneRivalDefeated", patch)
        self.assertIn("Special_InfiniteRegionsSSAnneCaptainHelped", patch)

    def test_vermilion_city_services_maps_and_retry_safe_rewards(self):
        import json
        patch = (Path(__file__).resolve().parents[1] / "patches/beta/0014-kanto-route5-route6-vermilion-blockout.patch").read_text(encoding="utf-8")
        from validate_kanto_beta_content import extract_added_file_from_patch
        expected = {
            "data/maps/VermilionPokemonCenter_InfiniteRegions/map.json": ("MAP_INFINITE_REGIONS_VERMILION_POKEMON_CENTER_1F", "LAYOUT_POKEMON_CENTER_1F_FRLG"),
            "data/maps/VermilionMart_InfiniteRegions/map.json": ("MAP_INFINITE_REGIONS_VERMILION_MART", "LAYOUT_MART_FRLG"),
            "data/maps/VermilionFanClub_InfiniteRegions/map.json": ("MAP_INFINITE_REGIONS_VERMILION_FAN_CLUB", "LAYOUT_VERMILION_CITY_POKEMON_FAN_CLUB"),
            "data/maps/VermilionFishingHouse_InfiniteRegions/map.json": ("MAP_INFINITE_REGIONS_VERMILION_FISHING_HOUSE", "LAYOUT_HOUSE1_FRLG"),
        }
        for path, expected_identity in expected.items():
            data = json.loads(extract_added_file_from_patch(patch, path))
            self.assertEqual((data["id"], data["layout"]), expected_identity)
        for token in (
            "Special_InfiniteRegionsFanClubVoucherClaimed",
            "Special_InfiniteRegionsFanClubVoucherCheck",
            "Special_InfiniteRegionsOldRodClaimed",
            "Special_InfiniteRegionsOldRodClaimedCheck",
            "checkitemspace ITEM_BIKE_VOUCHER",
            "checkitemspace ITEM_OLD_ROD",
            "ITEM_BIKE_VOUCHER",
            "ITEM_OLD_ROD",
            "pokemart VermilionMart_InfiniteRegions_Items",
            "EventScript_PkmnCenterNurse_Frlg",
        ):
            self.assertIn(token, patch)

    def test_harbor_sign_matches_the_implemented_ship_boarding_state(self):
        patch = (Path(__file__).resolve().parents[1] / "patches/beta/0014-kanto-route5-route6-vermilion-blockout.patch").read_text(encoding="utf-8")
        self.assertIn("Special_InfiniteRegionsSSAnneDepartedCheck", patch)
        self.assertIn("Step onto the pier to board.$", patch)
        self.assertIn("The S.S. ANNE has departed.", patch)
        self.assertNotIn("Boarding will open in a later story chapter.", patch)

    def test_pallet_town_has_a_reciprocal_oak_lab_entry(self):
        patch = (Path(__file__).resolve().parents[1] / "patches/beta/0014-kanto-route5-route6-vermilion-blockout.patch").read_text(encoding="utf-8")
        self.assertIn('"dest_map": "MAP_INFINITE_REGIONS_PALLET_TOWN_LAB"', patch)
        self.assertIn('"x": 16,\n+      "y": 13', patch)

    def test_ss_anne_captain_requires_rival_encounter(self):
        patch = (Path(__file__).resolve().parents[1] / "patches/beta/0014-kanto-route5-route6-vermilion-blockout.patch").read_text(encoding="utf-8")
        self.assertIn("Special_InfiniteRegionsSSAnneRivalDefeatedCheck", patch)
        self.assertIn("A trainer is still aboard.", patch)

    def test_contract_requires_rival_before_captain(self):
        contract = json.loads((Path(__file__).resolve().parents[1] / "data/regions/kanto/vermilion-ss-anne-block.json").read_text(encoding="utf-8"))
        self.assertTrue(contract["ship_progression"]["captain_requires_rival_defeated"])
        rival = next(item for item in contract["story_events"] if item["id"] == "IR_KANTO_VERMILION_RIVAL_SS_ANNE")
        self.assertEqual(rival["trigger"], "reach_upper_corridor")

    def test_ss_anne_boarding_requires_and_consumes_ticket_only_on_success(self):
        patch = (Path(__file__).resolve().parents[1] / "patches/beta/0014-kanto-route5-route6-vermilion-blockout.patch").read_text(encoding="utf-8")
        self.assertIn("VermilionCity_InfiniteRegions_EventScript_BoardSSAnne::", patch)
        self.assertIn("checkitem ITEM_SS_TICKET", patch)
        self.assertIn("removeitem ITEM_SS_TICKET, 1", patch)
        self.assertIn("Special_InfiniteRegionsSSAnneBoarded", patch)
        self.assertIn("warp MAP_INFINITE_REGIONS_SS_ANNE_1F_CORRIDOR, 19, 2", patch)
        self.assertIn('"x": 24,\n+      "y": 33', patch)
