#!/bin/bash
# generate.sh: the game's C from the owner's disc (ISO/). Heavy: start it with tools/heavy_lock.sh tombraider4-gen tools/run/generate.sh
set -eo pipefail
source "$(dirname "$0")/env.sh"
"$PY" psxrecomp/psxrecomp_cli.py verify-disc --config "$CONFIG" --project-root . --disc "$CUE" 2>&1 | tee logs/verify.log
"$PY" psxrecomp/psxrecomp_cli.py generate --config "$CONFIG" --project-root . --disc "$CUE" --no-toolchain-download 2>&1 | tee logs/generate.log
echo "GENERATE done"
