import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_quest_journal", ROOT / "tools" / "validate_quest_journal.py")
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

class QuestJournalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "data" / "systems" / "quest-journal.json").read_text(encoding="utf-8"))

    def test_project_quest_journal_is_valid(self):
        self.assertEqual(MODULE.validate(self.data), [])

    def test_menu_has_main_and_side_sections(self):
        ids = {x["id"] for x in self.data["menu"]["sections"]}
        self.assertTrue({"main_story", "side_quests", "completed"}.issubset(ids))

    def test_side_quest_pokemon_are_optional_exclusive_rewards(self):
        for quest in self.data["side_quests"]:
            for reward in quest["rewards"]:
                if reward["kind"] == "pokemon":
                    self.assertTrue(reward["exclusive_to_side_quest"])
                    self.assertFalse(quest["repeatable"])

    def test_rejects_side_quest_species_without_form_identity(self):
        bad = json.loads(json.dumps(self.data))
        bad["side_quests"][0]["rewards"][0]["form_id"] = ""
        self.assertTrue(any("project_species_id and form_id" in e for e in MODULE.validate(bad)))

    def test_rejects_side_quest_reward_required_by_story_policy(self):
        bad = json.loads(json.dumps(self.data))
        bad["reward_rules"]["side_quest_only_species_must_not_be_required_by_main_story"] = False
        self.assertTrue(any("must not be required" in e for e in MODULE.validate(bad)))

    def test_mega_stones_are_optional_mission_rewards(self):
        stones = [r for q in self.data["side_quests"] for r in q["rewards"] if r["kind"] == "mega_stone"]
        self.assertGreaterEqual(len(stones), 3)
        self.assertTrue(all(r["exclusive_to_side_quest"] for r in stones))

    def test_main_story_has_regional_and_interregional_arcs(self):
        regions = {x["region"] for x in self.data["main_story_objectives"]}
        ids = {x["id"] for x in self.data["main_story_objectives"]}
        self.assertTrue({"kanto", "johto", "hoenn", "sevii_islands"}.issubset(regions))
        self.assertIn("main_interregional", ids)

    def test_every_main_and_side_quest_has_explicit_activation_contract(self):
        for quest in self.data["main_story_objectives"] + self.data["side_quests"]:
            self.assertIn("activation", quest)
            self.assertTrue(quest["activation"]["activation_event"])
            self.assertTrue(quest["activation"]["start_location_key"])
            self.assertEqual(quest["activation"]["required_completed_objectives"], quest["prerequisites"])

    def test_rejects_missing_activation_interaction(self):
        bad = json.loads(json.dumps(self.data))
        bad["side_quests"][0]["activation"]["start_interaction"] = ""
        self.assertTrue(any("activation.start_interaction is required" in e for e in MODULE.validate(bad)))

    def test_rejects_unknown_prerequisite(self):
        bad = json.loads(json.dumps(self.data))
        bad["side_quests"][0]["prerequisites"] = ["quest_that_does_not_exist"]
        self.assertTrue(any("prerequisites must reference" in e for e in MODULE.validate(bad)))

if __name__ == "__main__":
    unittest.main()
