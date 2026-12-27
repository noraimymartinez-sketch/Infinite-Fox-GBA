# Build environment and upstream preparation

## Why this is separate

The project repository currently contains project-owned specifications, validators,
and tests. It does not contain the upstream game engine. Keep the upstream checkout
separate until its licensing and integration plan are reviewed.

Upstream reference:
- Repository: https://github.com/rh-hideout/pokeemerald-expansion
- Reviewed commit: `2821e2c716f1052d1b58e3b8180cd43a30b8b103`
- Build instructions: https://github.com/rh-hideout/pokeemerald-expansion/blob/2821e2c716f1052d1b58e3b8180cd43a30b8b103/INSTALL.md

## Prepare a pinned source checkout

On a Linux, macOS, or WSL2 development environment with Git installed, run
from the project repository:

```sh
bash tools/prepare_upstream.sh
```

An optional destination can be supplied:

```sh
bash tools/prepare_upstream.sh "$HOME/Infinite-Regions-upstream"
```

The script clones the upstream Git repository separately and checks out the
reviewed commit in detached mode. It does not copy upstream files into this
project and does not download or upload a game ROM.

## Build requirements

The upstream INSTALL guide lists the OS-specific toolchain requirements and
documents the `make` build command. Use that guide for the exact dependencies
for the chosen operating system. Android is suitable for repository review,
but it is not the recommended environment for compiling this C/GBA project.

A build must not be claimed successful until the upstream prerequisites are
installed and the build command completes in the actual checkout. Any required
base-game data must remain local to the developer and must not be committed.

## Gate before engine integration

1. Confirm the upstream license and all third-party notices for the exact
   pinned revision.
2. Confirm the base-game revision using a trusted digest reference.
3. Prepare the local toolchain.
4. Run an unmodified baseline build.
5. Record the toolchain, upstream commit, build output, and verification result.
6. Only then begin region/map and battle-system changes.

The preparation script is not a compiler and does not create a ROM or BPS patch.
