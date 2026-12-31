# SO-ARM101

A leader/follower SO-ARM101 robot arm that I built and run with [LeRobot](https://github.com/huggingface/lerobot). It currently does teleoperation with two cameras, and records and replays demonstrations. A trained policy also puts a printed apple in a basket by itself, but not reliably yet: 8 of 19 trials at best. Next: a softer gripper, then choosing the fruit named in an instruction, and later products on a shelf.

![The follower arm picks up a printed apple and puts it in a basket](docs/media/apple_policy.webp)

*A trained policy (ACT, 80 demonstrations) controls the arm by itself, shown at normal speed. This is a successful run, filmed after a test where it worked in 6 of 19 trials, see [Status](#status).*

## Status

*Updated 2026-12-30*

| Step | State |
|------|-------|
| Print and assemble both arms | Done |
| Set servo IDs | Done ([setup log](docs/setup-log.md)) |
| Calibrate both arms | Done ([setup log](docs/setup-log.md)) |
| Teleoperation with wrist and top-down cameras | Done ([setup log](docs/setup-log.md)) |
| Record 5 test demonstrations (milk carton onto a box) | Done |
| Replay a recorded demonstration on the follower | Done ([video](docs/media/milk_replay.webp)) |
| Print and mount the top-down camera arm | Done |
| Record 50 demonstrations: one printed fruit into a basket | Done |
| Train an ACT policy on the fruit task | Done ([setup log](docs/setup-log.md)) |
| Run the policy on the follower and measure its success rate | Done: 8 of 19 trials ([setup log](docs/setup-log.md)) |
| Add 30 demonstrations where it misses, retrain and test again | Done: 6 of 19 trials, no improvement ([setup log](docs/setup-log.md)) |
| Fit a [compliant gripper](https://github.com/Vector-Wangel/XLeRobot/blob/main/hardware/SO101_soft_fin.stl) (XLeRobot, TPU 95A HF) | **Next**: printed, not fitted yet |
| Same steps for a shelf task: milk carton onto a shelf | Planned |
| Pick the fruit named in an instruction, with a language-conditioned policy | Planned |
| Tidy the cabling: USB hub, and zip ties for the wrist camera cable | Planned |
| Sort cubes by colour | Planned |
| Tablet streaming, voice commands, Isaac Lab simulation, [LeKiwi](https://github.com/SIGRobotics-UIUC/LeKiwi) mobile base | Planned |

Hardware details and print settings are in [hardware/README.md](hardware/README.md).

## Usage

Needs LeRobot (tested with 0.7.2) and two calibrated arms, see the [setup log](docs/setup-log.md). Change the ports and camera paths in `configs/so101_linux.yaml` to your own, and put both arms in the same pose.

```bash
# Show the cameras live, to check the framing. The arms can be off.
python scripts/view_cameras.py --config_path=configs/so101_linux.yaml

# Check voltage, calibration, pose and cameras. Doesn't move the arms.
python scripts/check_setup.py --config_path=configs/so101_linux.yaml

# If motors stop answering: shows which ones drop out while you move the cables. The arm goes limp.
python scripts/watch_motors.py --config_path=configs/so101_linux.yaml

# Teleoperate with live camera views. Ctrl+C stops it and the arm goes limp, so hold it.
lerobot-teleoperate --config_path=configs/so101_linux.yaml

# Record 5 demonstrations. Right arrow: end the episode or the reset time. Left arrow: redo. Esc: stop.
lerobot-record --config_path=configs/so101_linux.yaml \
  --dataset.repo_id=local/milk-shelf-test \
  --dataset.single_task="Put the milk carton on the shelf" \
  --dataset.num_episodes=5 --dataset.episode_time_s=60 --dataset.reset_time_s=30 \
  --dataset.push_to_hub=false

# Replay one. The arm moves by itself, so start from the recorded pose and keep clear.
# LeRobot adds a timestamp to the dataset name; see ~/.cache/huggingface/lerobot/local
lerobot-replay \
  --robot.type=so101_follower --robot.id=follower --robot.port=<follower port> \
  --robot.max_relative_target=20.0 \
  --dataset.repo_id=local/milk-shelf-test_<timestamp> --dataset.episode=0
```

## Planned structure

Folders are created when their first real file exists.

```
SO-ARM101/
├── CLAUDE.md            # context for Claude Code
├── README.md
├── environment.yml      # conda env export (lerobot)
├── pyproject.toml       # my own package; lerobot as a dependency
├── hardware/            # BOM, print settings, servo IDs, wiring, camera mounts
├── calibration/         # backups of LeRobot calibration JSONs
├── configs/             # robot/camera/teleop configs
├── scripts/             # teleop, record, train, eval entry points
├── src/so_arm/          # my own code: voice commands, camera streaming, ...
├── description/         # URDF + meshes (based on TheRobotStudio's SO-101 URDF)
├── sim/                 # Isaac Lab tasks and environments
├── lekiwi/              # mobile-base specifics (Pi 5 setup, base config)
└── docs/                # setup notes, decisions, gotchas
```

Not in git: datasets (they go to the Hugging Face Hub), checkpoints, outputs, wandb runs.

## License

[Apache-2.0](LICENSE). LeRobot and the SO-ARM101 design are separate upstream projects with their own licenses.
