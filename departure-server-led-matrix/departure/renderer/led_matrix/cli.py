"""CLI for LED matrix 3-row renderer"""

import dataclasses
import threading
import logging

import click
import msgpack

import websockets.sync.server

import departure.board.animator as animator
import departure.board.board_updater as board_updater
import departure.board.board as board
import departure.board.messages as messages

from . import renderer

COMMAND = "led"

logger = logging.getLogger(__name__)


def _make_ws_handler(target_board_updater, board_lock):
    def handler(websocket):
        for data in websocket:
            req = messages.decode_request(data)
            with board_lock:
                resp = target_board_updater.update(req)
            websocket.send(msgpack.packb(dataclasses.asdict(resp), use_bin_type=True))

    return handler


@click.command(name="led")
@click.option("--port", default=50051, show_default=True, help="WebSocket listen port")
def run(port):
    """LED matrix back end."""
    target_board = board.Board(192, 32)

    target_renderer = renderer.Renderer()

    target_renderer.initialise()

    board_lock = threading.RLock()
    end_event = threading.Event()

    # initialise board animator
    animator_thread = animator.BoardAnimator(
        board=target_board,
        renderer=target_renderer,
        time_step_in_s=0.05,
        board_lock=board_lock,
        end_event=end_event,
    )

    # initialise board updater (also initialises board with 3 rows)
    target_board_updater = board_updater.BoardUpdater_192_32_3_Rows_From_Messages(
        target_board=target_board, board_lock=board_lock
    )

    # initialise WebSocket server
    ws_server = websockets.sync.server.serve(
        _make_ws_handler(target_board_updater, board_lock),
        "0.0.0.0",
        port,
    )
    ws_thread = threading.Thread(target=ws_server.serve_forever, daemon=True)

    # start WebSocket server and board animator
    animator_thread.start()
    ws_thread.start()

    logger.info("listening on :%d", port)

    try:
        while not end_event.is_set():
            end_event.wait(0.5)
    except KeyboardInterrupt:
        logger.info("received keyboard interrupt")

    end_event.set()
    ws_server.shutdown()
    animator_thread.join()

    target_renderer.terminate()


if __name__ == "__main__":
    run()
