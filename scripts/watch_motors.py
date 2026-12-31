"""Find a loose motor cable or a power dropout: watch the motors while you move the cables by hand.

The motors are switched off, so the arm is limp. Support it before you start.

    python scripts/watch_motors.py --config_path=configs/so101_linux.yaml

Prints a line when motors stop answering and when they come back. Ctrl+C stops it.
"""

import argparse
import time
from pathlib import Path

import draccus
from lerobot.robots import make_robot_from_config, so_follower  # noqa: F401  (registers the robot type)
from lerobot.scripts.lerobot_teleoperate import TeleoperateConfig
from lerobot.teleoperators import make_teleoperator_from_config, so_leader  # noqa: F401  (registers the type)

# Written to a register that is cleared when a motor loses power, to tell a power dropout from a
# data dropout. LeRobot sets the register to its own value each time it connects.
MARKER = 100


def answers(bus, motor: str) -> bool:
    try:
        bus.read("Present_Position", motor, normalize=False)
        return True
    except ConnectionError:
        return False


def log(text: str) -> None:
    print(f"{time.strftime('%H:%M:%S')}  {text}", flush=True)


def watch(bus, duration: float | None) -> int:
    """Returns the number of dropouts."""
    motors = list(bus.motors)
    for motor in motors:
        bus.write("Acceleration", motor, MARKER, normalize=False, num_retry=5)
    dropouts = 0
    lost: set[str] = set()
    lost_since = 0.0
    start = last_status = time.perf_counter()
    log("Watching. Move one cable or joint at a time.")
    while duration is None or time.perf_counter() - start < duration:
        try:
            volts = [v / 10 for v in bus.sync_read("Present_Voltage", normalize=False).values()]
            missing = set()
        except ConnectionError:
            missing = {motor for motor in motors if not answers(bus, motor)}
            if not missing:  # a single failed read; every motor answers again
                log("one failed read")
                continue

        if new := missing - lost:
            if not lost:
                dropouts += 1
                lost_since = time.perf_counter()
            log("LOST  " + ("all motors" if missing == set(motors) else ", ".join(m for m in motors if m in new)))
            lost |= new
        elif lost and not missing:
            reset = [
                m for m in motors if bus.read("Acceleration", m, normalize=False, num_retry=5) != MARKER
            ]
            cause = f"lost power: {', '.join(reset)}" if reset else "kept power, so only the data was cut"
            log(f"BACK  after {time.perf_counter() - lost_since:.1f} s, {cause}")
            for motor in reset:
                bus.write("Acceleration", motor, MARKER, normalize=False, num_retry=5)
            lost.clear()
        elif not missing and time.perf_counter() - last_status > 5:
            log(f"ok, {min(volts):.1f}-{max(volts):.1f} V, {dropouts} dropouts so far")
            last_status = time.perf_counter()
        time.sleep(0.01)
    return dropouts


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config_path", type=Path, required=True)
    parser.add_argument("--arm", choices=("follower", "leader"), default="follower")
    parser.add_argument("--duration", type=float, help="stop after this many seconds")
    args = parser.parse_args()

    cfg = draccus.parse(TeleoperateConfig, config_path=args.config_path, args=[])
    arm = make_robot_from_config(cfg.robot) if args.arm == "follower" else make_teleoperator_from_config(cfg.teleop)
    try:
        arm.bus.connect()
    except Exception as e:
        raise SystemExit(f"The {args.arm} doesn't answer. Is its power on?\n{e}") from None
    try:
        arm.bus.disable_torque(num_retry=5)
        watch(arm.bus, args.duration)
    except KeyboardInterrupt:
        pass
    finally:
        arm.bus.disconnect(disable_torque=False)


if __name__ == "__main__":
    main()
