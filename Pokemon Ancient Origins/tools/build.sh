#!/usr/bin/env bash
# Applies the project layer, validates the Pokédex and compiles the ROM.
#   tools/build.sh /path/to/pokeemerald-expansion
set -euo pipefail
base="$(cd "${1:?usage: tools/build.sh /path/to/pokeemerald-expansion}" && pwd)"
here="$(cd "$(dirname "$0")/.." && pwd)"
for t in arm-none-eabi-gcc make python3 git; do command -v "$t" >/dev/null || { echo "missing tool: $t" >&2; exit 1; }; done
python3 "$here/tools/apply.py" "$base"
python3 "$here/tools/validate_dex.py" "$base" --report "$here/docs/POKEDEX.md"
make -C "$base" firered -j"$(nproc)"
echo "ROM: $base/pokefirered.gba"
