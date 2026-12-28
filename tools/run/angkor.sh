#!/bin/bash
# angkor.sh: Angkor Wat with sound, a walk, a save, a new start, the save loaded. Figures in logs/angkor-*.txt, pictures in logs/angkor-*/.
# The test card is set aside first, never deleted.
source "$(dirname "$0")/env.sh"
[ -d saves-test ] && mv saves-test "logs/saves-before-$(date +%Y%m%d-%H%M%S)"
for m in save load; do
  tools/run/run.sh build-release tools/run/angkor.py $m > logs/angkor-$m.txt 2>&1; rc=$?
  cp logs/game.log logs/angkor-$m-game.log; rm -rf logs/angkor-$m; cp -R logs/shots logs/angkor-$m
  grep -v -E '^ *$|look|^psxrecomp|^\[' logs/angkor-$m.txt | cut -c1-600 | tail -20
  [ $rc = 0 ] || exit $rc
done
