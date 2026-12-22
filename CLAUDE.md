# SO-ARM101

A learning project and portfolio piece for a robotics career. Roadmap: **SO-ARM101** (now) → **LeKiwi** (the SO-101 arm on a mobile base driven by a Raspberry Pi 5). The repo is private for now and will be made public, so keep it portfolio-ready.

## Goal
Build an SO-ARM101 (leader + follower) with a wrist camera that:
- does teleoperation and imitation learning with LeRobot
- streams camera views to a tablet
- takes voice commands ("pick up X, put it in Y")
- learns retail-store tasks such as sorting objects and moving them to a different location

A URDF of the arm will be simulated in Isaac Lab.

## Hardware
- SO-ARM101 kit (Feetech STS3215 servos), printed on a Bambu Lab X2D
- Cameras:
  - Logitech C922 Pro Stream (top-down view)
  - InnoMaker 1080p USB UVC camera (121° wide angle, built-in mic), planned as the wrist camera
- Laptop: Lenovo Legion 5 Pro, RTX 3070 Laptop (8 GB VRAM), dual boot Windows 11 / Linux. The repo is cloned on both and synced through GitHub.
- Raspberry Pi 5 (8 GB), for LeKiwi

## Upstream references
- LeRobot: https://github.com/huggingface/lerobot
- TheRobotStudio SO-ARM100/101 (STLs, BOM): https://github.com/TheRobotStudio/SO-ARM100
- Seeed Studio wiki (assembly, servo setup)
- Isaac Lab: https://github.com/isaac-sim/IsaacLab
- LeKiwi: https://github.com/SIGRobotics-UIUC/LeKiwi

## Conventions
- LeRobot is a **dependency**. Don't copy its source into this repo. Put our own code in `src/so_arm/` and entry points in `scripts/`.
- Link to upstream STLs and docs; don't copy them. Our own CAD (mounts, end-effectors) goes in `hardware/`.
- Datasets, checkpoints, outputs and wandb runs stay out of git (they go to the HF Hub or local storage).
- Back up calibration JSONs to `calibration/` after every recalibration (LeRobot keeps them in `~/.cache/huggingface/lerobot/calibration`).
- Record decisions and setup gotchas in `docs/` with dates.
- Create a folder when its first real file appears, not before (the planned layout is in README.md).
- Environments: a conda env called `lerobot` for LeRobot work and a separate one for Isaac Lab. Never install into `base`.
- Line endings are LF (see `.gitattributes`). Code must work on both Windows and Linux, so use `pathlib` and don't hardcode serial ports.

## Project notes
The planning notes live in the Obsidian vault:
- Windows: a local path
- Linux: a local path

Notes in the vault:
- `03 Projects/SO-ARM101.md`: print list, components, goals
- `06 Wiki/Robotics.md`: roadmap and tools

The vault has its own `CLAUDE.md` with editing rules: Claude may only write in the Wiki folder unless asked.

Some vault notes are in Swedish. The vault is for plans and ideas; this repo is for code, configs and technical docs.
