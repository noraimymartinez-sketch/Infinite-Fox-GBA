# Local beta BPS build workflow

## Honest status

The first project-specific C patch is now listed in patches/beta/series: 0001-region-state-foundation.patch. It adds an eight-region runtime registry, starts with Kanto unlocked, and initializes it from the Emerald main-menu startup path. The state is RAM-only in this milestone; it is not saved across power cycles, and it does not yet move the player between maps. The builder still refuses to create a BPS until the patched engine compiles and a compatible local base ROM is verified.

## Requirements

- Your own legally obtained compatible Pokémon Emerald USA Rev 1 base ROM.
- Its SHA-256 verified against a trusted compatibility reference. Do not guess or reuse a hash from another revision.
- The pinned upstream checkout at commit 2821e2c716f1052d1b58e3e8180cd43a30b8b103.
- The ARM build dependencies listed in UPSTREAM-BUILD-REQUIREMENTS.md.
- At least one reviewed project engine patch listed in patches/beta/series.

## Prepare the engine

    bash tools/prepare_upstream.sh

## Build the beta

    tools/build_beta_bps.sh \
      --base-rom /path/to/your/emerald_usa_rev1.gba \
      --base-sha256 YOUR_VERIFIED_SHA256 \
      --output dist/infinite-regions-beta.bps

The script verifies the base ROM digest and upstream commit, checks and applies every listed patch, builds the target, creates the BPS, validates its CRCs, and reconstructs the target byte-for-byte. The GitHub Actions readiness workflow now applies the first project patch and compiles the patched Emerald engine, rather than compiling only an untouched baseline. It also writes a JSON manifest containing hashes and file sizes. Base and target ROM images are never uploaded or distributed.

## Beta QA loop

1. Preserve the commit SHA and generated manifest for every beta.
2. Apply the BPS to a clean copy of the exact base revision.
3. Confirm that the result matches the built target (the builder performs an internal round-trip check).
4. Test boot, new game, save/load, maps, encounters, and battles in an emulator.
5. Record each defect with reproduction steps, expected result, actual result, and logs.
6. Fix source/patches, rebuild, and generate a new beta.

## Current integration blocker

The experimental FRLG hybrid is blocked by 96 collisions between FRLG and Emerald variable IDs. Do not import all FRLG scripts or create aliases blindly. The beta uses Emerald as its foundation. SaveBlock3 persistence and the guarded warp-preparation hook are now authored; compile and emulator save/load verification remain required. Next, add a Kanto map blockout with original scripts and attach the new trainers to map objects. Do not import all FRLG scripts or create aliases blindly.
