"""Reference rules for party-menu move teaching and HM field access."""

def teach_move(pokemon, move, eligible_moves, *, in_battle=False, forget_slot=None, confirmed=False):
    if in_battle:
        raise ValueError("moves can only be taught outside battle")
    if move not in eligible_moves:
        raise ValueError("move is incompatible or not unlocked")
    current = list(pokemon.get("moves", []))
    if move in current:
        raise ValueError("pokemon already knows this move")
    if len(current) < 4:
        current.append(move)
    else:
        if forget_slot is None:
            raise ValueError("choose a move to forget")
        if not 0 <= forget_slot < 4:
            raise ValueError("invalid move slot")
        if not confirmed:
            raise ValueError("replacement requires confirmation")
        current[forget_slot] = move
    result = dict(pokemon)
    result["moves"] = current
    return result


def forget_move(pokemon, slot, *, in_battle=False):
    """Forget any known move, including an HM, without a Move Deleter."""
    if in_battle:
        raise ValueError("moves can only be forgotten outside battle")
    current = list(pokemon.get("moves", []))
    if not 0 <= slot < len(current):
        raise ValueError("invalid move slot")
    forgotten = current.pop(slot)
    result = dict(pokemon)
    result["moves"] = current
    return result, forgotten


def can_use_hm_field_action(hm_id, obtained_hms):
    """Field access depends only on the persistent obtained-HM flag."""
    return hm_id in set(obtained_hms)
