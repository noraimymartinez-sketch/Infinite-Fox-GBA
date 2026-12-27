import importlib.util,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
S=importlib.util.spec_from_file_location("move_teaching_rules",ROOT/"tools/move_teaching_rules.py")
M=importlib.util.module_from_spec(S);S.loader.exec_module(M)
class MoveTeachingTests(unittest.TestCase):
 def test_add_move_when_slot_available(self):
  p={"moves":["tackle","growl"]};q=M.teach_move(p,"ember",{"ember"})
  self.assertEqual(q["moves"],["tackle","growl","ember"]);self.assertEqual(p["moves"],["tackle","growl"])
 def test_full_set_requires_replacement(self):
  with self.assertRaises(ValueError): M.teach_move({"moves":["a","b","c","d"]},"e",{"e"})
 def test_replacement_requires_confirmation(self):
  with self.assertRaises(ValueError): M.teach_move({"moves":["a","b","c","d"]},"e",{"e"},forget_slot=1)
 def test_replacement_keeps_four_slots(self):
  q=M.teach_move({"moves":["a","b","c","d"]},"e",{"e"},forget_slot=1,confirmed=True)
  self.assertEqual(q["moves"],["a","e","c","d"])
 def test_rejects_locked_or_incompatible_move(self):
  with self.assertRaises(ValueError): M.teach_move({"moves":["a"]},"e",{"f"})
 def test_rejects_battle_changes(self):
  with self.assertRaises(ValueError): M.teach_move({"moves":[]},"e",{"e"},in_battle=True)
 def test_hm_can_be_forgotten_without_move_deleter(self):
  q,forgotten=M.forget_move({"moves":["surf","tackle"]},0)
  self.assertEqual(forgotten,"surf");self.assertEqual(q["moves"],["tackle"])
 def test_any_move_can_be_forgotten_from_party_menu(self):
  q,forgotten=M.forget_move({"moves":["cut","surf","fly"]},1)
  self.assertEqual(forgotten,"surf");self.assertEqual(q["moves"],["cut","fly"])
 def test_cannot_forget_during_battle(self):
  with self.assertRaises(ValueError): M.forget_move({"moves":["surf"]},0,in_battle=True)
 def test_hm_field_action_needs_only_obtained_hm(self):
  self.assertTrue(M.can_use_hm_field_action("hm_obtained_surf",{"hm_obtained_surf"}))
  self.assertFalse(M.can_use_hm_field_action("hm_obtained_surf",set()))
if __name__=="__main__":unittest.main()
