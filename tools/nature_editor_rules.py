"""Standalone rules prototype for the free party-menu nature editor."""

STAT_KEYS = ("attack", "defense", "speed", "sp_attack", "sp_defense")
NEUTRAL = {"hardy", "docile", "serious", "bashful", "quirky"}
NATURES = {
    "hardy": ("attack", "attack"), "lonely": ("attack", "defense"), "brave": ("attack", "speed"), "adamant": ("attack", "sp_attack"), "naughty": ("attack", "sp_defense"),
    "bold": ("defense", "attack"), "docile": ("defense", "defense"), "relaxed": ("defense", "speed"), "impish": ("defense", "sp_attack"), "lax": ("defense", "sp_defense"),
    "timid": ("speed", "attack"), "hasty": ("speed", "defense"), "serious": ("speed", "speed"), "jolly": ("speed", "sp_attack"), "naive": ("speed", "sp_defense"),
    "modest": ("sp_attack", "attack"), "mild": ("sp_attack", "defense"), "quiet": ("sp_attack", "speed"), "bashful": ("sp_attack", "sp_attack"), "rash": ("sp_attack", "sp_defense"),
    "calm": ("sp_defense", "attack"), "gentle": ("sp_defense", "defense"), "sassy": ("sp_defense", "speed"), "careful": ("sp_defense", "sp_attack"), "quirky": ("sp_defense", "sp_defense"),
}

def change_nature(pokemon, new_nature, *, in_battle=False, is_egg=False, is_owned=True):
    if in_battle:
        raise ValueError("nature can only be changed outside battle")
    if is_egg:
        raise ValueError("eggs cannot have their nature changed")
    if not is_owned:
        raise ValueError("only owned Pokémon can be edited")
    if new_nature not in NATURES:
        raise ValueError(f"unknown nature: {new_nature}")
    result = dict(pokemon)
    result["nature_override"] = new_nature
    result["nature_source"] = "party_menu_free_editor"
    # Keep personality unchanged: it may encode gender, shininess and forms.
    return result

def nature_stat_multiplier(nature, stat):
    if stat == "hp":
        return 1.0
    if stat not in STAT_KEYS:
        raise ValueError(f"unknown stat: {stat}")
    if nature not in NATURES:
        raise ValueError(f"unknown nature: {nature}")
    if nature in NEUTRAL:
        return 1.0
    raised, lowered = NATURES[nature]
    if stat == raised:
        return 1.1
    if stat == lowered:
        return 0.9
    return 1.0
