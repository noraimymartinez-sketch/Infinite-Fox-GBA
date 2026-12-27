"""Unit tests for the standalone custom EV rule prototype."""
import unittest

from tools.ev_rules import is_valid_ev_allocation


class EvAllocationTests(unittest.TestCase):
    def test_three_stats_at_cap_are_valid(self):
        self.assertTrue(is_valid_ev_allocation([252, 252, 252, 0, 0, 0]))

    def test_three_stats_below_cap_are_valid(self):
        self.assertTrue(is_valid_ev_allocation([252, 252, 251, 0, 0, 0]))

    def test_fourth_nonzero_stat_is_invalid(self):
        self.assertFalse(is_valid_ev_allocation([252, 252, 252, 1, 0, 0]))

    def test_per_stat_overflow_is_invalid(self):
        self.assertFalse(is_valid_ev_allocation([253, 0, 0, 0, 0, 0]))

    def test_negative_value_is_invalid(self):
        self.assertFalse(is_valid_ev_allocation([-1, 0, 0, 0, 0, 0]))

    def test_wrong_number_of_stats_is_invalid(self):
        self.assertFalse(is_valid_ev_allocation([252, 252, 252]))

    def test_boolean_is_not_an_integer_ev(self):
        self.assertFalse(is_valid_ev_allocation([True, 0, 0, 0, 0, 0]))

    def test_all_zero_is_valid(self):
        self.assertTrue(is_valid_ev_allocation([0, 0, 0, 0, 0, 0]))


if __name__ == "__main__":
    unittest.main()
