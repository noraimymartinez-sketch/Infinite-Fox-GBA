"""Prototype validator for Infinite Regions' custom EV allocation rule.

This module is a standalone specification prototype. It is not yet wired into
the Pokémon Emerald battle engine or save data.
"""
from __future__ import annotations

STAT_COUNT = 6
MAX_EV_PER_STAT = 252
MAX_NONZERO_STATS = 3
MAX_TOTAL_EV = 756


def is_valid_ev_allocation(values: list[int] | tuple[int, ...]) -> bool:
    """Return whether six EV values satisfy the project's custom limits."""
    if len(values) != STAT_COUNT:
        return False
    if any(not isinstance(value, int) or isinstance(value, bool) for value in values):
        return False
    if any(value < 0 or value > MAX_EV_PER_STAT for value in values):
        return False
    if sum(value > 0 for value in values) > MAX_NONZERO_STATS:
        return False
    return sum(values) <= MAX_TOTAL_EV
