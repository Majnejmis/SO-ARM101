# Setup log

Dated notes on setup steps, decisions and gotchas. Newest first.

## 2026-12-22 First teleoperation (Linux)

The follower follows the leader, without cameras. Same LeRobot version as the calibration below.

```bash
lerobot-teleoperate \
  --robot.type=so101_follower --robot.port=<follower port> --robot.id=follower \
  --robot.max_relative_target=10.0 \
  --teleop.type=so101_leader --teleop.port=<leader port> --teleop.id=leader
```

- Put both arms in the same pose first: the follower moves to match the leader as soon as the program starts.
- `max_relative_target=10.0` keeps each target within 10° of the follower's current position, as a precaution for the first run.
- On `Ctrl+C` the motors go limp and the arm drops, so hold it.

## 2026-12-22 Both arms calibrated (Linux)

LeRobot 0.7.2 from source, commit `7b8becc36`. Results are backed up in `calibration/`. Ports are in [hardware/README.md](../hardware/README.md).

```bash
lerobot-calibrate --robot.type=so101_follower --robot.port=<follower port> --robot.id=follower
lerobot-calibrate --teleop.type=so101_leader --teleop.port=<leader port> --teleop.id=leader
```

- Hold every joint in the middle of its range, including `wrist_roll`, and press Enter. Then move every joint except `wrist_roll` to both end stops and press Enter again.
- **Set `wrist_roll` carefully at the first Enter.** With the gripper pointing straight forward, the moving jaw is on top and the wrist camera is to the side. LeRobot takes this position as zero and ignores the end stops for this joint, so it gives no warning if it is wrong. The follower was first calibrated about 90° off, which showed up as a 90° difference between the arms in the same pose. Fix: measured both end stops (336° apart) and set the follower's `wrist_roll` homing offset to the midpoint, from -726 to -1729, in the motor and the JSON.
- Before the first teleoperation, compare the joint readings of both arms in the same pose. After the fix, all six joints agreed within about 8°.
- **Check the saved ranges.** The first follower run recorded `shoulder_pan` as 2043–2049, because the base was hardly moved. LeRobot only rejects a joint that didn't move at all, so it saved this without a warning. After redoing it, the four arm joints span about 2200–2600 steps (193–221°) on both arms, out of 4096 per turn.
- To redo a calibration, run the same command and type `c` at the prompt. Pressing only Enter keeps the old values.

## 2026-12-20 Servo IDs set (Windows)

- Ran `lerobot-setup-motors` for the follower (`so101_follower`, COM5, 12 V supply) and the leader (`so101_leader`, COM6, 5 V supply). One servo connected at a time; the script goes from the gripper (ID 6) down to shoulder_pan (ID 1). Every servo was labelled (F1–F6, L1–L6).
- Any follower servo can take any ID, since all six are identical (1/345). Leader servos must match their joint's gear ratio (see `hardware/README.md`).
- The 7.4 V leader servos run on 5 V: 7.4 V is their maximum voltage. At 5 V they have less torque, which is fine for an arm that is moved by hand.
- On Windows, each driver board keeps its own COM number whichever USB port it's in, because the USB-serial chip reports a unique serial number. On Linux, use `/dev/serial/by-id/...` instead of `ttyACM*`, whose numbers depend on plug-in order.
- The Seeed "Bus Servo Driver Board for XIAO" is not a Waveshare board. USB mode needs the front 2-pin jumper cap on and the back solder bridge closed.
