#!/usr/bin/env bash
# Clone the advertised upstream branch and refuse to proceed unless it is the pinned revision.
set -euo pipefail

UPSTREAM_URL="https://github.com/rh-hideout/pokeemerald-expansion.git"
PINNED_COMMIT="2055c608d21511b5937f73c437a899497ea6ff08"
DESTINATION="${1:-$HOME/Infinite-Regions-upstream}"
MARKER="$DESTINATION/.infinite-regions-upstream-commit"

command -v git >/dev/null 2>&1 || { echo "ERROR: Git is required." >&2; exit 1; }

if [ -e "$DESTINATION" ]; then
  if [ -f "$MARKER" ] && [ "$(cat "$MARKER")" = "$PINNED_COMMIT" ] && [ -d "$DESTINATION/.git" ]; then
    ACTUAL="$(git -C "$DESTINATION" rev-parse HEAD)"
    if [ "$ACTUAL" = "$PINNED_COMMIT" ]; then
      echo "Pinned upstream checkout is already prepared at: $DESTINATION"
      exit 0
    fi
  fi
  echo "ERROR: Destination exists but is not a verified pinned checkout: $DESTINATION" >&2
  echo "Move it aside or choose another destination; this script will not overwrite it." >&2
  exit 1
fi

git clone --no-checkout "$UPSTREAM_URL" "$DESTINATION"
git -C "$DESTINATION" checkout --detach "$PINNED_COMMIT"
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
