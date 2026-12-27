"""Reference rules for teaching legal, unlocked moves from the party menu."""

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
