# Departure board servers (Python)

> **Note:** The primary board server is the [Go board server](https://github.com/spujadas/departure-board-server-go), which drives the LED matrix on Raspberry Pi and provides a virtual "ASCII" display for development. The Python servers are used as virtual graphic board servers.

This package contains Python board server back ends for the [departure](https://pypi.org/project/departure/) library:

- **Pygame** — virtual display, any platform,
- **SDL2** — virtual display, any platform,
- **LED matrix** — **replaced by the [Go board server](https://github.com/spujadas/departure-board-server-go)**; the package has been yanked from PyPI, and doesn't work with the current version of departure. Its source is kept for reference.

The back ends receive pixel content and animation instructions from the departure library over WebSocket (MessagePack wire format, see the [protocol](https://github.com/spujadas/departure-board-server-go/blob/master/PROTOCOL.md)).



### Installation

**Pygame back end** — on Debian-based Linux, install the system prerequisites first:

```
sudo apt-get install python3-dev libsdl-image1.2-dev libsdl-mixer1.2-dev \
    libsdl-ttf2.0-dev libsdl1.2-dev libsmpeg-dev python-numpy subversion \
    libportmidi-dev ffmpeg libswscale-dev libavformat-dev libavcodec-dev \
    libfreetype6-dev
```

Then install the package:

```
pip install departure-server-pygame
```

**SDL2 back end** — see [PySDL2 prerequisites](https://pysdl2.readthedocs.io/en/latest/install.html#prerequisites). Before starting the server, ensure that `PYSDL2_DLL_PATH` points to the directory containing the SDL2 library (`SDL2.dll` on Windows). With `departure` 2.2.0 or later, it can also be set as `server.sdl2_dll_path` in its configuration file, or with `departure-server --server-sdl2-dll-path <dir> sdl`. Then install:

```
pip install departure-server-sdl
```

**LED matrix** — use the [Go board server](https://github.com/spujadas/departure-board-server-go).



### Usage

Use the `departure-server` command to start a board server with a specific back end. Running it without arguments lists the available back ends:

```
departure-server
```

Once started, set `DEPARTURE_BOARD_SERVER` (or, with `departure` 2.2.0 or later, `board.server` in its configuration file, or the `--board-server` option) to the board server's hostname or IP address on the client side, then start the departure client.



### About

Written by [Sébastien Pujadas](https://pujadas.net/), released under the [MIT license](https://github.com/spujadas/departure-python/blob/master/LICENSE).
