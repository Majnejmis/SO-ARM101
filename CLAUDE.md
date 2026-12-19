# SO-ARM101

A learning project and stepping stone toward a robotics career. It's stage 2 of a longer roadmap: drawing robot → **robot arm** → SLAM rover → quadruped.

## Goal
Build an SO-ARM101 (leader + follower) with a wrist camera that:
- does teleoperation and imitation learning with LeRobot
- streams camera views to a tablet
- takes voice commands ("pick up X, put it in Y")
- learns retail-store tasks such as sorting objects and moving them to a different location

A URDF of the arm will be simulated in Isaac Lab.

## Hardware
- SO-ARM101 kit (Feetech STS3215 servos), printed on a Bambu Lab X2D
- Laptop: Lenovo Legion 5 Pro, RTX 3070 Laptop (8 GB VRAM), Windows 11
- Also on hand: Raspberry Pi 4 (8 GB) and a Pi camera

## Upstream references
- LeRobot: https://github.com/huggingface/lerobot
- TheRobotStudio SO-ARM100/101 (STLs, BOM): https://github.com/TheRobotStudio/SO-ARM100
- Seeed Studio wiki (assembly, servo setup)
- Isaac Lab: https://github.com/isaac-sim/IsaacLab

## Conventions
- LeRobot is a **dependency**. Don't copy its source into this repo. Put our own code in `src/so_arm/` and entry points in `scripts/`.
- Link to upstream STLs and docs; don't copy them. Our own CAD (mounts, end-effectors) goes in `hardware/`.
- Datasets, checkpoints, outputs and wandb runs stay out of git (they go to the HF Hub or local storage).
- Back up calibration JSONs to `calibration/` after every recalibration (LeRobot keeps them in `~/.cache/huggingface/lerobot/calibration`).
- Record decisions and setup gotchas in `docs/` with dates.
- Create a folder when its first real file appears, not before.

## Project notes
The planning notes live in the Obsidian vault, at a local path:
- `04 Projects/SO-ARM101.md`: print list, components, goals
- `07 Wiki/Robotics.md`: roadmap and tools

Some vault notes are in Swedish. The vault is for plans and ideas; this repo is for code, configs and technical docs.
