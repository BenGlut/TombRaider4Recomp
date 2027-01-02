# Changelog

Newest first. Versions follow `0.MINOR.PATCH`: MINOR for something new for the player, PATCH for corrections only.

## 0.4.0 (2027-01-02)

A newer engine and cleaner downloads. Your saves stay.

- A newer engine: a sound the game repeats is no longer lost when its loop point is set while it plays; on Windows the setup builds
  in longer folder names and names the first error; on Linux a download that fails no longer leaves the game running slowly.
- The downloads no longer hold the memory cards the engine's own tests use.
- No new HD picture: everything the first two levels draw from the disc was already in the pack, small far copies included.

## 0.3.0 (2026-12-29)

The French disc, and clearer pictures. Your saves stay.

- The French disc, La Révélation Finale (SLES-02239), works: in the same download, open
  `Tomb_Raider_The_Last_Revelation_France`. Menus, texts and voices are those of the French disc, HD textures too. Use one folder
  per disc.
- Dithering is now off by default: the console's pattern of dots, seen larger at a high resolution, hid the textures. To have the
  console's look, open **Settings**, then **Display**.
- A newer engine.
- The first level's end is still reached by a shortcut of the test: it was not walked.

## 0.2.1 (2026-12-29)

Corrections of the HD textures. Nothing else changes in the game, and your saves stay.

- 0.2.0 showed black dots around lights with HD textures on. Corrected: the launcher makes the HD pack again on the first Play
  after the update (about 1.2 GB, about three minutes on an Apple M6).
- With HD textures on, a saved state made by 0.2.1 keeps them when you load it (before, the scene came back with the disc's textures
  until the game sent its pictures again). A state saved by an older version gets them back when the game does so.
- From the engine, found in another game: a texture at the right edge of the console's video memory can be replaced too.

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
