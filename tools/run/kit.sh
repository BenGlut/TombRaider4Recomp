#!/bin/bash
# kit.sh first <kit.zip> <new folder>     the macOS kit as a new player gets it, by clicks in its windows: unzip, open, "Generate & rebuild",
#                                         "Confirm BIOS and Disc", PLAY; Angkor Wat, save, quit, open again, PLAY, load (tools/run/angkor.py).
# kit.sh soak <set up kit folder> [30]    the 30 minutes of a release on that kit: tools/run/soak.py.
# kit.sh hd <set up kit folder>           HD Textures on, PLAY (the launcher makes the pack), the scenes of tools/run/hd.py counted at the
#                                         player's resolution. The AI program already on this machine is put where the tool keeps it.
# Taken from Broken Sword's and Spyro's tools/run/kit.sh (correct a fault there too). The disc is given with --disc at the first opening: the system's
# file window cannot be scripted. Window hidden (SHOW=1: shown). Pictures in logs/kit, which is never emptied by hand: give a new folder each time.
# kit.sh blink <set up kit folder>         HD on: every game frame read, still and walking, for HD pictures that blink (tools/run/blink.py).
# DISC=france in front: the French program of the same kit, with the French disc.
# Heavy: through the queue (shared/pool.py).
source "$(dirname "$0")/env.sh"; MODE="$1"; L="$W/logs/kit/$MODE-$(date +%m%d-%H%M%S)"; CUE="$W/$CUE"; mkdir -p "$L" logs/shots
PORT=4479; busy() { lsof -nP -iTCP:$PORT -sTCP:LISTEN >/dev/null 2>&1; }
free_port() {                       # a compile that the game started can outlive it and keeps the debug port open: wait for it
  local n=0
  while busy && [ $n -lt 300 ]; do sleep 2; n=$((n + 1)); done
  busy && { echo "FAILED: port $PORT stays taken"; exit 1; }; return 0
}
R=""; K=""; stop() { [ -n "$R" ] && { kill $R 2>/dev/null; wait $R 2>/dev/null; }; [ -n "$K" ] && pkill -f "$K/build-release/Tomb_Raider" 2>/dev/null; R=""; }; trap stop EXIT
TOOLS="$(dirname "$(command -v cmake)"):$(dirname "$(command -v ninja)"):$(dirname "$("$PY" -c 'import sys; print(sys.executable)')")"   # where a player's Terminal finds them
HIDE="LNG_TEST_HIDDEN=1 PSX_HIDDEN_WINDOW=1"; [ -n "${SHOW:-}" ] && HIDE=""
open_kit() {                       # open_kit <name> <seconds to wait> <launcher script> [arguments]: what a player's double click does
  local name="$1" limit="$2" script="$3" t; shift 3; free_port; t=$(date +%s)
  ( cd "$K" && exec env -i HOME="$HOME" USER="$USER" TERM=xterm TMPDIR="${TMPDIR:-/tmp}" PSX_VSYNC=0 $HIDE \
      PSX_DEBUG_SERVER=1 PSX_X_INPUT_INJECT_FULL=1 SDL_AUDIO_DRIVER=dummy SDL_AUDIODRIVER=dummy ${KIT_ENV:-} LNG_SCRIPT="$script" \
      zsh -lc 'PATH="$1:$PATH"; shift; e="$1"; shift; exec "./$e" "$@"' kit "$TOOLS" "$EXE" "$@" ) > "$L/$name.log" 2>&1 & R=$!
  while [ $(( $(date +%s) - t )) -lt "$limit" ]; do
    sleep 2
    busy && { echo "$name: the game runs $(( $(date +%s) - t )) s after opening"; return 0; }
    kill -0 $R 2>/dev/null || break
  done
  echo "FAILED: $name: the game did not start"; grep -v audiodiag "$L/$name.log" | tail -15 | cut -c1-200; exit 1
}
play() { echo "wait:120;shot:$L/$1-1.png;click:969,820;wait:54000"; }           # the PLAY button of the launcher
setup_script() { echo "wait:120;shot:$L/$1-1.png;click:374,783;wait:600;shot:$L/$1-2.png;click:483,759;wait:600;shot:$L/$1-3.png;click:969,820;wait:54000"; }
own_port() {                       # the setup starts the game again without our arguments: the tested copy's game.toml names the project's port
  local f
  for f in "$K/$CONFIG" "$K/build-release/$CONFIG"; do [ -f "$f" ] && "$PY" - "$f" $PORT <<'PY'
import re, sys
p = sys.argv[1]; s = open(p).read()
if not re.search(r'(?m)^debug_port\s*=', s):
    s, n = re.subn(r'(?m)^\[runtime\][ \t]*$', '[runtime]\ndebug_port = %s' % sys.argv[2], s, count=1)
    if not n: sys.exit('no [runtime] in ' + p)
    open(p, 'w').write(s)
PY
  done; return 0
}
route() {                          # route <name> <script> <arguments>: drive the running game; its pictures go to the run's folder
  local name="$1" rc; shift; mkdir -p logs/shots "$L/$name"
  CARD_DIR="$K" "$PY" "$@" > "$L/route-$name.log" 2>&1; rc=$?; cp -R logs/shots/. "$L/$name/"
  grep -E "frame [0-9]+ |FAILED|OK|^sound|^unknown|minutes|^host" "$L/route-$name.log" | grep -v look | cut -c1-200 | tail -12; [ $rc = 0 ] || exit $rc
}
case "$MODE" in
first)
  Z="$2"; K="$3"; [ -e "$K" ] && { echo "$K exists"; exit 2; }
  mkdir -p "$K" && unzip -q "$Z" -d "$K" && own_port || exit 1; K="$(cd "$K" && pwd)"
  open_kit open 2400 "$(setup_script open)" --disc "$CUE"
  route save tools/run/angkor.py save; stop; sleep 3
  open_kit again 120 "$(play again)"                            # no --disc: the choice must have been kept
  route load tools/run/angkor.py load; stop
  echo "KIT FIRST DONE: look at the pictures of $L" ;;
hd)
  K="$(cd "$2" && pwd)" && own_port || exit 1
  M="$K/build-release/mods"; P="$M/texture-packs/SLUS-00885-dualpass"; A="$HOME/RecompWorker/_shared/realesrgan-ncnn-vulkan-20220424"
  [ -d "$M" ] || { echo "FAILED: no $M"; exit 1; }
  [ -d "$A" ] && { mkdir -p "$P/tools"; cp -R "$A" "$P/tools/"; }
  printf 'format_version = 2\n\n[[package]]\nid = "tr4.hd-textures"\nversion = "1.0.0"\n\n[[feature]]\npackage_id = "tr4.hd-textures"\nid = "hd-textures"\nenabled = true\n' > "$M/state.toml"
  # the launcher makes the pack before the game starts, in a window that takes the clicks: PLAY is clicked until the game runs
  S="wait:120;shot:$L/hd-1.png;click:969,820;wait:600;shot:$L/hd-2.png"; for i in $(seq 90); do S="$S;wait:600;click:969,820"; done
  T0=$(date +%s); open_kit hd 1800 "$S;wait:54000"; echo "pack and start: $(( $(date +%s) - T0 )) s"
  cat "$P/status.txt"; echo "$(du -sm "$P/replacements" | cut -f1) MB, $(ls "$P/replacements" | wc -l | tr -d ' ') pictures"
  route hd tools/run/hd.py; stop ;;
blink)
  K="$(cd "$2" && pwd)" && own_port || exit 1
  S="wait:120;shot:$L/blink-1.png;click:969,820;wait:600;shot:$L/blink-2.png"; for i in $(seq 30); do S="$S;wait:600;click:969,820"; done   # PLAY again while the launcher still prepares
  KIT_ENV=PSX_X_DEBUG_PAUSE=1 open_kit blink 600 "$S;wait:54000"
  route blink tools/run/blink.py; stop ;;
soak)
  K="$(cd "$2" && pwd)" && own_port || exit 1
  open_kit soak 120 "$(play soak)"
  route soak tools/run/soak.py "${3:-30}"; stop ;;
*) sed -n 2,9p "$0"; exit 2 ;;
esac
