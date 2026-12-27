"""Reference state machine for legendary awakenings; not the GBA battle engine."""
from copy import deepcopy

def begin_boss_battle(state, species_key, held_item_id, form):
    if state.get("battle_active"):
        raise ValueError("A battle is already active")
    if form.get("species_key") != species_key or form.get("awakening_item_id") != held_item_id:
        raise ValueError("Species and relic do not match the awakening form")
    if form.get("boss_activation") != "automatic_on_boss_intro":
        raise ValueError("This form is not configured for automatic boss awakening")
    result = deepcopy(state)
    result.update({"battle_active": True, "active_species": species_key, "active_form": form["form_key"], "awakening_active": True, "awakening_source": "boss_intro", "active_stats": deepcopy(form["base_stats"]), "active_ability": form["ability_id"], "signature_move": form["signature_move_id"]})
    return result

def end_battle(state, base_stats=None, base_ability=None):
    result = deepcopy(state)
    result.update({"battle_active": False, "active_form": None, "awakening_active": False, "awakening_source": None, "active_stats": deepcopy(base_stats) if base_stats else None, "active_ability": base_ability, "signature_move": None})
    return result

def activate_player_relic(state, species_key, held_item_id, form):
    if not state.get("battle_active"):
        raise ValueError("Cannot awaken outside battle")
    if state.get("awakening_active"):
        raise ValueError("An awakening is already active")
    if form.get("species_key") != species_key or form.get("awakening_item_id") != held_item_id:
        raise ValueError("The held relic does not match this Pokémon")
    result = deepcopy(state)
    result.update({"active_species": species_key, "active_form": form["form_key"], "awakening_active": True, "awakening_source": "held_relic", "active_stats": deepcopy(form["base_stats"]), "active_ability": form["ability_id"], "signature_move": form["signature_move_id"]})
    return result


def apply_awakening_ability(state, ability_id, weather=None, damage_dealt=0):
    """Apply deterministic reference effects for the seven project abilities."""
    result=deepcopy(state)
    if ability_id == "colossus_engine":
        result["ignore_stat_drops"] = True
        result["physical_damage_multiplier"] = 1.2
    elif ability_id == "solar_lance":
        result["sunlight_type_boosts"] = ["fire", "steel"]
        result["sunlight_damage_multiplier"] = 1.2 if weather == "sun" else 1.0
    elif ability_id == "lunar_eclipse":
        result["ignore_screens_for_special_moves"] = True
        result["special_damage_multiplier"] = 1.15
    elif ability_id == "life_sanctuary":
        result["team_status_protection_turns"] = 5
    elif ability_id == "dusk_reaper":
        result["healing_from_damage"] = max(1, damage_dealt // 8) if damage_dealt else 0
    elif ability_id == "astral_dream":
        result["end_turn_healing_fraction"] = [1, 16]
        result["special_defense_multiplier"] = 1.1
    elif ability_id == "triune_dragon_core":
        result["dragon_fire_damage_multiplier"] = 1.2
        result["forced_form_reversion_blocked"] = True
    else:
        raise ValueError("Unknown legendary awakening ability")
    return result
