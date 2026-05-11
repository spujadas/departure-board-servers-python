# Departure board servers (Python) — legacy

> **Note:** The primary board server is now the [Go board server](https://github.com/spujadas/departure-board-server-go), which drives the LED matrix on Raspberry Pi and provides a virtual display for development. The Python servers below are retained for reference and for environments where the Go server is not available.

This package contains legacy Python board server back ends for the [departure](https://pypi.org/project/departure/) library:

- **Pygame** — virtual display, any platform,
- **SDL2** — virtual display, any platform,
- **LED matrix** — physical board via Raspberry Pi and the Python bindings of the [rpi-rgb-led-matrix](https://github.com/hzeller/rpi-rgb-led-matrix) project.

All three back ends receive pixel content and animation instructions from the departure library over WebSocket (MessagePack wire format).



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

**SDL2 back end** — see [PySDL2 prerequisites](https://pysdl2.readthedocs.io/en/latest/install.html#prerequisites). Before starting the server, ensure that `PYSDL2_DLL_PATH` points to the directory containing the SDL2 library (`SDL2.dll` on Windows). Then install:

```
pip install departure-server-sdl
```

**LED matrix back end** — on a Raspberry Pi with compatible LED matrices (e.g. 3 × 64×32), [install the rgbmatrix Python module](https://github.com/hzeller/rpi-rgb-led-matrix/tree/master/bindings/python), then:

```
pip install departure-server-led-matrix
```



### Usage

Use the `departure-server` command to start a board server with a specific back end. Running it without arguments lists the available back ends:

```
departure-server
```

Once started, set `DEPARTURE_BOARD_SERVER` to the board server's hostname or IP address on the client side, then start the departure client.



### About

Written by [Sébastien Pujadas](https://pujadas.net/), released under the [MIT license](https://github.com/spujadas/departure-python/blob/master/LICENSE).
