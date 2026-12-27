import unittest

from tools.audit_form_engine_readiness import audit


class FormEngineReadinessTests(unittest.TestCase):
    def test_reports_missing_regional_data_and_uncreated_assets(self):
        report = audit(
            {"forms": [
                {"form_key": "regional_one", "species_key": "base_one", "form_kind": "regional", "implementation_status": "design_only"},
                {"form_key": "convergent_one", "species_key": "new_one", "convergent_species_key": "new_one", "form_kind": "convergent", "implementation_status": "design_only"},
            ]},
            {"species": [
                {"species_key": "new_one", "base_stats": {"hp": 1}, "abilities": ["ability_one"]}
            ]},
            {"mega_form_registry": [
                {"form_id": "mega_one", "content_pack": "original_mega_wave_3", "base_stat_delta": {"hp": 20, "attack": 20, "defense": 20, "sp_attack": 20, "sp_defense": 10, "speed": 10}, "stat_budget": 100, "ability_id": "mega_ability", "mega_stone": "MEGA_STONE"}
            ]},
            {"assets": [
                {"form_key": "regional_one", "production_status": "not_created"},
                {"form_key": "convergent_one", "production_status": "created"},
                {"form_id": "mega_one", "production_status": "not_created"},
            ]},
        )
        blockers = report["blockers"]
        self.assertEqual(blockers["regional_forms_missing_base_stats_or_copy_policy"], ["regional_one"])
        self.assertEqual(blockers["regional_forms_missing_ability_or_copy_policy"], ["regional_one"])
        self.assertEqual(blockers["regional_forms_missing_types_or_copy_policy"], ["regional_one"])
        self.assertEqual(blockers["regional_forms_missing_design_status"], [])
        self.assertEqual(blockers["convergent_forms_missing_species_record"], [])
        self.assertEqual(blockers["convergent_forms_missing_base_stats"], [])
        self.assertEqual(blockers["convergent_forms_missing_abilities"], [])
        self.assertEqual(blockers["mega_forms_invalid_stat_budget"], [])
        self.assertEqual(blockers["visual_assets_not_created"], ["mega_one", "regional_one"])

    def test_detects_invalid_mega_stat_budget(self):
        report = audit(
            {"forms": []},
            {"species": []},
            {"mega_form_registry": [
                {"form_id": "mega_bad", "content_pack": "original_mega_wave_3", "base_stat_delta": {"hp": 1}, "stat_budget": 100}
            ]},
            {"assets": [{"form_id": "mega_bad", "production_status": "created"}]},
        )
        self.assertEqual(report["blockers"]["mega_forms_invalid_stat_budget"], ["mega_bad"])


if __name__ == "__main__":
    unittest.main()
