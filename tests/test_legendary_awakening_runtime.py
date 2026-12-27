import unittest
from tools.legendary_awakening_runtime import begin_boss_battle, end_battle, activate_player_relic

FORM = {"form_key":"awakening_regigigas","species_key":"regigigas","awakening_item_id":"RELIQUIA_COLOSO","boss_activation":"automatic_on_boss_intro","base_stats":{"hp":120,"attack":180,"defense":150,"sp_attack":100,"sp_defense":150,"speed":100},"ability_id":"colossus_engine","signature_move_id":"golpe_tectonico"}

class LegendaryAwakeningRuntimeTests(unittest.TestCase):
    def test_boss_intro_activates_awakening(self):
        state = begin_boss_battle({"battle_active":False}, "regigigas", "RELIQUIA_COLOSO", FORM)
        self.assertTrue(state["awakening_active"])
        self.assertEqual(state["active_form"], "awakening_regigigas")
    def test_wrong_relic_is_rejected(self):
        with self.assertRaises(ValueError):
            begin_boss_battle({"battle_active":False}, "regigigas", "RELIQUIA_SOLAR", FORM)
    def test_player_can_activate_matching_relic_in_battle(self):
        state = activate_player_relic({"battle_active":True,"awakening_active":False}, "regigigas", "RELIQUIA_COLOSO", FORM)
        self.assertEqual(state["awakening_source"], "held_relic")
    def test_cannot_activate_outside_battle(self):
        with self.assertRaises(ValueError):
            activate_player_relic({"battle_active":False}, "regigigas", "RELIQUIA_COLOSO", FORM)
    def test_battle_end_reverts_form(self):
        active = begin_boss_battle({"battle_active":False}, "regigigas", "RELIQUIA_COLOSO", FORM)
        ended = end_battle(active, {"hp":110}, "slow_start")
        self.assertFalse(ended["awakening_active"])
        self.assertIsNone(ended["active_form"])
        self.assertEqual(ended["active_ability"], "slow_start")

if __name__ == "__main__":
    unittest.main()

    def test_ability_effects_have_reference_behavior(self):
        from tools.legendary_awakening_runtime import apply_awakening_ability
        state = apply_awakening_ability({}, "dusk_reaper", damage_dealt=80)
        self.assertEqual(state["healing_from_damage"], 10)
        state = apply_awakening_ability({}, "solar_lance", weather="sun")
        self.assertEqual(state["sunlight_damage_multiplier"], 1.2)
