import unittest

from tools.validate_form_engine_bindings import validate


class FormEngineBindingsTests(unittest.TestCase):
    def test_accepts_complete_design_only_manifest(self):
        forms = {"forms": [
            {"form_key": "regional_a", "species_key": "base_a", "form_kind": "regional",
             "implementation_status": "design_only",
             "engine_data_policy": {"base_stats": "copy_from_base_species",
                                    "abilities": "copy_from_base_species",
                                    "types": "copy_from_base_species"}},
            {"form_key": "convergent_a", "species_key": "conv_a", "form_kind": "convergent",
             "implementation_status": "design_only"}
        ]}
        manifest = {"engine_binding_status": "specification_only_no_c_source_generated",
                    "forms": [
                        {"form_key": "regional_a", "base_species_key": "base_a",
                         "species_constant_status": "not_assigned", "species_info_status": "not_generated",
                         "graphics_status": "not_created", "tests_status": "not_created"},
                        {"form_key": "convergent_a", "base_species_key": "conv_a",
                         "species_constant_status": "not_assigned", "species_info_status": "not_generated",
                         "graphics_status": "not_created", "tests_status": "not_created"}
                    ]}
        self.assertEqual(validate(forms, manifest), [])

    def test_rejects_missing_binding_and_implicit_regional_policy(self):
        forms = {"forms": [
            {"form_key": "regional_a", "species_key": "base_a", "form_kind": "regional",
             "implementation_status": "design_only"}
        ]}
        manifest = {"engine_binding_status": "specification_only_no_c_source_generated", "forms": []}
        errors = validate(forms, manifest)
        self.assertTrue(any("cover every" in error for error in errors))
        self.assertTrue(any("missing valid base_stats policy" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
