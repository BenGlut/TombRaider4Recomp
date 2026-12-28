# Tomb Raider: The Last Revelation Recompiled

Tomb Raider: The Last Revelation for the PlayStation (USA (NTSC), disc SLUS-00885), translated to native code for macOS, Windows and Linux with
[psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp).

**Early work: there is nothing to download.** On macOS the first level (Angkor Wat) plays with its sound, and a save loads again after a restart.
The rest is not tested yet. [NOTES.md](NOTES.md) says what is known.

You need your own copy of the game. No code, picture or sound from the disc is stored here: the game is built on your computer from your
own disc image, a `.cue` file with its `.bin` file.

## Build from source (tried on macOS only)

```bash
git clone --recursive <this repository>
python3 psxrecomp/psxrecomp_cli.py generate --config game.toml --project-root . --disc "path/to/your disc.cue"
python3 psxrecomp/psxrecomp_cli.py rebuild --config game.toml --project-root . --build-dir build-release --exe-basename Tomb_Raider_The_Last_Revelation
```

It needs a C and C++ compiler, CMake, Ninja and Python 3.11 or newer.

Unofficial fan project. Tomb Raider: The Last Revelation belongs to its owners. Licence: [LICENSE](LICENSE).
