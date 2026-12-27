"""Tests for the Johto postgame progression design."""
import unittest
from tools.validate_johto_route_plan import validate

class JohtoRoutePlanTests(unittest.TestCase):
    def setUp(self):
        self.plan = {
            "entry":{"id":"johto_postgame","requirement":"kanto_league"},
            "gyms":[
                {"order":i,"id":f"johto_gym_{i:02d}","prerequisites":["johto_postgame"] if i == 1 else [f"johto_gym_{i-1:02d}"]}
                for i in range(1,9)
            ],
            "league":{"id":"johto_league","prerequisites":[f"johto_gym_{i:02d}" for i in range(1,9)]}
        }

    def test_valid_plan(self):
        self.assertEqual(validate(self.plan), [])

    def test_johto_requires_kanto_league(self):
        self.plan["entry"]["requirement"] = "none"
        self.assertTrue(any("Liga de Kanto" in e for e in validate(self.plan)))

    def test_eighth_gym_must_follow_seventh(self):
        self.plan["gyms"][7]["prerequisites"] = ["johto_gym_06"]
        self.assertTrue(any("Prerrequisitos" in e for e in validate(self.plan)))

    def test_league_requires_all_eight_badges(self):
        self.plan["league"]["prerequisites"].pop()
        self.assertTrue(any("ocho medallas" in e for e in validate(self.plan)))

if __name__ == "__main__":
    unittest.main()
