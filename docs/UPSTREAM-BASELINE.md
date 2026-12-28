# Upstream baseline review

Reviewed upstream on 2026-12-26:
- Repository: https://github.com/rh-hideout/pokeemerald-expansion
- Default branch: `master`
- Inspected commit: `2821e2c716f1052d1b58e3b8180cd43a30b8b103`
- Commit URL: https://github.com/rh-hideout/pokeemerald-expansion/commit/2821e2c716f1052d1b58e3b8180cd43a30b8b103

## Findings

1. The upstream project describes itself as a Pokémon ROM-hack base based on pret's `pokeemerald` decompilation. It is source code, not a playable game.
2. The basic documented build sequence is to clone the repository, enter its directory, and run `make`. A successful build produces `pokeemerald.gba`.
3. Installation requirements vary by operating system; the upstream installation guide covers Linux, Windows/WSL2, macOS, and ChromeOS.
4. The upstream README requests attribution to RHH and optionally identifying the version used.
5. The GitHub repository metadata currently reports `license: null`. This does not establish a clear open-source license. Before copying, redistributing, or modifying upstream code in a public project, inspect the repository's current license/third-party notices and obtain any permissions required. Do not assume that public visibility alone grants redistribution rights.
6. The upstream repository is large (GitHub metadata reported approximately 535 MB), so importing it through individual file-creation calls is not practical.

## Consequences for Infinite Regions

- Do not describe upstream source as an already playable game.
- This review inspected commit `2821e2c716f1052d1b58e3b8180cd43a30b8b103` as a historical reference. The active integration/build pin is `2055c608d21511b5937f73c437a899497ea6ff08`, shared by `tools/prepare_upstream.sh`, the beta patch workflow, and hybrid-map tooling. Do not substitute the historical review commit for the active pin.
- Follow the pinned upstream installation instructions for the selected build environment.
- Verify the expected base-ROM revision and extraction procedure before attempting a build.
- Preserve upstream attribution and all third-party notices.
- The Android phone can be used to review GitHub files, but compiling this C/GBA project is better handled by a Linux build environment or cloud CI runner.

## Integration status

The upstream source has **not** been imported into this repository. The available GitHub connection can create and update repository files, but the currently exposed actions do not provide a fork/import operation. A full source import requires a supported Git operation or a fork/import performed through GitHub itself.

## Next engineering action

Create a dedicated codebase from the reviewed upstream source using GitHub's fork/import workflow after confirming its licensing and attribution requirements. Then run a clean baseline build before changing maps, text, species, or battle mechanics. Do not generate a BPS patch until the baseline and target ROM compatibility checks work.
