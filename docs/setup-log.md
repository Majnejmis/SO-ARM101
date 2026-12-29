# Setup log

Dated notes on setup steps, decisions and gotchas. Newest first.

## 2026-12-29 Ready to train (Linux)

- The top-down camera is on its printed arm. Demonstrations recorded before this can't be mixed with new ones, because the view has changed.
- Installed the training dependency with `pip install -e ".[accelerate-dep]"` in the LeRobot checkout. The `training` extra also installs Trackio, which needs `orjson`; its latest version (3.13.0) has unpatched critical flaws. Train with `--trackio.enable=false` instead.
- Added `scripts/view_cameras.py`, which shows both cameras live without the arms.
- First task is one fruit into a basket instead of the shelf: it has fewer ways to fail, so it is a simpler first test of recording, training and evaluation.

## 2026-12-22 Teleoperation with cameras (Linux)

- Teleoperation works with the wrist and top-down cameras at 640x480 and 30 fps. All settings are in `configs/so101_linux.yaml`.
- The cameras need good light: in a dim room they only reached 20-24 fps.
- The wrist camera sits on its side, so its image is rotated 90°.
- Added `scripts/check_setup.py`, which checks voltage, calibration, pose and cameras without moving the arms.

## 2026-12-22 Both arms calibrated (Linux)

LeRobot 0.7.2 from source, commit `7b8becc36`. Results are backed up in `calibration/`.

```bash
lerobot-calibrate --robot.type=so101_follower --robot.port=<follower port> --robot.id=follower
lerobot-calibrate --teleop.type=so101_leader --teleop.port=<leader port> --teleop.id=leader
```

- **Centre `wrist_roll` before the first Enter:** gripper straight forward, moving jaw on top, camera to the side. LeRobot uses this position as zero and doesn't check it. The follower ended up about 90° off, so its zero was set to the midpoint between the measured end stops.
- **Check the saved ranges.** A joint that is barely moved is saved without a warning. The four arm joints should span roughly 190-220°.

## 2026-12-20 Servo IDs set (Windows)

- Ran `lerobot-setup-motors` for the follower (`so101_follower`, COM5, 12 V supply) and the leader (`so101_leader`, COM6, 5 V supply). One servo connected at a time; the script goes from the gripper (ID 6) down to shoulder_pan (ID 1). Every servo was labelled (F1–F6, L1–L6).
- Any follower servo can take any ID, since all six are identical (1/345). Leader servos must match their joint's gear ratio (see `hardware/README.md`).
- The 7.4 V leader servos run on 5 V: 7.4 V is their maximum voltage. At 5 V they have less torque, which is fine for an arm that is moved by hand.
- On Windows, each driver board keeps its own COM number whichever USB port it's in, because the USB-serial chip reports a unique serial number. On Linux, use `/dev/serial/by-id/...` instead of `ttyACM*`, whose numbers depend on plug-in order.
- The Seeed "Bus Servo Driver Board for XIAO" is not a Waveshare board. USB mode needs the front 2-pin jumper cap on and the back solder bridge closed.
