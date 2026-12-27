import unittest

from tools.validate_kanto_route_plan import load_plan, validate


class KantoRoutePlanTests(unittest.TestCase):
    def test_checked_in_plan_is_valid(self):
        self.assertEqual(validate(load_plan()), [])

    def test_league_requires_all_eight_badges(self):
        plan = load_plan()
        plan["league"]["prerequisites"].pop()
        self.assertTrue(any("ocho medallas" in error for error in validate(plan)))

    def test_postgame_unlocks_only_after_league(self):
        plan = load_plan()
        plan["postgame"][0]["entry_requirement"] = "kanto_gym_08"
        self.assertTrue(any("johto_postgame" in error for error in validate(plan)))

    def test_gym_order_is_sequential(self):
        plan = load_plan()
        plan["gyms"][3]["order"] = 7
        self.assertTrue(any("ordenados" in error for error in validate(plan)))


if __name__ == "__main__":
    unittest.main()
