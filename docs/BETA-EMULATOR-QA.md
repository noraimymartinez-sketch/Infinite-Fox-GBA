# Infinite Regions beta emulator QA

This checklist is a manual test protocol, not a claim that an emulator run has already passed. Run it only after the six-patch CI build succeeds and a local target ROM has been built.

## Suggested emulator

Use mGBA or another accurate GBA emulator. Keep a copy of the unmodified compatible Emerald save separate from the beta save. Never overwrite the only copy of an existing save.

## New-game flow

- [ ] Start a fresh game and confirm the player appears in Pallet Town.
- [ ] Confirm the map name, player movement, collision and exit coordinates are valid. Temporary Emerald layouts are expected in this beta.
- [ ] Enter Professor Lirio's laboratory.
- [ ] Choose Bulbasaur on one fresh save, Charmander on another, and Squirtle on a third.
- [ ] Confirm the chosen Pokémon is added once at level 5 and all three starter balls disappear after selection.
- [ ] Leave and re-enter the laboratory; confirm a second starter cannot be selected.
- [ ] Confirm the Professor Lirio dialogue remains usable.

## Save migration and persistence

- [ ] Back up a vanilla Emerald save and start the beta with a copy.
- [ ] Confirm the regional extension initializes Kanto without changing unrelated player, inventory, party, or story data.
- [ ] Save, close the emulator, reopen the beta and load the save.
- [ ] Confirm Kanto remains current and unlocked.
- [ ] Use the native C harness for version-zero migration, event-flag persistence, unlocked-region persistence, invalid-value sanitization and travel-special validation. The harness complements but does not replace this real save/load test.

## Travel and Kanto route

- [ ] Speak to the regional guide in Pallet Town. Choose No and confirm the player stays in place.
- [ ] Choose Yes and confirm the Kanto warp returns to Pallet Town without a softlock.
- [ ] Travel north through Route 1 into Viridian City and back.
- [ ] Speak to Viridian City's guide; verify the same Kanto travel prompt and return warp.
- [ ] Confirm locked regions are not offered as destinations.

## Trainers

- [ ] Challenge Tomás on Route 1 and confirm his Pidgey appears at level 4.
- [ ] Challenge Miguel and confirm his Rattata appears at level 4.
- [ ] Confirm both battles finish, victory dialogue runs and trainer defeat state persists after leaving/re-entering the map.
- [ ] Confirm the trainers do not block the route or cause repeated battle loops.

## Regression checks

- [ ] Save and reload after starter selection, after both trainer battles, and after visiting Viridian City.
- [ ] Check party, badges, items, player position, map transitions and save integrity.
- [ ] Record emulator name/version, ROM base revision/hash, beta target hash, save test results, screenshots and any reproducible crash/softlock steps.

## Known limitations

- Pallet Town uses the Littleroot Town layout.
- Route 1 uses the Route 104 layout.
- Viridian City uses the Oldale Town layout.
- The lab uses the Professor Birch lab layout.
- These are temporary Emerald-compatible blockouts. Final Kanto tilesets, layouts, interiors and NPC artwork are not part of this beta.
- Only Kanto is unlocked. The travel special intentionally rejects every other region until real destination maps and progression unlocks are implemented.
