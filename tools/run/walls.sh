#!/bin/bash
# walls.sh: what stays original at the start of the HD film (hdtake.py walls, after Tomb Raider 5's probe): the HD pack made again, then logs/walls
# with a picture, walls.json, the dumped textures (game artwork: never committed), the pack's names and why.txt (tools/assets/unnamed.py). Heavy.
source "$(dirname "$0")/env.sh"; F=logs/walls; A="$HOME/RecompWorker/_shared/realesrgan-ncnn-vulkan-20220424"
P=build-release/mods/texture-packs/SLUS-00885-dualpass; rm -rf "$P" $F; mkdir -p "$P" $F
"$PY" tools/assets/tr4_hdpack.py ISO/*USA*.cue --out "$P" --ai "$A" > logs/hdpack.txt 2>&1 || { tail -20 logs/hdpack.txt; exit 1; }
ls "$P/replacements" > $F/hdnames.txt
printf 'format_version = 2\n\n[[package]]\nid = "tr4.hd-textures"\nversion = "1.0.0"\n\n[[feature]]\npackage_id = "tr4.hd-textures"\nid = "hd-textures"\nenabled = true\n' > build-release/mods/state.toml
IR=4x PSX_X_DEBUG_PAUSE=1 tools/run/run.sh build-release tools/run/hdtake.py walls "$W/$F"; rc=$?
rm -f build-release/mods/state.toml
[ -d "$P/dumps" ] && { mv "$P/dumps" $F/dumps; "$PY" tools/assets/unnamed.py $F/dumps $F/hdnames.txt $F/why.txt; }
exit $rc
