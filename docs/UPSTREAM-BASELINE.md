# Upstream baseline review

Reviewed upstream files on 2026-12-26:
- `README.md`
- `INSTALL.md`
- Repository: https://github.com/rh-hideout/pokeemerald-expansion
- Branch inspected: `master`

## Findings

1. The upstream project describes itself as a decompilation-based ROM-hack base built on pret's `pokeemerald`; it is not a playable game by itself.
2. The upstream README recommends `pokeemerald-expansion` for ROM-hack development and notes that its multiplayer functionality is not compatible with official Pokémon games.
3. The documented basic build sequence is to clone the repository, enter its directory, and run `make`. A successful build produces `pokeemerald.gba`.
4. Installation requirements vary by operating system. The upstream installation guide provides Linux, Windows/WSL2, macOS, and ChromeOS instructions.
5. The upstream README asks projects using it to credit RHH and optionally identify the version used.

## Consequences for Infinite Regions

- Do not describe the upstream source as an already playable game.
- Pin a specific upstream commit before making project modifications.
- Follow the upstream installation guide for the chosen build environment.
- Verify the exact expected base-ROM revision and extraction procedure from the pinned upstream instructions before attempting a build.
- Keep upstream attribution and third-party notices in the project.
- The user's Android phone can be used to review GitHub files, but compiling this C/GBA project is better delegated to a Linux build environment such as a properly configured cloud CI runner.

## Next engineering action

Import or fork the pinned upstream source into a dedicated project codebase, then obtain a clean baseline build before changing maps, text, species, or battle mechanics. Do not generate a BPS patch until the baseline and target ROM compatibility checks are working.