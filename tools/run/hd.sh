#!/bin/bash
# hd.sh [level file numbers]: makes the HD pack (those level files only, or the whole disc without one), turns the mod on, plays to Angkor
# Wat with hd.py. The pack is game artwork: it stays in work/.
source "$(dirname "$0")/env.sh"
H="$(cd "$(dirname "$0")/../.." && pwd)"; A="$HOME/RecompWorker/_shared/realesrgan-ncnn-vulkan-20220424"
P=build-release/mods/texture-packs/SLUS-00885-dualpass; rm -rf "$P"; mkdir -p "$P" logs
S=$SECONDS
TR4_HD_LEVELS="$*" /usr/bin/time -l "$PY" "$H/tools/assets/tr4_hdpack.py" ISO/*USA*.cue --out "$P" --ai "$A" > logs/hdpack.txt 2>&1 || { tail -20 logs/hdpack.txt; exit 1; }
grep -E "maximum resident" logs/hdpack.txt; echo "pack: $((SECONDS - S)) s, $(du -sm "$P" | cut -f1) MB, $(ls "$P/replacements" | wc -l | tr -d ' ') pictures"; grep -E "HD pictures|pass 2|left out" logs/hdpack.txt | tail -4
printf 'format_version = 2\n\n[[package]]\nid = "tr4.hd-textures"\nversion = "1.0.0"\n\n[[feature]]\npackage_id = "tr4.hd-textures"\nid = "hd-textures"\nenabled = true\n' > build-release/mods/state.toml
[ -n "$NOHD" ] && rm -f build-release/mods/state.toml       # the same route without the mod, for the speed
tools/run/run.sh build-release tools/run/hd.py; rc=$?
rm -f build-release/mods/state.toml
exit $rc
