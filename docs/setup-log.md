# Setup log

Dated notes on setup steps, decisions and gotchas. Newest first.

## 2026-12-30 First policy evaluation (Linux)

- ACT, 50 demonstrations, 25,000 steps, task "Pick up the apple and place it in the basket": **8 of 19 trials worked**. A 20th was ended by accident after 2 s and isn't counted. Some failed trials were ended before the 30 s limit.
- Right of the basket: 6 of 12. Below it: 2 of 7. Below the basket the gripper closed more than one apple width from the apple in all 5 failures. To the right it aimed close enough, but failed to grip or hold the apple. Aim is estimated from the joint angles, to about half an apple width.
- The gripper dragged the basket in 5 trials. Fix the basket to the table.
- Predicting more often (`n_action_steps` below 100) probably won't help: on the recorded trials, predictions made closer to the apple missed by about as much.
- `Relative goal position magnitude had to be clamped` means `max_relative_target` limited a step. Here by about 1°, which is harmless.
- Recorded 30 more demonstrations instead of changing the model: 20 below the basket and 10 to the right, 80 in total (25,229 frames). The apple ends up in the basket in all 30. The basket was turned slightly in 11 of them.
- Trained from scratch on all 80 for 40,000 steps, about as many passes over the data (12.7 epochs) as the first run: 2 h 50 min, `l1_loss` 0.70 to 0.085.
- **Second test: 6 of 19 trials worked**, with the apple in roughly the same 19 places. Right of the basket 6 of 12 (same as before), below it 0 of 7 (2 of 7 before). With this few trials, 8 and 6 of 19 are not clearly different. Several trials were ended after one failed try, before the 30 s limit; one of the six successes came on its second try.
- Why it didn't help, estimated from the joint angles and by running both policies on the recorded test images:
  - Below the basket the typical miss shrank from about 4.4 to 3.2 cm, still too far off to grip. It aims to the same side each time, and the policy makes the same error offline, so the cause isn't the arm, the control rate or a moved camera.
  - To the right it aims within about 1.5 cm, as before. In 4 of the 6 failures it aimed that close but didn't grip or hold the apple.
  - On demonstrations it was trained on, the aim kept improving through training (below the basket 2.4 to 1.5 cm). On the test images below the basket it stayed at 3.1-3.4 cm from 10,000 to 40,000 steps. Longer training alone is therefore unlikely to fix it.
- Lesson: 80 demonstrations were too few for an area this large. Use a smaller area next time, and test it before widening it.

## 2026-12-29 Ready to train (Linux)

- The top-down camera is on its printed arm. Demonstrations recorded before this can't be mixed with new ones, because the view has changed.
- Installed the training dependency with `pip install -e ".[accelerate-dep]"` in the LeRobot checkout. The `training` extra also installs Trackio, which needs `orjson`; its latest version (3.13.0) has unpatched critical flaws. Train with `--trackio.enable=false` instead.
- Added `scripts/view_cameras.py`, which shows both cameras live without the arms.
- Recording stopped twice with `Failed to sync read 'Present_Position'`: all of the follower's motors went silent, the second time for more than 1 s, and then answered again. Raising `num_read_retries` to 20 wasn't enough. `scripts/watch_motors.py` shows which motors drop out while the cables are moved, and found a broken connection between the shoulder lift and elbow motors. After that was fixed, 27 demonstrations were recorded in one go without a dropout. Finished episodes are kept, and `--resume=true` with `--dataset.root` continues the same dataset.
- Recorded 50 demonstrations of one apple into a basket: 15,931 frames, mostly 8-12 s each. The basket and cameras stay fixed, and the apple starts at different places across the reachable table area, so the policy has to locate it. More of them start to the right of the basket than elsewhere.
- The cameras give 15-25 fps instead of 30 in dim light, because `exposure_dynamic_framerate` is on, so some recorded images are repeated. Turning it off gives 30 fps but darker images; left on to keep this dataset consistent.
- Training speed for ACT with batch size 8 on the RTX 3070 Laptop: 0.25 s per step on the charger, 2.3 s on battery (40 W limit).
- Trained ACT for 25,000 steps (12.5 epochs) in 1 h 52 min. `l1_loss` fell from 0.70 to 0.091 and was still falling slowly. All 50 demonstrations were used for training, so this says nothing about overfitting. The first run on the follower worked (`lerobot-rollout --strategy.type=base`, 25,000-step checkpoint).
- LeRobot has no early stopping. `--dataset.eval_split=0.1 --eval_steps=1000` holds out the last 10 % of the episodes and prints `eval_loss`. Checkpoints are saved every 5,000 steps, so versions can be compared on the arm instead.
- With the Rerun window open on battery, the policy ran at about 25 Hz instead of 30 (`Control loop is running slower`). After the window was closed, the next attempt ran at 29 Hz, with only a short pause at each new prediction (every 100 steps). Use `--display_data=false` for trials.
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
