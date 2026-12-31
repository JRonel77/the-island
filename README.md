# The Island

A farming and crafting game on an island, in pixel art. You wash ashore with nothing. Gather, chop, make fire, cook, build a hut and then a log cabin, grow crops, keep ducks and goats. How things are made follows real science.

![The title page](pictures/title.png)

## Play

**[Play in your browser](https://JRonel77.github.io/the-island/)**: nothing to install. The game saves itself in the browser you play in.

Or download it:

| Your computer | Download | First start |
|---|---|---|
| Windows 10 or 11, 64-bit | [The-Island-Windows.zip](https://github.com/JRonel77/the-island/releases/download/v0.1.0/The-Island-Windows.zip) | Unzip everything, open `The Island.exe`. If Windows says it protected your PC: More info, Run anyway |
| Mac with an Apple chip (M1 or newer), macOS 13 or newer | [The-Island-Mac-Apple-silicon.zip](https://github.com/JRonel77/the-island/releases/download/v0.1.0/The-Island-Mac-Apple-silicon.zip) | Unzip, open it once and click Done, then System Settings, Privacy & Security, Open Anyway |
| Mac with an Intel chip | Play in the browser | |

The warnings appear because the programs are not signed with a paid developer account.

## Keys

Arrow keys, WASD or a click to walk. E, Space or a click to pick up and use things. B bag, C make, M map, H help.

![Home Bay](pictures/home-bay.png)

## How it is made

The game is one HTML file with no outside parts. Its pictures are drawn by the Python scripts in `tools/`, its code is in `island/src/`. [PROJECT.md](PROJECT.md) lists every file, [island/ISLAND.md](island/ISLAND.md) is the design of the island.

The picture that set the first style is not included, so the few scripts that measure it (`tools/01` to `07`) do not run from this copy.

An early version, made by one person together with Claude. The Windows and Mac programs use [Electron](https://www.electronjs.org).
