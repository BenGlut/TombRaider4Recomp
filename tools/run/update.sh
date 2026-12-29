#!/bin/bash
# update.sh <set up folder of the public version> <new kit.zip> <work folder>: rules C53, C78 and C83. Heavy: through shared/pool.py.
#  1. a copy of the old install: a card save loaded, a saved state made, a setting changed (volume 80);
#  2. the new kit unzipped over it and Play: does the new game run, or still the old one?
#  3. the new kit set up in a new folder, the saves and settings copied over: state and card loaded, then five minutes of Angkor Wat.
source "$(dirname "$0")/env.sh"; OLD="$(cd "$1" && pwd)"; Z="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"; T="$3"
[ -e "$T" ] && { echo "$T exists"; exit 2; }
mkdir -p "$T"; T="$(cd "$T" && pwd)"; L="$T/logs"; mkdir -p "$L" logs/shots; CUE="$W/$(ls ISO/*.cue | head -1)"
eval "$(sed -n '/^PORT=/,/^case "\$MODE" in/p' tools/run/kit.sh | sed '$d')"          # open_kit, setup_script, play, own_port, route: one copy
command -v caffeinate >/dev/null && { caffeinate -u -t 5; caffeinate -d -i -w $$ & }
exe() { shasum -a 256 "$1/build-release/Tomb_Raider_The_Last_Revelation" | cut -c1-16; }
ver() { echo "root $(cat "$1/psx_game_version.txt") / built $(cat "$1/build-release/psx_game_version.txt")"; }

echo "== 1. the old install"
K="$T/over"; cp -cR "$OLD" "$K" 2>/dev/null || cp -R "$OLD" "$K"; own_port || exit 1
rm -rf "$K"/saves/openbios/*.pst; sed -i '' 's/^volume = .*/volume = 80/' "$K/build-release/settings.toml"
OLDEXE=$(exe "$K"); echo "$(ver "$K"), program $OLDEXE"
open_kit before 120 "$(play before)"; route before tools/run/update.py before; stop; sleep 3
find "$K/saves" -type f | sed "s|$K/||"; md5 -q "$K/saves/card1.mcd"

echo "== 2. the new kit unzipped over it"
unzip -oq "$Z" -d "$K"
open_kit over 180 "$(play over)"; route over tools/run/update.py card; stop; sleep 3
grep -m2 -E 'forwarding|product build' -A1 "$L/over.log" | cut -c1-160
echo "after Play: $(ver "$K"), program $(exe "$K") (old one: $OLDEXE)"

echo "== 3. the new kit in a new folder, saves and settings copied"
K="$T/new"; mkdir -p "$K"; unzip -q "$Z" -d "$K"; own_port || exit 1
open_kit setup 2400 "$(setup_script setup)" --disc "$CUE"; stop; sleep 3
echo "$(ver "$K"), program $(exe "$K")"; ls "$K"/generated/SLUS_008.85_dispatch.c | sed "s|$K/||"
mkdir -p "$K/saves" && cp -R "$T/over/saves/." "$K/saves/"; [ -d "$T/over/build-release/saves" ] && cp -R "$T/over/build-release/saves/." "$K/build-release/saves/"
cp "$T/over/build-release/settings.toml" "$K/build-release/settings.toml"; own_port
open_kit state 120 "$(play state)"; route state tools/run/update.py after; stop; sleep 3
open_kit card 120 "$(play card)"; route card tools/run/update.py card; stop; sleep 3
grep '^volume' "$K/build-release/settings.toml"; md5 -q "$K/saves/card1.mcd"
echo "== five minutes"
open_kit soak 120 "$(play soak)"; route soak tools/run/soak.py 5; stop
echo "UPDATE TEST DONE"
