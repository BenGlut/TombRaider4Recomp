# Tomb Raider: The Last Revelation (USA (NTSC)): notes

"Read" means read in the code or on the disc; nothing here was seen in a running game yet, unless it says so.

## Disc

- 1 track, no CD audio.
- The two other discs of the game (ISO/Europe, SLES-02238; ISO/France, SLES-02239) become further programs of this repository after the American one plays.
- Track 1: 737,709,504 bytes, MD5 674fdd6bb93ba69da80c9ddd876222a9, SHA-1 8d5471b876a83bd35399f7cd88fa724081643ff8, CRC-32 9d6b8bd9.
- Serial SLUS-00885, volume SLUS-00885. Program slus_008.85: load 0x00010000, entry 0x0006F328, size 0x99000.

## Code (read on the disc, 2026-12-28; nothing run yet)

- The program (0x10000 to 0xA9000, KUSEG) names `\GAMEWAD.OBJ;1`, `\XA%d.XA;1`, `\FMV%d.FMV;1`. The three discs hold the same 32 files: program, SYSTEM.CNF, GAMEWAD.OBJ, SCRIPT.DAT, one language DAT, 14 XA, 13 FMV.
- `GAMEWAD.OBJ` starts with (offset, size) pairs; 37 of them are level blocks of about 2.2 MB.
- **More code is in every level block**: a head module at its start, `[u32 image size][u32 reloc bytes][image][reloc words, ending 0xFFFFFFFF]` (USA 0x6BA8 / 0x294; Europe and France 0x6EFC / 0x2B8), and a code wad in its last 0x4A080 bytes (36 modules, records of 5 words). Reloc kinds: ABS32, HI16 with its addend, LO16, J26.
- One copy of each for all 37 blocks of a disc: 37 distinct modules, 218,536 bytes (USA), 219,576 (Europe), all reloc lists well formed. Head and wad are the same bytes on the European and French discs, other bytes on the American one.
- Tool: `python3 -I <notes>/shared/study/tr4_modules.py <GAMEWAD.OBJ> [ignored folder]`.
- To find in a running game: where the game loads these modules (they are relocatable) and whether the addresses repeat. That decides between compiling them ahead and leaving them to the runtime compiler, and the value of `[runtime] overlay_region_floor`.
- A program at 0x10000 is refused by the AOT `psx_exe` method (seen on Tomb Raider III): the main program is compiled statically.
- Still to be studied: frame step, pads.

## Saves and text (read on the disc)

- `US.DAT`, `ENGLISH.DAT`, `FRENCH.DAT` are text XOR 0xA5. Save name prefix in them: `BASLUS-00885`, `BESLES-02238`, `BESLES-02239`. Whether the game adds a suffix: not seen; to be read on the card after a save.
- `SCRIPT.DAT` lists 38 level names (`DATA\TITLE` ... `DATA\LIBDEM`); the files themselves are inside GAMEWAD.OBJ.

## Music (read on the disc, not heard yet)

- No CD audio track. XA1.XA to XA14.XA: 8 channels each, 37.8 kHz stereo (USA).

## Commands

Heavy jobs go one at a time through `tools/heavy_lock.sh`. Debug port 4479. The disc is read from `ISO/`, which git ignores.
Start one only if the one before ended with 0. On the Mac minis (rule C69), generate and build are one job, tag `tr4-build` (2026-12-28 on BB8: 4288 functions generated, build done, exit 0; not run yet).

```bash
tools/heavy_lock.sh tombraider4-gen tools/run/generate.sh
tools/heavy_lock.sh tombraider4-build tools/run/build.sh
tools/heavy_lock.sh tombraider4-first tools/run/run.sh build-release tools/run/first_run.py
```

## First run (2026-12-28, BB8, engine 042dc5e4, `tools/run/first_run.py 240 60`)

Films, title, New Game, loading screen, opening cutscene and the first level (Angkor Wat, "Cambodia, 1984") with Lara standing, at
60.6 VBlanks a second (hidden window: not a published speed figure). Unknown dispatches 0; 16.6 million instructions interpreted in 240 s,
so no AOT file is needed yet. The title takes CROSS. Not proven yet: sound, moving, save, load.

## Mission 1 (2026-12-28, SKYNET, `tools/run/angkor.sh`, engine 042dc5e4): proven

- Angkor Wat, 30 s standing: 1,097,682 audible SPU frames, 1,284,465 from the CD (XA), 2 underruns in the save run, 0 after the load.
- Save: SELECT, LEFT (Save), CROSS, first empty slot, "Saved OK"; `BASLUS-00885` is on the card. The first walk forward starts a scene of
  the guide: wait for its end before the inventory.
- New start: title, DOWN (Load Game, there once the card holds a save), CROSS, "Angkor Wat - 0days 0:02:39": Lara is back at the walked
  position (x 5832, z 85976; 5632, 86528 at the start of the level).
- Unknown dispatches 0 in both runs; 24.9 and 11.2 million instructions interpreted.

## Textures (read on the disc and in video memory, 2026-12-28)

A level block of GAMEWAD.OBJ holds, at its offset 0x7000, a header of words: -0x81, then offsets counted from 0x7000. Word 3 is the start of
the level's texture block: 512 KB of raw video memory, 1024 bytes a line, the area x 512..1023, y 0..511 (palettes at x 960..1023, y 222 and
below). Block 3 (Angkor Wat) is identical to video memory on all 512 lines (compared without the palette columns). Word 5 starts a second
512 KB block, not yet looked at. Still to find: the rectangles the game sends (the names the engine asks for) and the face tables (UV, palette,
page).

## 0.1.0: the macOS kit, set up as a new player (2026-12-28, SKYNET)

`tools/run/kit.sh first` then `soak`, kit built from ac6d66b4 with `shared/mac_kit.sh` (SHA-256 053c197e...).

- Unzip, open, "Generate & rebuild", Play: the game ran 110 s after the first opening. Save in Angkor Wat, new start, load: at the walked
  position. 0 sound underruns, unknown dispatches 0.
- 30 minutes in Angkor Wat at normal speed: slowest half minute 59.82 VBlanks a second, 0 underruns, unknown dispatches 0, 222 MB, 37 % of a
  core; Lara got far into the level (pictures looked at). The level was not finished.
- Why the soak heard only 105 s: Angkor Wat's background track (XA file 1, channel 6, from 19:01:39) plays at the start and after a load. The
  first walk starts the guide's words (channel 7, 25:24:42); at their end the game restarts the track (Setfilter, SetLoc, ReadS) and pauses it one
  field later, and nothing plays it again (`tools/run/probe.py`, `tools/run/build.sh measure`). Not checked against the console. Declared as a
  known issue of 0.1.0.
- A kit keeps no sound capture (no diagnostic rings): the film is taken from the development build.


## The end of level 1, and the music after the guide's words (2026-12-28)

- `tools/run/end.py`: at the start of Angkor Wat one byte is written, 0x800A8D7C ("level finished" = next level, 2; current level at
  0x800A8D04). The game loads "The Race for the Iris" itself: loading screen, cutscene, Lara walked, 8.2 s of 10 s of CD sound, unknown
  dispatches 0, underruns 0. The level was not walked to its exit.
- The ambience that stops: the game's player restarts it when the voice ends, then the guide's routine (level code, 0x801CA348) sees the
  track changed and calls S_CDStop (0x80065748), which cuts it. `tools/run/cdtrace.py`, `tools/run/cdwho.py`. Not compared with a console.
- Decided the same day: no patch, the port keeps what the game does. A stop-skipping mod was written, measured (8.1 to 9.8 s of CD sound
  in each 10 s after the guide's words) and removed; it is in the history of the work branch.

## HD textures (0.2.0, 2026-12-29)

- Reader `tools/assets/tr4_textures.py`, pack `tools/assets/tr4_hdpack.py` (both passes of DualPass HD), check in the game `tools/run/hd.sh`
  (`IR=4x` for the player's resolution; without it the script draws at the console's).
- 37 level files in GAMEWAD.OBJ (entries 2..40 except 12 and 31); 43,318 picture names on the USA disc, about 1.2 GB.
- After the pause screen the game sends one page again on its own (64 x 256 words at video memory 832,256): without its own names the view
  lost 11 points (89.7 to 78.7 %). Both uploads are named.
- What stays original: the films, the six legal screens (GAMEWAD entries 41..46, written straight to the screen), and polygons of one flat
  colour (one texel: nothing to enlarge). In Angkor Wat, 337 of the 340 polygons found in no picture of the pack are of that kind.

## Engine commits (2026-12-29)

- Taken in 0.2.1 (engine branch `tr4-0.2.1` = `315e3cd6`): HD pictures come back after a save state is loaded (only for states saved
  by the new build with the pack on); a texture page past the right edge of video memory (`5749b720`).
- 0.3.0 has `cca5b80d` (in `c0a9650d`), the black shadow under Lara seen in Tomb Raider 2. Ours, compared with HD off and on on
  the 0.3.0 kit: the same small reddish spot between her feet, not black.

## HD: opaque black dots on see-through pictures (2026-12-29)

In 0.2.0 the lens flares of the guide's scene have a dotted black rim with HD on. Cause: `tools/assets/dualpass.py`
(`texture_1`) gives alpha 255 to the dots where the smoothed outline covers a hole, also in a picture whose colours are all
see-through. Fixed in 0.2.1 by the common tool's line (pack `VERSION` 2 and `kToolVersion` 2 in the plugin).
`tools/run/hdtake.py halo <folder>` takes the picture to compare, `draws <folder>` dumps the frame's GPU commands.
Engine repairs cca5b80d and 12ef1633 and dithering off were tried: no change.

## 0.2.1: speed and sound (2026-12-29, SKYNET, HD on, `tools/run/kit.sh soak`)

| Run | Slowest half minute | Sound gaps | Sound read by the stand-in device |
|---|---|---|---|
| 5 min, update proof | 59.82 VBlanks a second | 0 | 0.969 |
| 20 min, beside other jobs | 56.63 | 11 | 0.961 |
| 20 min alone, hidden window | 59.80 | 0 | 0.933 |
| 20 min alone, shown window | 59.81 | 0 | 0.933 |
| 4 min alone, public 0.2.0 | 59.80 | 0 | 0.946 |
| 4 min alone, 0.2.1, right after | 59.80 | 0 | 0.930 |

- The soak script asks 0.95 of the read share: below it, its gap count alone proves little. On a Mac mini with nothing beside, the
  stand-in device (SDL dummy) reads less: a quiet Mac rounds its sleeps up.
- 0.2.0 and 0.2.1 are within 0.02. In the last 90 s of both 4-minute runs the device dropped as much (about 88,000 samples each half
  minute); 0.2.0 was read faster only in its first 90 s. It is the bench, not the version. The threshold stays.

Update proof over the public 0.2.0 by the player's path (`tools/run/update.sh`): passed. The pack was made again (version 2): 43,318
pictures with the same names, 1,310 changed. Memory card and volume kept, the 0.2.0 save state loads (with the disc's textures, as
expected), a 0.2.1 state saved with HD keeps 89,027 of 99,231 textured draws in HD after a new start.

## 0.3.0: what stays original at the start of the film (2026-12-29, SKYNET, `tools/run/walls.sh`, engine `315e3cd6`)

- Probe taken from Tomb Raider 5 (`tools/assets/unnamed.py`, the walls mode of `tools/run/hdtake.py`).
- Pictures 0 to 119: 10,381 of about 95,000 textured draws stay without an HD picture. With a temporary report in the engine (not
  committed): 10,375 of them read ONE dot of a texture (flat colour), so there is nothing to enlarge; 6 others.
- No assembled pictures: 0 a second (2 in the whole run), so the engine's limit of 256 does not matter here.
- The wall near the camera is replaced, the relief too: its picture in the pack has both passes, and this run's picture 60 is the
  film's, dot for dot. The relief is a soft picture stretched large, so it gains less than the bricks.

## Dithering and texture filter (rule C92; 2026-12-29, SKYNET, HD on, 4x, engine `c0a9650d`, `tools/run/hdtake.py dither`)

- **0.3.0: `[video] dithering = "off"` in game.toml.** The dots seen on the near wall and in dark places were the console's pattern,
  4 dots wide at 4x; "off" removes them, "fine" leaves a fine pattern. No bands seen in the light shaft, the inventory or the title
  letters. The player can still choose. No sky in Angkor Wat's first rooms.
- Texture filter "bilinear" against "nearest": it only rounds the steps of the HD dots, seen when zoomed; cut-out grass a little
  softer; letters the same; no dark or see-through line at any edge. 25 to 82 % of dots change, by 2 to 5 levels of 255 on average.
  Not taken. Speed not measured: the release build has no GPU timer (`frame_perf` needs `PSX_DEBUG_TOOLS`).

## Real play in the long runs (rule C98; pictures looked at 2026-12-29)

| Run | Pictures (one every two minutes) | Sound heard |
|---|---|---|
| 0.1.0, 30 min (the published figure) | 14 of 14: Lara alive in Angkor Wat, another place each time | 105 s |
| 0.2.0, 20 min | 9 of 9 | 306 s |
| 0.2.1, 20 min, three runs | 9 of 9 in each | 56, 62 and 77 s |

- The published 30 minutes were play: no correction. Those runs did not read her life or position, so a death followed at once by a
  reload between two pictures cannot be excluded. Little sound is the level (the track is cut after the guide's words, see above).
- From 0.3.0 `tools/run/soak.py` reads life and position after every move, loads its own save state when she is dead or stays in
  one place, and prints `played X of Y minutes, N deaths, sound heard Z s`.

## The French disc (SLES-02239; 2026-12-29, SKYNET, `DISC=france tools/run/…`)

- A second program of the project: `Tomb_Raider_The_Last_Revelation_France`, config of the same name, C in `generated-france/`
  (1,082 probe seeds). The kit holds both programs; the player opens the one of their disc.
- Built and started: films, title menu, the opening scene, Angkor Wat and its pause menu in French; 49.75 Hz (PAL), unknown
  dispatches 0.
- The American config is unchanged on purpose: listing the set there would give its save states new names (`_disc1`) and hide the
  ones of 0.2.1. So a player who owns both discs uses one folder for each (to say in the README).
- HD textures: a level file starts with a code module of its own, longer on the European discs, so its header is at 0x7800 there and
  at 0x7000 on the American one; `tr4_textures.py` now computes it (37 level files on each of the three discs; American pack
  unchanged). French pack: 43,303 pictures, 1,193 MB, 209 s on the Apple M6; draws with an HD picture: title 98.6 %, Angkor Wat
  93.0 %, inventory 100 %, pause screen 66 %.
- Memory card (`DISC=france tools/run/angkor.sh`): saved in Angkor Wat (`BESLES-02239`, "Sauvegarde réussie"), loaded from the title
  after a new start, Lara back at the walked position; unknown dispatches 0, no sound gap.
- Kit trial as a new player, with both discs (`[DISC=france] tools/run/kit.sh first`): passed (below). Speed and sound of the French
  program were not measured.
- The European disc (SLES-02238) has the same boot program as the French one under another name (`SLES_022.38`): not offered yet.

## 0.3.0: kit trials and update (2026-12-29, SKYNET; Mac kit built on our Mac mini from 1501984)

- `tools/run/kit.sh first`, American then French disc: Generate & rebuild from the launcher, Angkor Wat, a save on the card, quit,
  open again, PLAY, load: Lara back where she saved. Unknown dispatches 0 in both.
- `tools/run/update.sh` over a 0.2.1 install made new for the trial (our own 0.2.1 kit, same sources as the release but for notes and
  test tools): the launcher asks for Generate & rebuild; card save, save state and volume 80 kept; dithering goes from on to off; the
  HD pack is left untouched (43,318 pictures); a state saved with HD keeps 89,636 of 99,809 textured draws in HD after a new start;
  the updated folder and a new folder hold the same code (same text size, symbols and codegen hash).
- The GitHub kits (macOS, Windows, Linux) of 1501984 build (run 52588445283). Only the macOS one was started.
- The end of the first level was not walked: moved to 0.4.0.

## 0.3.0: speed and sound (2026-12-29, SKYNET, HD on, updated kit folder, `tools/run/kit.sh soak`, alone, shown window)

| Run | Slowest half minute | Real play | Sound heard | Sound gaps | Sound read by the stand-in device |
|---|---|---|---|---|---|
| 20 min | 59.80 VBlanks a second | 19.5 of 20 min, 0 deaths, 0 state loads | 57 s | 0 | 0.932 |
| 5 min | 59.77 | 4.5 of 5 min, 0 deaths, 0 state loads | 23 s | 0 | 0.940 |

- Both runs end FAILED for the last column: the soak wants 0.95, and below it the gap count proves little. **Known: sound gaps are
  not proved absent.** 0.2.1 read the same (0.933 alone). No other 20 minutes run.
- Blinking (`tools/run/kit.sh blink`, engine `c0a9650d`, HD on): HD share of textured draws read every game frame, 300 frames still,
  150 turning, 300 walking: middle 89.8, 89.0 and 84.8 %, lowest 89.2, 84.0 and 78.1 %, no frame 15 points under the middle. No
  picture blinks. The launcher was once still preparing at the first PLAY click: the script clicks again.

## 0.4.0: no half size gap; newer engine (2027-01-02, SKYNET, `tools/run/hd_miss.sh`, engine `c0a9650d`)

- The half size copies that far surfaces read (the Tomb Raider 2 gap) are named by this game's level tables: nothing to add to the pack.
- Draws with no whole picture in the pack, flat colour (one texel) left out: Angkor Wat standing and walking, 0 of 50,000; The Race for
  the Iris (reached by the shortcut), 78 of 34,000. The pause screen's 96 are a copy of the screen the game makes itself.
- Trap: the engine names a palette by its FIRST colours, as many as the picture's range is long (not from the range's start).
- Update over 0.3.0 (`tools/run/update.sh`): card save, saved state, volume 80 and HD pack kept; updated folder and new folder hold the
  same code; HD shares the same before and after.
- Speed and sound (`tools/run/kit.sh soak`, 2 minutes): slowest half minute 59.80 VBlanks/s, 45 % of a core, 916 MB, sound read
  0.964 of the time, 0 underruns, 1.5 of 2 minutes played. Windows kit start check passed (run 53291831577).

