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
