# Snake Game

<img src="assets/icons/256.png" width="128" alt="Snake Game Logo">

<img src="assets/screenshot.png" width="600" alt="Screenshot">

Classic Snake game built with Python and Tkinter.

## Features

- Keyboard (WASD / arrow keys) and mouse controls
- Save and load game states (JSON)
- Adjustable board size, speed, and language (HR/EN)
- Standalone executable via PyInstaller
- Installable via Makefile with desktop launcher integration

## Requirements

- Python 3.x (with `tkinter`)
- (Optional) [PyInstaller](https://pyinstaller.org/) to build a standalone executable

## Quick Start

Run from source with no install:

```bash
python3 Snake.py
```

## Install (Linux)

Build a standalone binary and install it system-wide or locally:

```bash
pip install pyinstaller
make install PREFIX=~/.local
```

This installs the game to `~/.local/bin/snake`, adds desktop launcher and icons. Run `snake` to start, or find "Snake Game" in your app menu.

To install system-wide instead:

```bash
sudo make install
```

## Install (Windows / macOS)

```bash
pip install pyinstaller
pyinstaller Snake.spec
```

The standalone executable will be in `dist/Snake/`.

## Uninstall

```bash
make uninstall PREFIX=~/.local     # local install
sudo make uninstall                # system install
```

## License

MIT
