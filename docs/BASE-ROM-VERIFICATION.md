# Verifying the local base ROM

Infinite Regions targets Pokémon Emerald USA Rev 1, but the revision must be
verified before any patch is generated. A filename or file size is not proof
of compatibility.

## Safe local check

1. Obtain your own legally acquired base game.
2. Obtain the trusted SHA-256 digest for the exact intended revision from a
   reliable preservation/verification reference.
3. Keep the ROM on your own computer. Do not commit or upload it to this repo.
4. Run:

```sh
python tools/verify_base_rom.py /path/to/your/base.gba --sha256 YOUR_64_CHARACTER_SHA256
```

The tool prints the computed digest and succeeds only on an exact match.
It does not claim that an arbitrary digest is the correct USA Rev 1 digest;
the expected value must be independently confirmed.

## Current limitation

No trusted USA Rev 1 digest has been pinned in this repository yet. Therefore,
this check is a reusable verification mechanism, not proof that a particular
ROM has already been verified. Patch generation must remain blocked until the
correct digest and patch compatibility tests are established.
