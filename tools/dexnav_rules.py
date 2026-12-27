from pathlib import Path

MAX_RANK = 10
BASE_CAPTURE_PERCENT = 30
RANK_BONUS_PERCENT = 5
CHAIN_STEP = 5
CHAIN_BONUS_PERCENT = 1
MAX_CHAIN_BONUS = 5


def build_route_index(route_tables):
    """Build DexNav route listings directly from encounter-table data."""
    index = {}
    for route in route_tables:
        route_id = route.get("location_id")
        if not route_id:
            raise ValueError("route is missing location_id")
        if route_id in index:
            raise ValueError(f"duplicate route id: {route_id}")
        entries = []
        for encounter in route.get("encounters", []):
            entry = {
                "species": encounter["species"],
                "generation": encounter["generation"],
                "rarity": encounter.get("rarity", "common"),
                "min_level": encounter["min_level"],
                "max_level": encounter["max_level"],
                "weight": encounter["weight"],
                "time": encounter.get("time", "any"),
                "form_id": encounter.get("form_id"),
                "project_species_id": encounter.get("project_species_id"),
            }
            entries.append(entry)
        index[route_id] = entries
    return index


def search_rank_after_success(current_rank):
    if type(current_rank) is not int or not 0 <= current_rank <= MAX_RANK:
        raise ValueError("current search rank must be an integer from 0 to 10")
    return min(MAX_RANK, current_rank + 1)


def capture_chance(search_rank, chain_length=0):
    if type(search_rank) is not int or not 0 <= search_rank <= MAX_RANK:
        raise ValueError("search rank must be an integer from 0 to 10")
    if type(chain_length) is not int or chain_length < 0:
        raise ValueError("chain length must be a non-negative integer")
    chain_bonus = min(MAX_CHAIN_BONUS, chain_length // CHAIN_STEP * CHAIN_BONUS_PERCENT)
    return min(85, BASE_CAPTURE_PERCENT + search_rank * RANK_BONUS_PERCENT + chain_bonus)


def attempt_direct_capture(search_rank, chain_length, capture_items, success_roll, escape_roll):
    """Resolve a direct-capture attempt with injected 0..99 rolls for deterministic tests."""
    if type(capture_items) is not int or capture_items < 0:
        raise ValueError("capture_items must be a non-negative integer")
    if type(success_roll) is not int or not 0 <= success_roll <= 99:
        raise ValueError("success_roll must be an integer from 0 to 99")
    if type(escape_roll) is not int or not 0 <= escape_roll <= 99:
        raise ValueError("escape_roll must be an integer from 0 to 99")
    if capture_items == 0:
        return {"status": "no_item", "captured": False, "items_remaining": 0, "chain_length": chain_length}
    chance = capture_chance(search_rank, chain_length)
    remaining = capture_items - 1
    if success_roll < chance:
        return {"status": "captured", "captured": True, "items_remaining": remaining, "chain_length": chain_length, "chance": chance}
    escaped = escape_roll < 20
    return {"status": "escaped" if escaped else "failed", "captured": False, "items_remaining": remaining, "chain_length": 0 if escaped else chain_length, "chance": chance}
