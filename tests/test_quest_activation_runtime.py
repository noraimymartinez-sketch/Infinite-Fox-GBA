import json
import unittest
from pathlib import Path
from tools.quest_activation_runtime import (
    new_state, refresh, accept_side_quest, record_objective, complete_side_quest
)
ROOT = Path(__file__).resolve().parents[1]
JOURNAL = json.loads((ROOT / "data/systems/quest-journal.json").read_text(encoding="utf-8"))

class QuestActivationRuntimeTests(unittest.TestCase):
    def test_main_story_requires_all_prerequisites_and_unlock_event(self):
        state = new_state()
        state = refresh(JOURNAL, state, {"kanto"}, {"new_game_started"})
        self.assertIn("main_kanto_pallet", state["active_main"])
        state["completed_main"] = ["main_johto_guardians"]
        state = refresh(JOURNAL, state, {"kanto"}, {"quest_completed_main_hoenn_crisis"})
        self.assertNotIn("main_interregional", state["active_main"])

    def test_side_quest_waits_for_interaction_at_exact_location(self):
        state = new_state()
        state["completed_main"] = ["main_kanto_pallet"]
        state = refresh(JOURNAL, state, {"kanto"}, {"quest_completed_main_kanto_pallet"})
        qid = "side_kanto_echoes_of_the_forest"
        self.assertIn(qid, state["available_side"])
        wrong, accepted = accept_side_quest(JOURNAL, state, qid, "kanto_story_hub")
        self.assertFalse(accepted)
        right, accepted = accept_side_quest(JOURNAL, state, qid, "viridian_forest")
        self.assertTrue(accepted)
        self.assertIn(qid, right["active_side"])

    def test_legendary_quest_is_locked_until_postgame_atlas(self):
        state = new_state()
        state["completed_main"] = ["main_kanto_league"]
        state = refresh(JOURNAL, state, {"sinnoh"}, {"quest_completed_main_postgame_legendary_atlas"})
        self.assertNotIn("side_legendary_regigigas", state["available_side"])
        state["completed_main"].append("main_postgame_legendary_atlas")
        state = refresh(JOURNAL, state, {"sinnoh"}, {"quest_completed_main_postgame_legendary_atlas"})
        self.assertIn("side_legendary_regigigas", state["available_side"])

    def test_objectives_need_exact_events_and_cannot_duplicate(self):
        state = new_state()
        state["completed_main"] = ["main_kanto_pallet"]
        state = refresh(JOURNAL, state, {"kanto"}, {"quest_completed_main_kanto_pallet"})
        qid = "side_kanto_echoes_of_the_forest"
        state, ok = accept_side_quest(JOURNAL, state, qid, "viridian_forest")
        self.assertTrue(ok)
        obj = JOURNAL["side_quests"][0]["objectives"][0]
        state, ok = record_objective(JOURNAL, state, qid, obj["id"], "wrong_event")
        self.assertFalse(ok)
        state, ok = record_objective(JOURNAL, state, qid, obj["id"], obj["completion_event"])
        self.assertTrue(ok)
        state, ok = record_objective(JOURNAL, state, qid, obj["id"], obj["completion_event"])
        self.assertFalse(ok)

    def test_rewards_are_claimed_once_and_quest_needs_all_objectives(self):
        state = new_state()
        q = JOURNAL["side_quests"][0]
        state["completed_main"] = ["main_kanto_pallet"]
        state = refresh(JOURNAL, state, {"kanto"}, {"quest_completed_main_kanto_pallet"})
        state, _ = accept_side_quest(JOURNAL, state, q["id"], q["location_key"])
        state, ok = complete_side_quest(JOURNAL, state, q["id"])
        self.assertFalse(ok)
        for obj in q["objectives"]:
            state, _ = record_objective(JOURNAL, state, q["id"], obj["id"], obj["completion_event"])
        state, ok = complete_side_quest(JOURNAL, state, q["id"])
        self.assertTrue(ok)
        self.assertEqual(state["claimed_rewards"].count(q["id"]), 1)
        state, ok = accept_side_quest(JOURNAL, state, q["id"], q["location_key"])
        self.assertFalse(ok)

if __name__ == "__main__":
    unittest.main()
