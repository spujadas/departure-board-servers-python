"""CLI for Pygame 3-row renderer"""

import dataclasses
import threading
import logging
import os

import click
import msgpack

# suppress pygame welcome message
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"

import pygame  # pylint: disable=wrong-import-position

import websockets.sync.server

import departure.board.animator as animator
import departure.board.board_updater as board_updater
import departure.board.board as board
import departure.board.messages as messages

from . import renderer

COMMAND = "pygame"

logger = logging.getLogger(__name__)


def _make_ws_handler(target_board_updater, board_lock):
    def handler(websocket):
        for data in websocket:
            req = messages.decode_request(data)
            with board_lock:
                resp = target_board_updater.update(req)
            websocket.send(msgpack.packb(dataclasses.asdict(resp), use_bin_type=True))
    return handler


@click.command(name="pygame")
@click.option("--port", default=50051, show_default=True, help="WebSocket listen port")
def run(port):
    """Pygame back end (virtual display for development)."""
    target_board = board.Board(192, 32)

    target_renderer = renderer.PygameRendererLarge()
    target_renderer.initialise((192, 32))

    board_lock = threading.RLock()
    end_event = threading.Event()

    animator_thread = animator.BoardAnimator(
        board=target_board,
        renderer=target_renderer,
        time_step_in_s=0.05,
        board_lock=board_lock,
        end_event=end_event,
    )

    target_board_updater = board_updater.BoardUpdater_192_32_3_Rows_From_Messages(
        target_board=target_board, board_lock=board_lock
    )

    ws_server = websockets.sync.server.serve(
        _make_ws_handler(target_board_updater, board_lock),
        "0.0.0.0",
        port,
    )
    ws_thread = threading.Thread(target=ws_server.serve_forever, daemon=True)

    animator_thread.start()
    ws_thread.start()

    logger.info("listening on :%d", port)
    print("stop with Ctrl-C on *QWERTY* keyboard\n")

    while not end_event.is_set():
        # pygame SDL event loop must run on the main thread
        for event in pygame.event.get():
            if (
                event.type == pygame.KEYUP
                and event.key == pygame.K_c
                and event.mod & pygame.KMOD_CTRL
            ):
                logger.info("received interrupt")
                end_event.set()
        end_event.wait(0.5)

    ws_server.shutdown()
    animator_thread.join()
    target_renderer.terminate()


if __name__ == "__main__":
    run()
