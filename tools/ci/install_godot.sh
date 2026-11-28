#!/usr/bin/env bash
# Installs the course's Godot version on a Linux CI runner and verifies its checksum.
set -euo pipefail
VERSION="${GODOT_VERSION:-4.7.2}"
DIR="$HOME/godot"
BIN="$DIR/Godot_v${VERSION}-stable_linux.x86_64"
if [ -x "$BIN" ]; then echo "Godot $VERSION already cached"; else
  mkdir -p "$DIR" && cd "$DIR"
  BASE="https://github.com/godotengine/godot/releases/download/${VERSION}-stable"
  ZIP="Godot_v${VERSION}-stable_linux.x86_64.zip"
  curl -sSL -o "$ZIP" "$BASE/$ZIP"
  curl -sSL -o SHA512-SUMS.txt "$BASE/SHA512-SUMS.txt"
  grep " $ZIP\$" SHA512-SUMS.txt | sha512sum -c -
  unzip -q -o "$ZIP" && rm "$ZIP"
  chmod +x "$BIN"
fi
echo "GODOT_BIN=$BIN" >> "${GITHUB_ENV:-/dev/null}"
"$BIN" --headless --version
