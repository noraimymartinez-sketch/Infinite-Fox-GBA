import unittest
from tools.mega_evolution_runtime import (
    MegaEvolutionError, activate_mega, apply_stat_delta, find_mega, load_registry, STAT_KEYS
)

class MegaEvolutionRuntimeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = load_registry()
        cls.form = next(x for x in cls.registry if x.get("content_pack") == "original_mega_wave_3")
        cls.species = cls.form["species_id"].lower()
        cls.base = {key: 80 for key in STAT_KEYS}

    def test_finds_mega_by_species_and_stone(self):
        self.assertEqual(find_mega(self.registry, self.species, self.form["mega_stone"])["form_id"], self.form["form_id"])

    def test_rejects_wrong_stone(self):
        self.assertIsNone(find_mega(self.registry, self.species, "WRONGSTONE"))

    def test_stat_delta_adds_exactly_one_hundred(self):
        result = apply_stat_delta(self.base, self.form)
        self.assertEqual(sum(result.values()), sum(self.base.values()) + 100)

    def test_activation_requires_player_unlock(self):
        with self.assertRaises(MegaEvolutionError):
            activate_mega(self.registry, species_key=self.species, held_item=self.form["mega_stone"], base_stats=self.base, battle_state={}, player_unlocked=False)

    def test_activation_consumes_major_phenomenon_slot(self):
        state = {}
        result = activate_mega(self.registry, species_key=self.species, held_item=self.form["mega_stone"], base_stats=self.base, battle_state=state, player_unlocked=True)
        self.assertEqual(result["form_id"], self.form["form_id"])
        self.assertEqual(state["major_phenomenon_used"], "mega_evolution")
        with self.assertRaises(MegaEvolutionError):
            activate_mega(self.registry, species_key=self.species, held_item=self.form["mega_stone"], base_stats=self.base, battle_state=state, player_unlocked=True)

    def test_rejects_another_major_phenomenon(self):
        with self.assertRaises(MegaEvolutionError):
            activate_mega(self.registry, species_key=self.species, held_item=self.form["mega_stone"], base_stats=self.base, battle_state={"major_phenomenon_used":"z_moves"}, player_unlocked=True)

if __name__ == "__main__":
    unittest.main()
