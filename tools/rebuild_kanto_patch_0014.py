#!/usr/bin/env python3
"""Rebuild Kanto patch 0014 against the exact cumulative state after 0013."""
from pathlib import Path
import subprocess
import sys

root = Path(sys.argv[1]).resolve()
def read(rel):
    return (root / rel).read_text()
def write(rel, value):
    (root / rel).write_text(value)

# The original patch is applied with --reject by the workflow. Repair only
# the context differences proven by the cumulative 0001-0013 snapshot.
p = "include/constants/opponents.h"
s = read(p)
rej = read(p + ".rej").splitlines()
adds = "\n".join(x[1:] for x in rej if x.startswith("+") and not x.startswith("+++"))
needle = "#if IS_FRLG\n#define TRAINERS_COUNT"
assert adds and needle in s
write(p, s.replace(needle, adds + "\n" + needle, 1))
Path(str(root / p) + ".rej").unlink()

p = "data/maps/map_groups.json"
s = read(p)
old = '    "BillSeaCottage_InfiniteRegions"'
names = ["Route5_InfiniteRegions","Route6_InfiniteRegions","VermilionCity_InfiniteRegions",
"UndergroundPathNorthEntrance_InfiniteRegions","UndergroundPathNorthSouthTunnel_InfiniteRegions",
"UndergroundPathSouthEntrance_InfiniteRegions","VermilionGym_InfiniteRegions",
"SSAnne1FCorridor_InfiniteRegions","SSAnne2FCorridor_InfiniteRegions",
"SSAnneB1FCorridor_InfiniteRegions","SSAnneDeck_InfiniteRegions",
"SSAnneCaptainsOffice_InfiniteRegions","SSAnneKitchen_InfiniteRegions",
"VermilionPokemonCenter_InfiniteRegions","VermilionMart_InfiniteRegions",
"VermilionFanClub_InfiniteRegions","VermilionFishingHouse_InfiniteRegions"]
assert old in s
write(p, s.replace(old, old + ",\n" + ",\n".join('    "' + n + '"' for n in names), 1))
Path(str(root / p) + ".rej").unlink()

p = "data/maps/CeruleanCity_InfiniteRegions/map.json"
s = read(p)
old = '    { "map": "MAP_INFINITE_REGIONS_ROUTE4", "offset": 10, "direction": "left" }'
assert old in s
write(p, s.replace(old, old + ',\n    { "map": "MAP_INFINITE_REGIONS_ROUTE5", "offset": 0, "direction": "down" }', 1))
Path(str(root / p) + ".rej").unlink()

p = "src/data/trainers.party"
rej = read(p + ".rej").splitlines()
adds = "\n".join(x[1:] for x in rej if x.startswith("+") and not x.startswith("+++"))
assert adds and "TRAINER_LT_SURGE_KANTO_GYM" in adds
write(p, read(p).rstrip() + "\n\n" + adds.rstrip() + "\n")
Path(str(root / p) + ".rej").unlink()

p = "include/global.h"
s = read(p)
old = "    u8 infiniteRegionsTrainerFlags[TRAINER_FLAGS_EXTENDED_BYTES];\n}; /* max size 1624 bytes */"
new = "    u8 infiniteRegionsTrainerFlags[TRAINER_FLAGS_EXTENDED_BYTES];\n    u8 infiniteRegionsEventFlagsExtended[8][7];\n}; /* max size 1680 bytes */"
assert old in s
write(p, s.replace(old, new, 1))
Path(str(root / p) + ".rej").unlink()

p = "src/infinite_regions/region_state.c"
s = read(p)
assert "#define INFINITE_REGIONS_SAVE_VERSION 2" in s
write(p, s.replace("#define INFINITE_REGIONS_SAVE_VERSION 2", "#define INFINITE_REGIONS_SAVE_VERSION 3", 1))
Path(str(root / p) + ".rej").unlink()

p = "src/party_menu.c"
s = read(p)
assert '#include "field_move.h"' in s
write(p, s.replace('#include "field_move.h"', '#include "field_move.h"\n#include "infinite_regions/region_state.h"', 1))
Path(str(root / p) + ".rej").unlink()

p = "include/config/pokemon.h"
s = read(p)
assert "#define P_CAN_FORGET_HIDDEN_MOVE         FALSE" in s
write(p, s.replace("#define P_CAN_FORGET_HIDDEN_MOVE         FALSE", "#define P_CAN_FORGET_HIDDEN_MOVE         TRUE", 1))
Path(str(root / p) + ".rej").unlink()

# Pallet Town already has the laboratory warp from patch 0006. Preserve it;
# do not duplicate or replace the existing event.
Path(root / "data/maps/PalletTown_InfiniteRegions/map.json.rej").unlink(missing_ok=True)

remaining = list(root.rglob("*.rej"))
if remaining:
    raise SystemExit("Unresolved rejects: " + ", ".join(str(x) for x in remaining))
subprocess.run(["git", "-C", str(root), "diff", "--check"], check=True)
print("Repaired patch 0014 against the exact cumulative pre-0014 source.")
