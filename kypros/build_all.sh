#!/bin/sh
# Rebuild Pokémon Kypros from the vanilla pokefirered sources.
# Usage: kypros/build_all.sh <vanilla-commit>
# Restores every file outside kypros/ to the vanilla commit, then applies the Kypros pipeline in order.
set -e
cd "$(dirname "$0")/.."
VANILLA=${1:?usage: kypros/build_all.sh <vanilla-commit>}
git diff --name-only "$VANILLA" -- . ':!kypros' | xargs -r git checkout "$VANILLA" --
python3 kypros/rename.py      # Kanto -> Kypros names inside in-game strings
python3 kypros/fixups.py      # overflow rewording, symbol remaps, National Dex
python3 kypros/content.py     # hand-written dialogue, signs, leaders, name presets
python3 kypros/encounters.py  # wild Pokémon theming
python3 kypros/regionmap/build.py   # town map from real terrain
python3 kypros/overworld/route1.py  # ROUTE 1 rebuilt from real terrain (Kouklia -> Pafos)
python3 kypros/overworld/towns.py   # KOUKLIA village + PAFOS city (Ktima + Kato Pafos)
python3 kypros/textwidth.py --limit 200 data/maps/*/text.inc | grep -v STR_VAR || true
make -j"$(nproc)"
