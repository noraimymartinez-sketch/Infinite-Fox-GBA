#!/usr/bin/env bash
# Download the exact pinned upstream source archive into a separate working copy.
# GitHub's upload-pack may refuse fetching an old unadvertised SHA; archive URLs are SHA-addressed.
set -euo pipefail

UPSTREAM_REPOSITORY="https://github.com/rh-hideout/pokeemerald-expansion"
PINNED_COMMIT="2821e2c716f1052d1b58e3e8180cd43a30b8b103"
DESTINATION="${1:-$HOME/Infinite-Regions-upstream}"
MARKER="$DESTINATION/.infinite-regions-upstream-commit"

for command in curl tar; do
  if ! command -v "$command" >/dev/null 2>&1; then
    echo "ERROR: $command is required." >&2
    exit 1
  fi
done

if [ -e "$DESTINATION" ]; then
  if [ -f "$MARKER" ] && [ "$(cat "$MARKER")" = "$PINNED_COMMIT" ]; then
    echo "Pinned upstream source is already prepared at: $DESTINATION"
    exit 0
  fi
  echo "ERROR: Destination exists but is not a verified pinned source archive: $DESTINATION" >&2
  echo "Move it aside or choose another destination; this script will not overwrite it." >&2
  exit 1
fi

TMP_ARCHIVE="$(mktemp)"
TMP_DIR="$(mktemp -d)"
cleanup() { rm -f "$TMP_ARCHIVE"; rm -rf "$TMP_DIR"; }
trap cleanup EXIT

curl --fail --location --retry 3 "$UPSTREAM_REPOSITORY/archive/$PINNED_COMMIT.tar.gz" -o "$TMP_ARCHIVE"
tar -xzf "$TMP_ARCHIVE" --strip-components=1 -C "$TMP_DIR"
printf '%s\n' "$PINNED_COMMIT" > "$TMP_DIR/.infinite-regions-upstream-commit"

test -s "$TMP_DIR/Makefile"
test -s "$TMP_DIR/tools/mapjson/mapjson.cpp"
mkdir -p "$(dirname "$DESTINATION")"
mv "$TMP_DIR" "$DESTINATION"

echo "Upstream source archive prepared at: $DESTINATION"
echo "Pinned source revision: $PINNED_COMMIT"
echo "No ROM was downloaded, copied, or uploaded."
echo "Next: review upstream installation prerequisites and build requirements."
echo "A clean build has NOT been run by this script."
