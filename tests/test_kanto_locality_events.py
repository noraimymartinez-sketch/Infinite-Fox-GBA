import copy
import unittest

from tools.validate_kanto_locality_events import validate


def valid_plan():
    return {
        "schema_version": 1,
        "region": "kanto",
        "locality_id": "pallet_town",
        "map_key": "kanto_pallet_town",
        "map_source": "upstream_frlg_asset_candidate_requires_adaptation",
        "entry_event": "pallet_town_arrival",
        "implementation_status": "design_only",
        "events": [
            {"id":"pallet_town_arrival","prerequisites":[],"requires_flags":[],"sets_flags":["player_arrived"]},
            {"id":"meet_professor","prerequisites":["pallet_town_arrival"],"requires_flags":["player_arrived"],"sets_flags":["met_professor"]},
            {"id":"choose_starter","prerequisites":["meet_professor"],"requires_flags":["met_professor"],"sets_flags":["starter_chosen"]},
            {"id":"rival_battle_complete","prerequisites":["choose_starter"],"requires_flags":["starter_chosen"],"sets_flags":["rival_battle_complete"]},
            {"id":"route1_access_granted","prerequisites":["rival_battle_complete"],"requires_flags":["rival_battle_complete"],"sets_flags":["route1_access"]},
        ],
        "notes":["Design-only contract; not engine implementation."]
    }


class KantoLocalityEventTests(unittest.TestCase):
    def test_valid_ordered_locality_plan(self):
        self.assertEqual(validate(valid_plan()), [])

    def test_rejects_prerequisite_out_of_order(self):
        plan = valid_plan()
        plan["events"][1]["prerequisites"] = ["choose_starter"]
        self.assertTrue(any("must appear earlier" in e for e in validate(plan)))

    def test_rejects_flag_not_set(self):
        plan = valid_plan()
        plan["events"][1]["requires_flags"] = ["unknown_flag"]
        self.assertTrue(any("not set by an earlier event" in e for e in validate(plan)))

    def test_rejects_duplicate_event(self):
        plan = valid_plan()
        plan["events"].append(copy.deepcopy(plan["events"][0]))
        self.assertTrue(any("duplicate event id" in e for e in validate(plan)))

    def test_rejects_numeric_variable_aliases(self):
        plan = valid_plan()
        plan["events"][0]["id"] = "VAR_MAP_SCENE_PALLET_TOWN"
        self.assertTrue(any("must not embed upstream variable IDs" in e for e in validate(plan)))

    def test_rejects_false_implementation_claim(self):
        plan = valid_plan()
        plan["implementation_status"] = "implemented"
        self.assertTrue(any("design_only" in e for e in validate(plan)))


if __name__ == "__main__":
    unittest.main()
