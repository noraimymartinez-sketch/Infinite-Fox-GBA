#!/usr/bin/env bash
# Prepare a separate, pinned upstream working copy. This does not modify this repo.
set -euo pipefail

UPSTREAM_URL="https://github.com/rh-hideout/pokeemerald-expansion.git"
PINNED_COMMIT="2821e2c716f1052d1b58e3b8180cd43a30b8b103"
DESTINATION="${1:-$HOME/Infinite-Regions-upstream}"

if ! command -v git >/dev/null 2>&1; then
  echo "ERROR: Git is required. Install Git before continuing." >&2
  exit 1
fi

if [ -e "$DESTINATION" ] && [ ! -d "$DESTINATION/.git" ]; then
  echo "ERROR: Destination exists but is not a Git repository: $DESTINATION" >&2
  exit 1
fi

if [ ! -d "$DESTINATION/.git" ]; then
  git clone --filter=blob:none "$UPSTREAM_URL" "$DESTINATION"
fi

git -C "$DESTINATION" fetch --filter=blob:none origin master
ACTUAL="$(git -C "$DESTINATION" rev-parse HEAD)"
if [ "$ACTUAL" != "$PINNED_COMMIT" ]; then
  echo "ERROR: The cloned upstream branch is not at the pinned commit."
  echo "Expected: $PINNED_COMMIT"
  echo "Actual:   $ACTUAL"
  echo "Refusing to switch to an unavailable or incomplete commit object."
  exit 1
fi

ACTUAL="$(git -C "$DESTINATION" rev-parse HEAD)"
if [ "$ACTUAL" != "$PINNED_COMMIT" ]; then
  echo "ERROR: Upstream checkout does not match the pinned commit." >&2
  exit 1
fi

echo "Upstream checkout prepared at: $DESTINATION"
echo "Pinned commit: $ACTUAL"
echo "No ROM was downloaded, copied, or uploaded."
echo "Next: review upstream installation prerequisites and license notices."
echo "A clean build has NOT been run by this script."
