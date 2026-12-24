# SO-ARM101

A leader/follower SO-ARM101 robot arm that I built and run with [LeRobot](https://github.com/huggingface/lerobot). It currently does teleoperation with two cameras, and records and replays demonstrations. Next, I'm training it to put products on a shelf.

![The follower arm picks up a small milk carton and places it on a box](docs/media/milk_replay.webp)

*The follower replays a demonstration recorded by teleoperation. The movement is recorded, not a trained policy; training is next.*

## Status

*Updated 2026-12-23*

| Step | State |
|------|-------|
| Print and assemble both arms | Done |
| Set servo IDs | Done ([setup log](docs/setup-log.md)) |
| Calibrate both arms | Done ([setup log](docs/setup-log.md)) |
| Teleoperation with wrist and top-down cameras | Done ([setup log](docs/setup-log.md)) |
| Record 5 test demonstrations (milk carton onto a box) | Done |
| Replay a recorded demonstration on the follower | Done |
| Print and mount the top-down camera arm | **Next** |
| Print a [compliant gripper](https://github.com/TheRobotStudio/SO-ARM100/tree/main/Optional/Compliant_Gripper) in TPU 95A HF | Planned |
| Record about 50 demonstrations: milk carton onto a shelf | Planned |
| Train an ACT policy and measure its success rate over 20 trials | Planned |
| Tidy the cabling: USB hub, and zip ties for the wrist camera cable | Planned |
| Sort cubes by colour | Planned |
| Simulate the [LeKiwi](https://github.com/SIGRobotics-UIUC/LeKiwi) mobile base in MuJoCo with [lekiwi_ros2](https://github.com/adityakamath/lekiwi_ros2), including a model of my apartment | Planned |
| Tablet streaming, voice commands, LeKiwi hardware | Planned |
| Isaac Lab simulation | Later, after MuJoCo |

Hardware details and print settings are in [hardware/README.md](hardware/README.md).

## Usage

Needs LeRobot (tested with 0.7.2) and two calibrated arms, see the [setup log](docs/setup-log.md). Change the ports and camera paths in `configs/so101_linux.yaml` to your own, and put both arms in the same pose.

```bash
# Check voltage, calibration, pose and cameras. Doesn't move the arms.
python scripts/check_setup.py --config_path=configs/so101_linux.yaml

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
├── sim/                 # MuJoCo scenes first, Isaac Lab tasks later
├── lekiwi/              # mobile-base specifics (Pi 5 setup, base config)
└── docs/                # setup notes, decisions, gotchas
```

Not in git: datasets (they go to the Hugging Face Hub), checkpoints, outputs, wandb runs.

## License

[Apache-2.0](LICENSE). LeRobot and the SO-ARM101 design are separate upstream projects with their own licenses.
