import importlib.util
import json
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SPEC=importlib.util.spec_from_file_location("quest_activation",ROOT/"tools"/"quest_activation.py")
MODULE=importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

class QuestActivationTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  data=json.loads((ROOT/"data/systems/quest-journal.json").read_text(encoding="utf-8"))
  cls.quest=next(q for q in data["side_quests"] if q["id"]=="side_legendary_dracosmico")

 def setUp(self):
  self.state={"completed_main":{"main_postgame_legendary_atlas"}}

 def test_legendary_quest_requires_atlas(self):
  self.state["completed_main"].remove("main_postgame_legendary_atlas")
  self.assertFalse(MODULE.is_available(self.quest,self.state["completed_main"]))

 def test_cannot_accept_with_wrong_event(self):
  self.assertFalse(MODULE.accept_quest(self.quest,self.state,"wrong_event"))

 def test_accept_requires_exact_event_and_only_once(self):
  event=self.quest["activation"]["activation_event"]
  self.assertTrue(MODULE.accept_quest(self.quest,self.state,event))
  self.assertFalse(MODULE.accept_quest(self.quest,self.state,event))

 def test_objectives_require_acceptance_and_exact_events(self):
  self.assertFalse(MODULE.record_objective_event(self.quest,self.state,self.quest["objectives"][0]["completion_event"]))
  MODULE.accept_quest(self.quest,self.state,self.quest["activation"]["activation_event"])
  self.assertFalse(MODULE.record_objective_event(self.quest,self.state,"unrelated_event"))
  for objective in self.quest["objectives"]:
   self.assertTrue(MODULE.record_objective_event(self.quest,self.state,objective["completion_event"]))

 def test_rewards_granted_once_after_all_objectives(self):
  MODULE.accept_quest(self.quest,self.state,self.quest["activation"]["activation_event"])
  self.assertFalse(MODULE.complete_quest(self.quest,self.state))
  for objective in self.quest["objectives"]:
   MODULE.record_objective_event(self.quest,self.state,objective["completion_event"])
  self.assertTrue(MODULE.complete_quest(self.quest,self.state))
  reward_count=len(self.state["granted_rewards"])
  self.assertFalse(MODULE.complete_quest(self.quest,self.state))
  self.assertEqual(len(self.state["granted_rewards"]),reward_count)

if __name__=="__main__":
 unittest.main()
