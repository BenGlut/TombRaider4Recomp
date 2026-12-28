#!/bin/bash
# names.sh: the HD mod on with a one-picture stand-in pack, then names.py; the list of dumped names goes to logs/dump-names.txt.
source "$(dirname "$0")/env.sh"
P=build-release/mods/texture-packs/SLUS-00885-dualpass; rm -rf "$P"; mkdir -p "$P/replacements"
"$PY" -I -c 'import sys,struct,zlib
c=lambda t,d: struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d))
open(sys.argv[1],"wb").write(b"\x89PNG\r\n\x1a\n"+c(b"IHDR",struct.pack(">IIBBBBB",4,4,8,6,0,0,0))+c(b"IDAT",zlib.compress((b"\0"+bytes(16))*4))+c(b"IEND",b""))' \
  "$P/replacements/texupload-P4-0000000000000000-0000000000000000-64x256-0-0-4x4-P0-15.png"
printf 'format_version = 2\n\n[[package]]\nid = "tr4.hd-textures"\nversion = "1.0.0"\n\n[[feature]]\npackage_id = "tr4.hd-textures"\nid = "hd-textures"\nenabled = true\n' > build-release/mods/state.toml
tools/run/run.sh build-release tools/run/names.py; rc=$?
rm -f build-release/mods/state.toml
ls "$P/dumps" 2>/dev/null > logs/dump-names.txt; wc -l < logs/dump-names.txt
rm -rf "$P"
exit $rc
