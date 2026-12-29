#!/bin/bash
# update.sh <set up folder of the public version> <new kit.zip> <work folder>: rules C53, C78 and C83. Heavy: through shared/pool.py.
#  1. a copy of the old install: a card save loaded, a saved state made, a setting changed (volume 80);
#  2. the new kit unzipped over it, "Generate & rebuild", Play: the new game, the card load; its code compared with the new folder's (C53).
#     The HD pack made by the old version must be kept untouched (same HD tool since 0.2.1); then in the updated folder: the old saved state, a new state with HD on
#     loaded in a new run, the picture of the guide's scene and the HD counts (kit.sh hd).
#  3. the new kit set up in a new folder: its code compared with the updated folder's (C53).
# The long test with speed and sound runs afterwards, alone, on the updated folder: kit.sh soak <work folder>/over 20.
source "$(dirname "$0")/env.sh"; OLD="$(cd "$1" && pwd)"; Z="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"; T="$3"
[ -e "$T" ] && { echo "$T exists"; exit 2; }
mkdir -p "$T"; T="$(cd "$T" && pwd)"; L="$T/logs"; mkdir -p "$L" logs/shots; CUE="$W/$(ls ISO/*.cue | head -1)"
eval "$(sed -n '/^PORT=/,/^case "\$MODE" in/p' tools/run/kit.sh | sed '$d')"          # open_kit, setup_script, play, own_port, route: one copy
command -v caffeinate >/dev/null && { caffeinate -u -t 5; caffeinate -d -i -w $$ & }
pack() { local p="$1/build-release/mods/texture-packs/SLUS-00885-dualpass"; echo "$(stat -f %m "$p/made.txt") $(ls "$p/replacements" | wc -l | tr -d ' ')"; }
exe() { shasum -a 256 "$1/build-release/Tomb_Raider_The_Last_Revelation" | cut -c1-16; }
ver() { echo "root $(cat "$1/psx_game_version.txt") / built $(cat "$1/build-release/psx_game_version.txt")"; }

echo "== 1. the old install"
K="$T/over"; cp -cR "$OLD" "$K" 2>/dev/null || cp -R "$OLD" "$K"; own_port || exit 1
rm -rf "$K"/saves/openbios/*.pst; sed -i '' 's/^volume = .*/volume = 80/' "$K/build-release/settings.toml"
OLDEXE=$(exe "$K"); OLDPACK=$(pack "$K"); echo "$(ver "$K"), program $OLDEXE"
open_kit before 120 "$(play before)"; route before tools/run/update.py before; stop; sleep 3
find "$K/saves" -type f | sed "s|$K/||"; md5 -q "$K/saves/card1.mcd"

echo "== 2. the new kit unzipped over it, Generate & rebuild, Play"
unzip -oq "$Z" -d "$K" && own_port || exit 1
# the note about the older build takes two lines: the button stays where a first setup has it
again="wait:120;shot:$L/over-1.png;click:374,783;wait:600;shot:$L/over-2.png;click:483,759;wait:600;shot:$L/over-3.png;click:969,820;wait:600"
for i in $(seq 90); do again="$again;wait:600;click:969,820"; done; again="$again;wait:54000"    # the pack is made again before the game starts
open_kit over 2400 "$again" --disc "$CUE"; route over tools/run/update.py card; stop; sleep 3
NOWEXE=$(exe "$K"); echo "after the rebuild: $(ver "$K"), program $NOWEXE (old one: $OLDEXE)"; [ "$NOWEXE" != "$OLDEXE" ] || { echo "FAILED: still the old game"; exit 1; }
P=build-release/mods/texture-packs/SLUS-00885-dualpass
head -2 "$K/$P/made.txt"; [ "$(pack "$K")" = "$OLDPACK" ] || { echo "FAILED: the HD pack of the old version was touched: $OLDPACK -> $(pack "$K")"; exit 1; }
echo "HD pack of the old version kept: $(pack "$K") (date of made.txt, pictures)"
echo "== the old saved state, then HD with a state of the new version"
open_kit state 120 "$(play state)"; route state tools/run/update.py after; stop; sleep 3
open_kit hdsave 600 "$(play hdsave)"; route hdsave tools/run/update.py hdsave; stop; sleep 3
open_kit hdload 600 "$(play hdload)"; route hdload tools/run/update.py hdload; stop; sleep 3
KIT_ENV=PSX_X_DEBUG_PAUSE=1 open_kit halo 600 "$(play halo)"; route halo tools/run/hdtake.py halo "$T/halo"; stop; sleep 3
grep '^volume' "$K/build-release/settings.toml"; md5 -q "$K/saves/card1.mcd"
bash tools/run/kit.sh hd "$T/over" || exit 1; cp logs/hd-scenes.json "$T/hd-scenes.json"
echo "== 3. the new kit in a new folder"
K="$T/new"; mkdir -p "$K"; unzip -q "$Z" -d "$K"; own_port || exit 1
open_kit setup 2400 "$(setup_script setup)" --disc "$CUE"; stop; sleep 3
echo "$(ver "$K"), program $(exe "$K")"; ls "$K"/generated/SLUS_008.85_dispatch.c | sed "s|$K/||"
same() {                            # the code of a program, without what a folder's name or the build's time changes
  echo "text $(size -m "$1/build-release/Tomb_Raider_The_Last_Revelation" | awk '/__text/ {print $3; exit}'), symbols $(nm -j "$1/build-release/Tomb_Raider_The_Last_Revelation" | sort | shasum | cut -c1-12), codegen $("$1/build-release/overlay_toolchain/psxrecomp-game" --codegen-hash 2>/dev/null | tail -1)"
}
echo "updated folder: $(same "$T/over")"; echo "new folder:     $(same "$K")"
echo "UPDATE TEST DONE"
