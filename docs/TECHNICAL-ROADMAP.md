# Technical roadmap — Pokémon Infinite Regions

## 1. Repository and upstream source

This repository is the project workspace. The selected upstream codebase for evaluation is:
- https://github.com/rh-hideout/pokeemerald-expansion
- Upstream default branch observed during project setup: `master`

The upstream project is a Pokémon Emerald decompilation-based ROM-hack base written primarily in C. It is not copied into this repository yet. Before importing it, the project must pin a specific upstream commit and review its license and contribution requirements. Do not assume that every asset or third-party component has the same license.

## 2. Target platform and build contract

- Target game family: Pokémon Emerald (GBA).
- Intended base revision: Emerald USA Rev 1, to be verified against the user's own legally obtained base file.
- Build output: an internally generated development ROM.
- Release output: a BPS patch containing project changes only, never a commercial ROM.
- Build reproducibility: record compiler/toolchain versions, upstream commit, build flags, and hashes of inputs.

The exact compatibility check for the base ROM must be implemented before patch creation. A mismatch must stop the patch process rather than generate a potentially corrupt patch.

## 3. Architecture milestones

### Milestone A — establish a reproducible upstream build
1. Pin an upstream commit.
2. Review the upstream license and third-party notices.
3. Set up the documented compiler and asset tools.
4. Build an unmodified development ROM.
5. Record the build result and toolchain versions.

Acceptance: a clean build can be repeated from the pinned source on a documented environment.

### Milestone B — localization foundation
1. Inventory all player-facing strings and text tables.
2. Establish Spanish terminology and accent/character encoding rules.
3. Translate menus, battle messages, item names, move names, abilities, descriptions, NPC dialogue, and system prompts.
4. Check text-box widths and line breaks in-game.

Acceptance: no known player-facing English strings remain in the supported game flow, and text fits the GBA UI.

### Milestone C — regional structure
1. Replace the main progression with an original Kanto-focused campaign.
2. Plan Johto and Hoenn as postgame regions.
3. Define map connectivity, fly points, healing locations, encounter tables, and progression gates.
4. Write original dialogue and quest logic.

Acceptance: every region is reachable through a tested progression path, with no softlocks.

### Milestone D — battle rules and data expansion
1. Add species and forms using legally usable data/assets or original replacements.
2. Add moves and abilities with documented behavior.
3. Add trainer parties and encounter data.
4. Implement the requested IV/EV rules behind centralized validation functions.
5. Test player-owned and opponent Pokémon through the same battle-stat calculation path.

Acceptance: automated tests cover valid/invalid EV distributions, battle stat calculation, save/load, and trainer battles.

### Milestone E — content and quality assurance
1. Add original characters and story content. Use third-party anime characters, names, music, or artwork only when permission/licensing permits; otherwise create original equivalents.
2. Test maps, scripts, battles, shops, events, and save compatibility.
3. Run emulator and hardware-oriented smoke tests where possible.
4. Create release notes and a BPS patch only after the build is stable.

Acceptance: a clean playthrough test has no progression-blocking bugs and the patch applies only to the verified base revision.

## 4. Requested gameplay rules — implementation notes

### Perfect IVs
The requested default is 31 IVs in each stat for all generated Pokémon. The implementation must cover wild encounters, gifts, eggs (if enabled), static encounters, and trainer parties. Any intentional exception must be explicitly documented.

### EV distribution
The requested custom rule is up to 252 EVs in each of three chosen stats (756 total). This differs from the standard Pokémon total-EV cap. The change must be applied consistently to:
- Pokémon owned by the player;
- opposing trainer Pokémon;
- generated and scripted Pokémon;
- save/load and summary screens;
- EV-awarding and EV-editing interfaces.

Do not implement this by changing only the menu display. Centralize validation and stat calculations, then add tests for edge cases. The exact UI flow for editing EVs is a design task and should not silently grant unrestricted editing during competitive/story battles.

## 5. Data organization proposal

Keep project-authored data and documentation separate from upstream engine files:
- `docs/`: design, technical decisions, test plans, localization guide.
- `data/project/`: project-specific species, move, ability, trainer, and encounter definitions in formats supported by the selected upstream build.
- `tools/`: project-owned validation and patch scripts.
- `tests/`: automated checks and test fixtures.
- `assets/project/`: only original or appropriately licensed assets.

Do not add a binary ROM, BIOS, copyrighted soundtrack, or unlicensed artwork to the repository.

## 6. Current status

Completed:
- Initial project README committed.
- GitHub write access verified by a successful repository commit.
- Project requirements and an initial technical roadmap recorded.

Not yet completed:
- Upstream source import or fork.
- Toolchain setup and baseline compilation.
- Spanish localization implementation.
- Kanto/Johto/Hoenn map and story implementation.
- Custom battle-rule code.
- In-game testing.
- BPS patch generation.

This status is intentionally explicit: documentation is not a playable build.