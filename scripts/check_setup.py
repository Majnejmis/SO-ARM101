"""Check both arms and the cameras before teleoperating or recording.

Only reads from the motors, so the arms don't move. Put both arms in the same pose first.

    python scripts/check_setup.py --config_path=configs/so101_linux.yaml

Exits with 1 if any check fails.
"""

import argparse
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import draccus
from lerobot.robots import make_robot_from_config
from lerobot.scripts.lerobot_teleoperate import TeleoperateConfig
from lerobot.teleoperators import make_teleoperator_from_config

# Accepted supply voltage. The follower has 12 V servos; the leader's are rated for 7.4 V at most.
FOLLOWER_VOLTS = (10.5, 13.0)
LEADER_VOLTS = (4.5, 7.4)
# Largest accepted difference between the arms: degrees, or percent for the gripper.
# The follower jumps to the leader's pose when teleoperation starts.
MAX_POSE_DIFF = 15.0
MIN_FPS_RATIO = 0.9
CAMERA_TEST_S = 3.0


def report(ok: bool, name: str, detail: str) -> bool:
    print(f"[{'OK' if ok else 'FAIL':>4}] {name}: {detail}")
    return ok


def first_line(error: Exception) -> str:
    return (str(error).strip() or type(error).__name__).splitlines()[0]


def check_arm(name: str, arm, volt_range: tuple[float, float]) -> tuple[bool, dict[str, float] | None]:
    """Check voltage and calibration. Returns the joint positions if the calibration is valid."""
    try:
        arm.bus.connect()
    except Exception as e:
        return report(False, name, f"no connection: {first_line(e)}"), None
    try:
        volts = [v / 10 for v in arm.bus.sync_read("Present_Voltage", normalize=False, num_retry=5).values()]
        low, high = volt_range
        volts_ok = report(
            low <= min(volts) and max(volts) <= high,
            f"{name} voltage",
            f"{min(volts):.1f}-{max(volts):.1f} V (accepted {low}-{high} V)",
        )
        calibrated = bool(arm.calibration) and arm.bus.is_calibrated
        detail = "matches the motors" if calibrated else "missing or differs from the motors"
        report(calibrated, f"{name} calibration", detail)
        pose = arm.bus.sync_read("Present_Position", num_retry=5) if calibrated else None
        return volts_ok and calibrated, pose
    except Exception as e:
        return report(False, name, f"read failed: {first_line(e)}"), None
    finally:
        arm.bus.disconnect(disable_torque=False)


def check_pose(follower: dict[str, float], leader: dict[str, float]) -> bool:
    diffs = {joint: leader[joint] - follower[joint] for joint in follower}
    worst = max(diffs, key=lambda joint: abs(diffs[joint]))
    ok = abs(diffs[worst]) <= MAX_POSE_DIFF
    report(ok, "same pose", f"largest difference {diffs[worst]:+.1f} at {worst} (accepted {MAX_POSE_DIFF:.0f})")
    if not ok:
        for joint, diff in diffs.items():
            print(f"         {joint:<14} follower {follower[joint]:7.1f}  leader {leader[joint]:7.1f}  diff {diff:+7.1f}")
    return ok


def measure_fps(camera) -> float:
    camera.connect()
    try:
        frames, start = 0, time.perf_counter()
        while time.perf_counter() - start < CAMERA_TEST_S:
            camera.async_read(timeout_ms=1000)
            frames += 1
        return frames / (time.perf_counter() - start)
    finally:
        if camera.is_connected:
            camera.disconnect()


def check_cameras(cameras: dict) -> bool:
    """Stream all cameras at the same time, as LeRobot does."""
    if not cameras:
        return True
    results = []
    with ThreadPoolExecutor(len(cameras)) as pool:
        futures = {name: pool.submit(measure_fps, camera) for name, camera in cameras.items()}
        for name, future in futures.items():
            try:
                fps, target = future.result(), cameras[name].fps
                results.append(report(fps >= MIN_FPS_RATIO * target, f"{name} camera", f"{fps:.1f} of {target} fps"))
            except Exception as e:
                results.append(report(False, f"{name} camera", first_line(e)))
    return all(results)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config_path", type=Path, required=True)
    args = parser.parse_args()

    cfg = draccus.parse(TeleoperateConfig, config_path=args.config_path, args=[])
    follower = make_robot_from_config(cfg.robot)
    leader = make_teleoperator_from_config(cfg.teleop)

    follower_ok, follower_pose = check_arm("follower", follower, FOLLOWER_VOLTS)
    leader_ok, leader_pose = check_arm("leader", leader, LEADER_VOLTS)
    if follower_pose and leader_pose:
        pose_ok = check_pose(follower_pose, leader_pose)
    else:
        pose_ok = report(False, "same pose", "not checked, because an arm failed")
    cameras_ok = check_cameras(follower.cameras)

    ok = follower_ok and leader_ok and pose_ok and cameras_ok
    print("\nReady." if ok else "\nNot ready: fix the failed checks first.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
