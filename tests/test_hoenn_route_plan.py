"""Tests for the Hoenn postgame progression design."""
import unittest
from tools.validate_hoenn_route_plan import validate

class HoennRoutePlanTests(unittest.TestCase):
    def setUp(self):
        self.plan = {
            "entry":{"id":"hoenn_postgame","requirement":"kanto_league"},
            "gyms":[
                {"order":i,"id":f"hoenn_gym_{i:02d}","prerequisites":["hoenn_postgame"] if i == 1 else [f"hoenn_gym_{i-1:02d}"]}
                for i in range(1,9)
            ],
            "league":{"id":"hoenn_league","prerequisites":[f"hoenn_gym_{i:02d}" for i in range(1,9)]}
        }

    def test_valid_plan(self):
        self.assertEqual(validate(self.plan), [])

    def test_hoenn_requires_kanto_league(self):
        self.plan["entry"]["requirement"] = "none"
        self.assertTrue(any("Liga de Kanto" in e for e in validate(self.plan)))

    def test_eighth_gym_must_follow_seventh(self):
        self.plan["gyms"][7]["prerequisites"] = ["hoenn_gym_06"]
        self.assertTrue(any("Prerrequisitos" in e for e in validate(self.plan)))

    def test_league_requires_all_eight_badges(self):
        self.plan["league"]["prerequisites"].pop()
        self.assertTrue(any("ocho medallas" in e for e in validate(self.plan)))

if __name__ == "__main__":
    unittest.main()
