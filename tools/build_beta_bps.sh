#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
UPSTREAM_DIR="${INFINITE_REGIONS_UPSTREAM_DIR:-$HOME/Infinite-Regions-upstream}"
BASE_ROM=""
BASE_SHA256=""
OUTPUT="${ROOT}/dist/infinite-regions-beta.bps"
JOBS="${BUILD_JOBS:-2}"
PATCH_SERIES="${ROOT}/patches/beta/series"
usage() {
cat <<'EOF'
Usage:
  tools/build_beta_bps.sh --base-rom /path/to/emerald.gba --base-sha256 <SHA256> [--output file.bps]
The SHA-256 must come from a trusted compatibility reference.
The script applies only patches listed in patches/beta/series.
It refuses to create a misleading vanilla-only BPS when no project engine patches are listed. The upstream source archive must carry the exact pinned revision marker.
EOF
}
while (($#)); do
 case "$1" in
  --base-rom) BASE_ROM="$2"; shift 2 ;;
  --base-sha256) BASE_SHA256="$2"; shift 2 ;;
  --output) OUTPUT="$2"; shift 2 ;;
  -h|--help) usage; exit 0 ;;
  *) echo "Unknown argument: $1" >&2; usage >&2; exit 2 ;;
 esac
done
[[ -n "$BASE_ROM" && -n "$BASE_SHA256" ]] || { usage >&2; exit 2; }
[[ -f "$BASE_ROM" && -s "$BASE_ROM" ]] || { echo "ERROR: Base ROM missing or empty." >&2; exit 1; }
[[ -f "$PATCH_SERIES" ]] || { echo "ERROR: Missing patches/beta/series." >&2; exit 1; }
mapfile -t PATCHES < <(grep -Ev '^[[:space:]]*(#|$)' "$PATCH_SERIES")
(("${#PATCHES[@]}" > 0)) || { echo "ERROR: No project engine patches yet; refusing to package vanilla as Infinite Regions." >&2; exit 1; }
python3 "$ROOT/tools/verify_base_rom.py" "$BASE_ROM" --sha256 "$BASE_SHA256"
EXPECTED="2055c608d21511b5937f73c437a899497ea6ff08"
[[ -f "$UPSTREAM_DIR/.infinite-regions-upstream-commit" ]] || { echo "ERROR: Prepare the pinned upstream source first with bash tools/prepare_upstream.sh." >&2; exit 1; }
ACTUAL="$(cat "$UPSTREAM_DIR/.infinite-regions-upstream-commit")"
[[ "$ACTUAL" == "$EXPECTED" ]] || { echo "ERROR: Wrong upstream source revision marker: $ACTUAL" >&2; exit 1; }
CHECKOUT_HEAD="$(git -C "$UPSTREAM_DIR" rev-parse HEAD)"
[[ "$CHECKOUT_HEAD" == "$EXPECTED" ]] || { echo "ERROR: Upstream Git HEAD does not match the verified marker: $CHECKOUT_HEAD" >&2; exit 1; }
TMP_ROOT="$(mktemp -d)"
WORKTREE_DIR="$TMP_ROOT/upstream"
cleanup() {
  rm -rf "$TMP_ROOT"
}
trap cleanup EXIT
mkdir -p "$WORKTREE_DIR"
cp -a "$UPSTREAM_DIR/." "$WORKTREE_DIR/"
for patch in "${PATCHES[@]}"; do
 PATCH_PATH="$ROOT/patches/beta/$patch"
 [[ -f "$PATCH_PATH" ]] || { echo "ERROR: Missing listed patch: $PATCH_PATH" >&2; exit 1; }
 git -C "$WORKTREE_DIR" apply --check "$PATCH_PATH"
 git -C "$WORKTREE_DIR" apply "$PATCH_PATH"
done
make -C "$WORKTREE_DIR" -j"$JOBS"
TARGET="$WORKTREE_DIR/pokeemerald.gba"
[[ -s "$TARGET" ]] || { echo "ERROR: Build did not produce pokeemerald.gba." >&2; exit 1; }
mkdir -p "$(dirname "$OUTPUT")"
python3 "$ROOT/tools/create_bps_patch.py" --source "$BASE_ROM" --target "$TARGET" --output "$OUTPUT"
python3 - "$BASE_ROM" "$TARGET" "$OUTPUT" "$EXPECTED" "${PATCHES[*]}" <<'PY'
import hashlib, json, pathlib, sys
base, target, patch, upstream, patches = sys.argv[1:]
def digest(path):
 h=hashlib.sha256()
 with open(path,'rb') as f:
  for block in iter(lambda:f.read(1024*1024), b''): h.update(block)
 return h.hexdigest()
manifest={
 "product":"Pokemon Infinite Regions beta BPS",
 "status":"locally_built_and_round_trip_verified",
 "upstream_commit":upstream,
 "base_rom_sha256":digest(base),
 "target_rom_sha256":digest(target),
 "bps_sha256":digest(patch),
 "base_rom_size":pathlib.Path(base).stat().st_size,
 "target_rom_size":pathlib.Path(target).stat().st_size,
 "bps_size":pathlib.Path(patch).stat().st_size,
 "applied_project_patches":patches.split(),
 "rom_files_included":False
}
out=pathlib.Path(patch+".manifest.json")
out.write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
print("Manifest:",out)
print(json.dumps(manifest,indent=2))
PY
echo "BETA BPS CREATED AND VERIFIED: $OUTPUT"
echo "No ROM image was uploaded or distributed."
