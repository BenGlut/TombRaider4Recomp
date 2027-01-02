<p align="center"><img src="docs/logo.svg" width="480" alt="Tomb Raider: The Last Revelation Recompiled"></p>

<h1 align="center">Tomb Raider: The Last Revelation Recompiled</h1>

<p align="center">
  <b>Lara Croft's 1999 adventure in Egypt, running as a native program on your computer.</b><br>
  Full speed, the music of the disc, no BIOS to find. Built from <i>your own</i> disc.
</p>

<p align="center">
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/tomb-raider-4/"><img src="docs/readme/site.svg" width="460" alt="Visit the game page: videos, features and install guide"></a>
</p>

<p align="center">
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/tomb-raider-4/install/macos/"><img src="docs/readme/macos.svg" height="44" alt="Install on macOS"></a>
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/tomb-raider-4/install/windows/"><img src="docs/readme/windows.svg" height="44" alt="Install on Windows"></a>
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/tomb-raider-4/install/linux/"><img src="docs/readme/linux.svg" height="44" alt="Install on Linux"></a>
  <a href="https://discord.gg/Ad9BwSzctP"><img src="docs/readme/discord.svg" height="44" alt="Join the Discord"></a>
</p>

<p align="center">
  <a href="https://github.com/BenGlut/TombRaider4Recomp/releases/latest"><img src="https://img.shields.io/github/v/release/BenGlut/TombRaider4Recomp?label=version&color=a874f0" alt="Latest version"></a>
  <a href="https://github.com/BenGlut/TombRaider4Recomp/releases"><img src="https://img.shields.io/github/downloads/BenGlut/TombRaider4Recomp/total?color=555" alt="Downloads"></a>
</p>

<p align="center">
  <img src="docs/readme/hero.webp" alt="Lara runs through Angkor Wat: original textures on the left, DualPass HD on the right" width="760">
</p>

<p align="center"><sub>Recorded from this port, version 0.2.0, slowed down. Left: the textures of the disc. Right: the HD textures your computer makes from it.</sub></p>

<p align="center">
  The guide in your language:
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/tomb-raider-4/">English</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/fr/games/tomb-raider-4/">Français</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/de/games/tomb-raider-4/">Deutsch</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/es/games/tomb-raider-4/">Español</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/it/games/tomb-raider-4/">Italiano</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/pt/games/tomb-raider-4/">Português</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/pl/games/tomb-raider-4/">Polski</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/ru/games/tomb-raider-4/">Русский</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/zh/games/tomb-raider-4/">中文</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/ja/games/tomb-raider-4/">日本語</a>
</p>

> [!IMPORTANT]
> **You need your own copy of the game.** This project contains no game code or data
> from the disc. The game is built on your computer from your disc image.

## Contents

- [What it looks like](#what-it-looks-like)
- [What works](#what-works)
- [Play in four steps](#play-in-four-steps)
- [Controls](#controls)
- [Troubleshooting](#troubleshooting)
- For developers: [build from source](#build-from-source)
- [Credits](#credits), [license](#license) and [legal](#legal)

## What it looks like

| | | |
|:---:|:---:|:---:|
| <img src="docs/screenshots/title.jpg" alt="The title screen"> | <img src="docs/screenshots/scene.jpg" alt="Werner Von Croy in the opening scene"> | <img src="docs/screenshots/level1.jpg" alt="Lara in front of a carved wall, HD textures on"> |
| <img src="docs/screenshots/level2.jpg" alt="Lara walks in Angkor Wat"> | <img src="docs/screenshots/level3.jpg" alt="Lara turns beside a stone block, HD textures on"> | <img src="docs/screenshots/inventory.jpg" alt="The inventory, on Save"> |

<p align="center"><sub>Pictures from this port, drawn at four times the console's resolution.</sub></p>

## What works

| | | |
|---|---|---|
| <img src="docs/readme/i-played.svg" width="24" height="24" alt=""> | **Levels** | The first level, Angkor Wat, was played by a script for 20 minutes. Its end was reached by a shortcut of the test (the game's "level finished" value, not a walk to the exit), and the second level loaded and started. The later levels are not tested yet |
| <img src="docs/readme/i-speed.svg" width="24" height="24" alt=""> | **Speed** | The original speed of the American disc on a Mac mini, measured over 20 minutes with 0.3.0 and 2 minutes with 0.4.0. Not measured on the French disc |
| <img src="docs/readme/start.svg" width="24" height="24" alt=""> | **Sound** | The sounds and the music of the disc. A two minute test of 0.4.0 with a stand-in sound device counted no gap; a real device and a longer run were not measured with it. After the guide's first words the level goes quiet: the game's own code ends the track there (read in the code; not compared with a console). |
| <img src="docs/readme/i-adds.svg" width="24" height="24" alt=""> | **Memory card** | A game saved in Angkor Wat, then loaded after a restart |
| <img src="docs/readme/i-region.svg" width="24" height="24" alt=""> | **Discs** | The American disc (SLUS-00885) and the French one (SLES-02239). The other European discs are planned |
| <img src="docs/readme/i-adds.svg" width="24" height="24" alt=""> | **HD textures** | Optional, made on your computer from your own disc: turn on **HD Textures (from your disc)** in the launcher. About 1.2 GB, about three minutes on an Apple M6 |
| <img src="docs/readme/i-disc.svg" width="24" height="24" alt=""> | **BIOS** | None to find: the free OpenBIOS is built in |

On a Windows 11 PC (Core i5-6500, Intel HD Graphics 530) a script built the 0.2.0 kit and played up to the start of the first level, without the HD textures (speed and sound were not measured there). On Linux: installed from the kit on a fresh Ubuntu 24.04 (x86-64) with the packages below; the game starts. Speed, sound and a
graphics card were not tested there.

This is an **early version**. A script played it on macOS (Apple Silicon); no person has played it yet, and a real controller is not
tested. Tell us how far you get: [open an issue](https://github.com/BenGlut/TombRaider4Recomp/issues) with your system and the place in the game.

## Play in four steps

### 1. Download the game for your system

| <img src="https://img.shields.io/badge/-macOS-000000?style=flat-square&logo=apple&logoColor=white" alt="macOS"> | <img src="https://img.shields.io/badge/-Windows-0078D6?style=flat-square&logo=windows&logoColor=white" alt="Windows"> | <img src="https://img.shields.io/badge/-Linux-FCC624?style=flat-square&logo=linux&logoColor=black" alt="Linux"> |
|:---:|:---:|:---:|
| Apple Silicon (M1 or newer) | Windows 10 / 11, 64-bit | x64 |
| `…-macos-arm64.zip` | `…-windows-x64.zip` | `…-linux-x64.zip` |
| **Played by a script** | First minutes played by a script | Starts on Ubuntu 24.04, not yet played |

All three are on the **[latest release page](https://github.com/BenGlut/TombRaider4Recomp/releases/latest)**. Unzip yours into a folder of its own, for example
`Documents/TombRaider4`.

### 2. Have your disc image ready

You need the **American disc, SLUS-00885**, or the **French disc, SLES-02239**, as a `.cue` file with its `.bin` file. To make an image from your own disc, use
[redumper](https://github.com/superg/redumper) with a CD drive.

### 3. Install the build tools (once)

The game is compiled on your computer, so it needs a C compiler and a few tools.

| System | What to do |
|---|---|
| **macOS** | Open **Terminal** and run the two lines below. The first one opens an Apple installer: click *Install*. The second needs [Homebrew](https://brew.sh). |
| **Windows** | Nothing: the kit fetches its own tools. |
| **Linux** | A compiler, CMake, Ninja, Python 3.11 or newer and some libraries: the Ubuntu 24.04 command below installs them. On another system, install the same packages under the names they have there. |

```bash
xcode-select --install
```

```bash
brew install cmake ninja python
```

**Ubuntu 24.04:**

```bash
sudo apt install build-essential cmake ninja-build pkg-config python3 zlib1g-dev \
  libgl1-mesa-dev libopengl0 libx11-dev libxext-dev libxrandr-dev libxcursor-dev \
  libxfixes-dev libxi-dev libxss-dev libxtst-dev libxkbcommon-dev libwayland-dev \
  wayland-protocols libdecor-0-dev libasound2-dev libpulse-dev libudev-dev
```

### 4. Start the game and let it build itself

1. In the folder you unzipped, open **`Tomb_Raider_The_Last_Revelation`** for the American disc, or
   **`Tomb_Raider_The_Last_Revelation_France`** for the French one (with `.exe` at the end on Windows). Use one folder for each disc:
   if you own both, unzip twice.
2. If the window asks for the build tools first, click **Check tools**.
3. Click **Browse Disc** and choose your `.cue` file. Leave the BIOS as it is.
4. Click **Generate & rebuild…** and wait a few minutes.
5. The launcher opens by itself. Click **Confirm BIOS and Disc**, then **▶ PLAY**.

Your saves are the memory card files in the folder you unzipped: in **`saves`**, or in **`build-release/saves`** if you changed
settings in the setup window. Keep a copy of them before you change version.

> [!TIP]
> **macOS says the app "cannot be opened" or "is damaged"?** The download is not signed by Apple. In Terminal, run this once
> on the folder you unzipped (adjust the path), then open the game again:
> ```bash
> xattr -dr com.apple.quarantine ~/Documents/TombRaider4
> ```

## Controls

The buttons of the original pad, on the keyboard:

| Pad | Key |
|:---:|:---:|
| D-pad (move and turn) | Arrow keys |
| Cross (action, menu choice) | `X` |
| Square | `Z` |
| Triangle | `A` |
| Circle | `S` |
| L1, R1 | `Q`, `W` |
| L2, R2 | `E`, `R` |
| Select (inventory: save and load) | `Right Shift` |
| Start | `Enter` |

The game keeps its own button layout. Every key can be changed, and a pad chosen (not tested yet), in the
launcher's **Controller** page.

## Troubleshooting

<details>
<summary><b>The build does not accept my disc</b></summary>

Only the American disc, SLUS-00885 (program `Tomb_Raider_The_Last_Revelation`), and the French disc, SLES-02239 (program
`Tomb_Raider_The_Last_Revelation_France`), are supported. Choose the `.cue` file, not the `.bin`, and keep the two files in the same folder, with
their names unchanged.
</details>

<details>
<summary><b>"No module named 'tomllib'", or the setup stops at once</b></summary>

Python is too old: it must be 3.11 or newer, and the one that comes with macOS is not. Install a newer one with
`brew install python`, then open the game from a new Terminal window. `python3 --version` shows which one is used.
</details>

<details>
<summary><b>"Native build tools are missing" although they are installed</b></summary>

The game does not see them from where it was opened. Open a Terminal window, drag **`Tomb_Raider_The_Last_Revelation`** into it and
press Enter.
</details>

<details>
<summary><b>A fine grid of dots in the sky</b></summary>

It is the console's own dithering, seen larger at a high resolution. It is off by default since 0.3.0. If you turned it on, open
**Settings** in the launcher, then **Display**, and set **Dithering** to off.
</details>

<details>
<summary><b>Still stuck?</b></summary>

[Open an issue](https://github.com/BenGlut/TombRaider4Recomp/issues) with your system, the step where it stops and the last lines shown in the terminal.
</details>

## Build from source

The kit is the simple way to play. To work on the project, with the tools of step 3:

```bash
git clone --recursive https://github.com/BenGlut/TombRaider4Recomp
```

Then `tools/run/generate.sh` and `tools/run/build.sh`, with your disc image in `ISO/`. [NOTES.md](NOTES.md) says what is known about the
game and how it was tested.

## Credits

- [psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp), the framework that translates the game to native code, and
  [recomp-ui](https://github.com/RetroPortingToolKit/recomp-ui), the setup window and the launcher.
- OpenBIOS, from the [PCSX-Redux](https://github.com/grumpycoders/pcsx-redux) project (MIT licence).
- Tomb Raider: The Last Revelation was made by Core Design and published by Eidos Interactive. No code of another port of the game was
  used.

## License

[LICENSE](LICENSE). The framework and its parts keep their own licences.

## Legal

Unofficial fan project, not linked to the owners of Tomb Raider. No game code, picture or sound from the disc is in the source or in the
kits. You need your own copy of the game.
