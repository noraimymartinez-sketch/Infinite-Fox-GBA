# Custom IV and EV rules

This document defines the requested behavior before code changes are made. It is a specification, not a claim that the rules are already implemented.

## IV rule

All six individual values are initialized to 31 for every Pokémon created by normal game systems:
- wild encounters;
- trainer parties;
- gifts and scripted encounters;
- eggs and hatched Pokémon, if breeding is enabled;
- other generated Pokémon.

The initialization must happen at the shared creation layer where possible. Separate code paths must be audited so no category is accidentally left unchanged.

## EV rule

The project-specific cap is:
- maximum per stat: 252;
- maximum number of stats that may have nonzero EVs: 3;
- maximum total: 756.

A valid EV allocation therefore has no more than three nonzero stats, each between 0 and 252 inclusive, and a total no greater than 756.

The game must apply the same rules to player Pokémon and opponent Pokémon. Trainer data and runtime-generated opponents must not silently fall back to the vanilla cap.

## Validation contract

A shared validation routine should reject an allocation if any of the following is true:
1. Any stat is below 0 or above 252.
2. More than three stats have nonzero EVs.
3. The sum of all six stats is above 756.

The routine should be used by all interfaces and data-loading paths that can create or modify EVs. Existing save data should be handled safely; invalid legacy values must be normalized or rejected through a documented migration policy.

## Required test cases

| Case | Expected result |
|---|---|
| 252 / 252 / 252 across three stats | Valid |
| 252 / 252 / 251 across three stats | Valid |
| 252 / 252 / 252 / 1 across four stats | Invalid |
| 253 in one stat | Invalid |
| 252 / 252 / 253 across three stats | Invalid |
| Negative EV value | Invalid |
| Four stats with 1 EV each | Invalid |
| Six stats with 0 EV | Valid |
| Opponent party with three stats at 252 | Valid |
| Player Pokémon loaded from save with invalid allocation | Must follow migration/normalization policy |

## Implementation cautions

- Do not modify only the EV-editing menu. Battle calculations, EV gain, trainer party loading, save/load, and summary display must agree.
- The standard GBA stat formula and the project's EV policy are separate concerns. A higher total cap does not mean the battle formula should be changed unless explicitly designed and tested.
- Add unit tests around the shared validator before connecting it to menus or battle systems.
- If a menu permits editing, make the limits visible and prevent selecting a fourth nonzero stat unless one of the existing three is cleared.

## Open design decision

The user requested the ability to edit EVs for both owned Pokémon and opponents. The safest implementation point for opponents is trainer-party data and battle setup, not a live in-battle exploit. The exact player-facing editor and whether it is available only outside battles still need to be designed.