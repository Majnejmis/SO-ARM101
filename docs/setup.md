# Setup

What I did to get from printed parts to a trained policy, and what to watch out for. LeRobot's [SO-101 guide](https://huggingface.co/docs/lerobot/so101) covers the basics. Servo IDs were set on Windows, everything else was done on Ubuntu 24.04.

## 1. Install LeRobot

I use version 0.7.2 from source (commit `7b8becc36`) in a conda env with Python 3.12. In the LeRobot checkout:

```bash
pip install -e ".[core_scripts,feetech,accelerate-dep]"
```

`accelerate-dep` is for training. I avoid the `training` extra because it also installs Trackio, which needs `orjson`, and its latest version when I installed (3.13.0) had unpatched critical flaws. That's why the training command has `--trackio.enable=false`.

## 2. Set the servo IDs

Connect one servo at a time and label each one afterwards. Leader servos must match their joint's [gear ratio](../hardware/README.md#servos-feetech-sts3215).

```bash
lerobot-setup-motors --robot.type=so101_follower --robot.port=<follower port>
lerobot-setup-motors --teleop.type=so101_leader --teleop.port=<leader port>
```

On Linux, use the paths in `/dev/serial/by-id/`: `ttyACM*` numbers depend on the plug-in order.

## 3. Calibrate

```bash
lerobot-calibrate --robot.type=so101_follower --robot.port=<follower port> --robot.id=follower
lerobot-calibrate --teleop.type=so101_leader --teleop.port=<leader port> --teleop.id=leader
```

- **Centre `wrist_roll` before the first Enter:** gripper straight forward, moving jaw on top, camera to the side. LeRobot uses this position as zero and doesn't check it.
- **Check the saved ranges.** A joint that is barely moved is saved without a warning. The four arm joints should span roughly 190-220°.

My results are in `calibration/` as a backup. They only fit my arms.

## 4. Cameras and config

Put your own ports and camera paths in `configs/so101_linux.yaml`. `python scripts/view_cameras.py --config_path=configs/so101_linux.yaml` shows the cameras live, with the arms off.

- Use good light. In a dim room the cameras drop from 30 to 15-25 fps, and some recorded images are repeated.
- Fix the cameras and the basket in place before recording. If the view changes, old demonstrations can't be mixed with new ones.

## 5. Record, train and run

The commands are in the [README](../README.md#usage).

- **Motors stop answering** (`Failed to sync read 'Present_Position'`): probably a loose cable. `python scripts/watch_motors.py --config_path=configs/so101_linux.yaml` shows which motors drop out while you move the cables. The arm goes limp, so support it.
- **Continue a stopped recording** with `--resume=true --dataset.root=<dataset folder>`. Finished episodes are kept.
- **Train on the charger:** 0.25 s per step, against 2.3 s on battery.
- **Turn off the live view when testing a policy** (`--display_data=false`). With it open on battery, the control loop dropped from 30 to about 25 Hz.
