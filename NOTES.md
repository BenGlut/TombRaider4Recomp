# Tomb Raider: The Last Revelation (USA (NTSC)): notes

"Read" means read in the code or on the disc; nothing here was seen in a running game yet, unless it says so.

## Disc

- 1 track, no CD audio.
- Track 1: 737,709,504 bytes, MD5 674fdd6bb93ba69da80c9ddd876222a9, SHA-1 8d5471b876a83bd35399f7cd88fa724081643ff8, CRC-32 9d6b8bd9.
- Serial SLUS-00885, volume SLUS-00885. Program slus_008.85: load 0x00010000, entry 0x0006F328, size 0x99000.

## Code

To be studied: other code files (`tools/study/scan_code.py`), overlays and their load addresses, frame step, pads.

- Overlays known ahead go in `aot/overlays.json` (psxrecomp docs/AOT_SHARDING.md); the build takes it when it is there.
- When one loads below 0x000A9000, the end of the program, `[runtime] overlay_region_floor` in `game.toml` has to be lowered to its address.

## Commands

Heavy jobs go one at a time through `tools/heavy_lock.sh`. Debug port 4479. The disc is read from `ISO/`, which git ignores.
Start one only if the one before ended with 0.

```bash
tools/heavy_lock.sh tombraider4-gen tools/run/generate.sh
tools/heavy_lock.sh tombraider4-build tools/run/build.sh
tools/heavy_lock.sh tombraider4-first tools/run/run.sh build-release tools/run/first_run.py
```
