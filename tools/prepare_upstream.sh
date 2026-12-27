#!/usr/bin/env bash
# Clone the advertised upstream branch and refuse to proceed unless it is the pinned revision.
set -euo pipefail

UPSTREAM_URL="https://github.com/rh-hideout/pokeemerald-expansion.git"
PINNED_COMMIT="2821e2c716f1052d1b58e3e8180cd43a30b8b103"
DESTINATION="${1:-$HOME/Infinite-Regions-upstream}"
MARKER="$DESTINATION/.infinite-regions-upstream-commit"

command -v git >/dev/null 2>&1 || { echo "ERROR: Git is required." >&2; exit 1; }

if [ -e "$DESTINATION" ]; then
  if [ -f "$MARKER" ] && [ "$(cat "$MARKER")" = "$PINNED_COMMIT" ] && [ -d "$DESTINATION/.git" ]; then
    echo "Pinned upstream checkout is already prepared at: $DESTINATION"
    exit 0
  fi
  echo "ERROR: Destination exists but is not a verified pinned checkout: $DESTINATION" >&2
  echo "Move it aside or choose another destination; this script will not overwrite it." >&2
  exit 1
fi

mkdir -p "$DESTINATION"
git -C "$DESTINATION" init
git -C "$DESTINATION" remote add origin "$UPSTREAM_URL"
git -C "$DESTINATION" fetch --no-tags --depth=1 origin "$PINNED_COMMIT"
git -C "$DESTINATION" checkout --detach FETCH_HEAD
ACTUAL="$(git -C "$DESTINATION" rev-parse HEAD)"
if [ "$ACTUAL" != "$PINNED_COMMIT" ]; then
  echo "ERROR: Retrieved upstream revision does not match the pin." >&2
  echo "Expected: $PINNED_COMMIT" >&2
  echo "Actual:   $ACTUAL" >&2
  exit 1
fi
printf '%s\n' "$PINNED_COMMIT" > "$MARKER"

test -s "$DESTINATION/Makefile"
test -s "$DESTINATION/tools/mapjson/mapjson.cpp"

echo "Upstream checkout prepared at: $DESTINATION"
echo "Pinned source revision: $ACTUAL"
echo "No ROM was downloaded, copied, or uploaded."
echo "A clean build has NOT been run by this script."
