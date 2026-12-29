"""Show the cameras live, as LeRobot records them. The arms aren't used, so they can be off.

    python scripts/view_cameras.py --config_path=configs/so101_linux.yaml

Opens the Rerun viewer. Close its window to stop.
"""

import argparse
import os
import socket
import time
from pathlib import Path

import draccus
from lerobot.cameras import make_cameras_from_configs
from lerobot.robots import so_follower  # noqa: F401  (registers the robot type)
from lerobot.scripts.lerobot_teleoperate import TeleoperateConfig
from lerobot.teleoperators import so_leader  # noqa: F401  (registers the teleoperator type)
from lerobot.utils.visualization_utils import (
    init_visualization,
    log_visualization_data,
    shutdown_visualization,
)

VIEW_FPS = 15
VIEWER_ADDRESS = ("127.0.0.1", 9876)  # Rerun's default port


def viewer_is_open() -> bool:
    try:
        socket.create_connection(VIEWER_ADDRESS, timeout=1).close()
        return True
    except OSError:
        return False


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config_path", type=Path, required=True)
    parser.add_argument("--duration", type=float, help="stop after this many seconds")
    args = parser.parse_args()

    # Closing the window always cuts Rerun's connection, so don't print that as an error.
    os.environ.setdefault("RUST_LOG", "error,re_grpc_client=off,re_sdk=off")

    cfg = draccus.parse(TeleoperateConfig, config_path=args.config_path, args=[])
    cameras = make_cameras_from_configs(cfg.robot.cameras)
    try:
        for camera in cameras.values():
            camera.connect()
        init_visualization("rerun", session_name="view_cameras")
        print("Showing the cameras in Rerun. Close its window to stop.")
        start = time.perf_counter()
        while viewer_is_open() and (args.duration is None or time.perf_counter() - start < args.duration):
            images = {name: camera.async_read(timeout_ms=1000) for name, camera in cameras.items()}
            log_visualization_data("rerun", observation=images, compress_images=True)
            time.sleep(1 / VIEW_FPS)
    except KeyboardInterrupt:
        pass
    finally:
        for camera in cameras.values():
            if camera.is_connected:
                camera.disconnect()
        shutdown_visualization("rerun")


if __name__ == "__main__":
    main()
