# Changelog

Newest first. Versions follow `0.MINOR.PATCH`: MINOR for something new for the player, PATCH for corrections only.

## 0.2.0 (2026-12-29)

HD textures, made on your computer from your own disc.

- A new switch in the launcher, "HD Textures (from your disc)": the textures of the whole disc are made 4 times larger in two passes
  (a clean-up, then an AI), once, then used. About 1.2 GB; about two and a half minutes on an Apple M6. OpenGL only. Off by default.
- The legal screens at the start and the films keep their original pictures.
- A new version unzipped over an older folder now asks for "Generate & rebuild" (before, the old game started and nothing said so).

## 0.1.1 (2026-12-29)

Correction for Linux. Nothing changes in the game, and your saves stay.

- On Linux, "Generate & rebuild" of 0.1.0 always stopped with "generate produced SLUS_008.85_dispatch.c ... but the project expects
  slus_008.85_dispatch.c": one file name was written in small letters. macOS and Windows do not have this fault.

## 0.1.0 (2026-12-28)

First version, for the American disc (SLUS-00885). Setup kits for macOS, Windows and Linux: the game is built on your computer from your
own disc.

- The first level, Angkor Wat, plays with its music and sound; a game saved on the memory card loads again after a restart.
- The free OpenBIOS is built in: no BIOS to find.
- The end of Angkor Wat was reached by a shortcut of the test; the second level loads and starts.
- Not yet: the European and French discs, HD textures, the levels after the first one.
