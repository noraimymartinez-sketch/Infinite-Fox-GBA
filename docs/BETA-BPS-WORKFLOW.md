# Local beta BPS build workflow

## Honest status

The beta patch series now contains six project-specific patches: an eight-region registry; versioned SaveBlock3 regional progress and guarded warp preparation; two Kanto trainer parties; Pallet Town and Route 1; Emerald map-generator compatibility; and Viridian City plus the Pallet Town laboratory, three Kanto starter choices and a regional travel-guide special. Pallet Town/Route 1/Viridian/lab use temporary Emerald layouts; final Kanto layouts and graphics remain outstanding. CI must apply and compile all six patches and pass the native C save harness; emulator save/load/travel/starter/battle checks are still required. The BPS builder only runs locally against the user's own compatible base ROM and a trusted SHA-256.

## Requirements

- Your own legally obtained compatible Pokémon Emerald USA Rev 1 base ROM.
- Its SHA-256 verified against a trusted compatibility reference. Do not guess or reuse a hash from another revision.
- The pinned upstream checkout at commit 2055c608d21511b5937f73c437a899497ea6ff08.
- The ARM build dependencies listed in UPSTREAM-BUILD-REQUIREMENTS.md.
- At least one reviewed project engine patch listed in patches/beta/series.

## Prepare the engine

    bash tools/prepare_upstream.sh

## Build the beta

    tools/build_beta_bps.sh \
      --base-rom /path/to/your/emerald_usa_rev1.gba \
      --base-sha256 YOUR_VERIFIED_SHA256 \
      --output dist/infinite-regions-beta.bps

The script verifies the base ROM digest and upstream commit, checks and applies every listed patch, builds the target, creates the BPS, validates its CRCs, and reconstructs the target byte-for-byte. The GitHub Actions readiness workflow applies all four project patches and compiles the patched Emerald engine, rather than compiling only an untouched baseline. It also writes a JSON manifest containing hashes and file sizes. Base and target ROM images are never uploaded or distributed.

## Beta QA loop

1. Preserve the commit SHA and generated manifest for every beta.
2. Apply the BPS to a clean copy of the exact base revision.
3. Confirm that the result matches the built target (the builder performs an internal round-trip check).
4. Test boot, new game, save/load, maps, encounters, and battles in an emulator.
5. Record each defect with reproduction steps, expected result, actual result, and logs.
6. Fix source/patches, rebuild, and generate a new beta.

## Current integration blocker

The experimental FRLG hybrid is blocked by 96 collisions between FRLG and Emerald variable IDs. Do not import all FRLG scripts or create aliases blindly. The beta uses Emerald as its foundation. SaveBlock3 persistence, guarded warp preparation, Pallet Town/Route 1 maps and trainer objects are now authored; the new-game entry point now starts in Pallet Town. The maps still use temporary Emerald layouts; compile and emulator verification remain required. Next, wire the travel guide to an interactive destination menu, complete the Oak starter/lab sequence, add the next Kanto city, and verify the save migration. Do not import all FRLG scripts or create aliases blindly.
