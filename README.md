# SO-ARM101

My SO-ARM101 robot arm build: teleoperation and imitation learning with [LeRobot](https://github.com/huggingface/lerobot), wrist and top-down cameras, voice commands, and simulation in Isaac Lab. Next step: putting the arm on a [LeKiwi](https://github.com/SIGRobotics-UIUC/LeKiwi) mobile base.

**Status:** printing parts.

## Planned structure

Folders are created when their first real file exists.

```
SO-ARM101/
├── CLAUDE.md            # context for Claude Code
├── README.md
├── environment.yml      # conda env export (lerobot)
├── pyproject.toml       # our own package; lerobot as a dependency
├── hardware/            # BOM, print settings, servo IDs, wiring, camera mounts
├── calibration/         # backups of LeRobot calibration JSONs
├── configs/             # robot/camera/teleop configs
├── scripts/             # teleop, record, train, eval entry points
├── src/so_arm/          # our own code: voice commands, camera streaming, ...
├── description/         # URDF + meshes (based on TheRobotStudio's SO-101 URDF)
├── sim/                 # Isaac Lab tasks and environments
├── lekiwi/              # mobile-base specifics (Pi 5 setup, base config)
└── docs/                # setup notes, decisions, gotchas
```

Not in git: datasets (they go to the Hugging Face Hub), checkpoints, outputs, wandb runs.
