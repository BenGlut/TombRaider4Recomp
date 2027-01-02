#!/bin/bash
# hd_miss.sh: which textured draws of Angkor Wat find no HD picture (hd_miss.py, the measure build, internal resolution 1x is enough).
source "$(dirname "$0")/env.sh"; OUT="${RUN_OUT:-$W/logs}"
[ -d generated ] || tools/run/generate.sh > "$OUT/miss-generate.txt" 2>&1 || { tail -20 "$OUT/miss-generate.txt"; exit 1; }
tools/run/build.sh measure > "$OUT/miss-build.txt" 2>&1 || { tail -20 "$OUT/miss-build.txt"; exit 1; }
export CUE
CARD_DIR="$W/saves-test" tools/run/run.sh build-measure tools/run/hd_miss.py > "$OUT/miss.log" 2>&1
grep -E "^count|rectangles|ROUTE OK|FAIL|Error|error:" "$OUT/miss.log" | head -40 | cut -c1-200
cp logs/hd-miss.json "$OUT/" 2>/dev/null; cp logs/shots/*.png "$OUT/" 2>/dev/null; grep -q "^ROUTE OK" "$OUT/miss.log"
