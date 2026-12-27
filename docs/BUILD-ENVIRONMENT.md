# Build environment

The upstream source is kept in a separate local checkout at `$HOME/Infinite-Regions-upstream` by default. Run `bash tools/prepare_upstream.sh` from the project repository to create or verify it.

The pinned upstream commit is `2821e2c716f1052d1b58e3b8180cd43a30b8b103`.

See [UPSTREAM-BUILD-REQUIREMENTS.md](UPSTREAM-BUILD-REQUIREMENTS.md) for the verified toolchain requirements and build commands. The upstream INSTALL.md specifies `make` and names the resulting file `pokeemerald.gba`. Do not assume a separate `baserom.gba` is required by this pinned build.

The checkout remains separate from this project. No upstream source, ROM image, or copyrighted asset is copied into this repository by the preparation script.
