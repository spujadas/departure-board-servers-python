# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

Python board server backends for the [departure](https://pypi.org/project/departure/) library. Three pluggable renderers that receive pixel content + animation instructions over WebSocket (MessagePack) and render to a display:

- **`departure-server-pygame/`** — Pygame virtual display, all platforms
- **`departure-server-sdl/`** — SDL2 virtual display (two variants: `sdl` low-level, `ext` high-level), all platforms
- **`departure-server-led-matrix/`** — Physical LED matrix via Raspberry Pi + rpi-rgb-led-matrix

> The primary board server for production is the Go server (`departure-board-server-go/`). These Python backends are for virtual graphic display during development, or legacy LED matrix use.

## Commands

Each backend is a separate package. Install and run independently:

```bash
# Install from source
cd departure-server-pygame && pip install .
cd departure-server-sdl && pip install .
cd departure-server-led-matrix && pip install .

# Build distribution packages
python -m build

# Run a backend (after installing `departure` library from departure-python/)
departure-server pygame [--port 50051]
departure-server sdl [--port 50051] [--small]
departure-server sdl-ext [--port 50051] [--small]
departure-server led [--port 50051]
```

SDL2 on Windows requires `PYSDL2_DLL_PATH` set to the directory containing `SDL2.dll` (with `departure` 2.2.0 or later, also `server.sdl2_dll_path` in its configuration file, or `departure-server --server-sdl2-dll-path`, applied before the back ends are imported).

There are no tests or linting config in this repo. Core library testing lives in `departure-python/`.

## Plugin Architecture

Each backend is a **namespace package** under `departure.renderer.<name>`, discovered dynamically by the `departure-server` CLI entry point in `departure-python`:

- `find_namespace_packages(include=["departure.renderer.*"])` in each `setup.py`
- The CLI iterates `pkgutil.iter_modules()` to find installed `departure.renderer.*` packages, imports their `.cli` module, and registers the `run()` Click command using the `COMMAND` string variable

Every backend module must expose:
- `departure/renderer/<name>/cli.py` with a `run()` function decorated `@click.command(name="<COMMAND>")` and a `COMMAND` string

## Architecture

**Board dimensions:** fixed 192×32 pixels, 3 rows of 192×10 at y=0, 11, 22.

**Threading model** (identical across all backends):
1. Main thread — UI/event loop (SDL/Pygame require main-thread event handling)
2. `BoardAnimator` thread — renders at 20 FPS (50 ms time step)
3. WebSocket server thread — receives `BoardSectionsUpdateRequest` messages, updates board via `BoardUpdater` under `threading.RLock()`

**Wire protocol:** MessagePack-encoded `BoardSectionsUpdateRequest` over WebSocket. The `departure.board.messages` module handles encode/decode.

**Rendering sizes:** Each virtual backend provides `ActualSize` (1:1) and `Large` (5× scaled) renderer classes. The CLI defaults to `Large` for visibility.

**LED matrix** (`departure-server-led-matrix`): uses `rgbmatrix` Python bindings. No longer published (PyPI still has 1.0.0, which doesn't work with departure 2.0.0): use the Go server instead.
