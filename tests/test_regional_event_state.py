"""Tests for the project-owned regional event-state data contract."""
import unittest

from tools.validate_regional_event_state import validate_state


def valid_state():
    return {
        "schema_version": 1,
        "regions": {
            name: {"completed_events": [], "flags": {}}
            for name in ("kanto", "johto", "hoenn")
        },
    }


class RegionalEventStateTests(unittest.TestCase):
    def test_example_shape_is_valid(self):
        self.assertEqual(validate_state(valid_state()), [])

    def test_rejects_unsupported_schema_version(self):
        state = valid_state()
        state["schema_version"] = 2
        self.assertTrue(any("schema_version" in error for error in validate_state(state)))

    def test_rejects_missing_region(self):
        state = valid_state()
        del state["regions"]["johto"]
        self.assertTrue(any("exactly kanto" in error for error in validate_state(state)))

    def test_rejects_unknown_region(self):
        state = valid_state()
        state["regions"]["sinnoh"] = {"completed_events": [], "flags": {}}
        self.assertTrue(any("exactly kanto" in error for error in validate_state(state)))

    def test_rejects_duplicate_completed_event(self):
        state = valid_state()
        state["regions"]["kanto"]["completed_events"] = ["first_event", "first_event"]
        self.assertTrue(any("duplicate" in error for error in validate_state(state)))

    def test_rejects_malformed_event_key(self):
        state = valid_state()
        state["regions"]["kanto"]["completed_events"] = ["First Event"]
        self.assertTrue(any("lowercase event key" in error for error in validate_state(state)))

    def test_rejects_non_boolean_flag(self):
        state = valid_state()
        state["regions"]["kanto"]["flags"] = {"met_professor": 1}
        self.assertTrue(any("must be boolean" in error for error in validate_state(state)))

    def test_rejects_unknown_region_fields(self):
        state = valid_state()
        state["regions"]["kanto"]["emerald_var_4020"] = 1
        self.assertTrue(any("only completed_events and flags" in error for error in validate_state(state)))

    def test_rejects_non_object_root(self):
        self.assertTrue(validate_state([]))


if __name__ == "__main__":
    unittest.main()
