# SO-ARM101

A leader/follower SO-ARM101 robot arm: teleoperation and imitation learning with LeRobot, aimed at retail-store tasks (sorting objects, moving them to another location). Later: camera streaming to a tablet, voice commands, simulation in Isaac Lab, and moving the arm onto a LeKiwi mobile base (Raspberry Pi 5).

The repo is private for now and will be made public. It has two readers, and every change should serve both:
- **Someone reproducing the build**, with basic robotics knowledge: can they follow the steps and get the same result?
- **An employer**: can they quickly see what works, what was hard, and why it was built this way?

## Where information lives
Each fact has one home. Link to it instead of repeating it.

| File | Contents |
|------|----------|
| `README.md` | Front page: what it is, demo, current status, how to reproduce it, planned layout |
| `hardware/README.md` | Servos, gear ratios, power, ports, cameras, print settings, BOM |
| `docs/setup-log.md` | Dated setup steps, decisions and gotchas, newest first. A few short bullets per entry: what was done and what a reader needs to know, not how a problem was debugged |
| `CLAUDE.md` | How to work in this repo |

Create a folder or file when it has real content, not before. The planned layout is in `README.md`.

## Documentation rules
- **Only claim what works.** Something is done once it has run on the real hardware (or in sim, if it is a sim result). Label everything else as planned or in progress.
- **Back claims with evidence:** a video, a command, a config, or a measured result. For policies, give the task, number of demonstrations, number of trials and success rate, including failures.
- **Explain decisions:** what was chosen, the alternative, and why. Real problems and their fixes are worth documenting.
- **Make steps reproducible:** exact commands, the OS they were run on, versions, and what success looks like. Test commands before documenting them.
- **Credit upstream:** make clear what comes from LeRobot, TheRobotStudio or Seeed, and what was built here.
- **Keep it short:** plain English, no marketing language, no generic robotics background. Link to upstream docs instead.

### Keep the README status current
The Status section in `README.md` must always show what is done, what is being worked on now, and what comes next.
- Update it in the same commit as the work that changes it, without being asked.
- At the start of a session, compare it with the actual state of the repo and hardware, and fix it if it is out of date.
- Mark a step done only when it has been verified. Update the date whenever the status changes.

### Update docs with the change
When a change affects what the project can do or how it is set up, update the matching doc in the same change:
- step started or finished → Status in `README.md`
- hardware, wiring or port change → `hardware/README.md`
- decision, gotcha or completed setup step → dated entry in `docs/setup-log.md`
- new convention, or a statement here that is no longer true → this file

## Technical conventions
- LeRobot is a **dependency**, installed from a source checkout outside this repo. Don't copy its source here. Its API changes between versions, so read the installed code before relying on docs or memory, and record the version or commit that a documented procedure was tested with.
- Our own code goes in `src/so_arm/`, entry points in `scripts/`, our own CAD in `hardware/`. Link to upstream STLs and docs; don't copy them.
- Environments: conda env `lerobot` for LeRobot work, and a separate one for Isaac Lab when that work starts. Never install into `base`.
- Code must work on both Windows and Linux (the laptop dual-boots, and the repo is synced through GitHub). Use `pathlib` and LF line endings, and don't hardcode serial ports. On Linux, use `/dev/serial/by-id/` and `/dev/v4l/by-id/` paths.
- The GPU is an RTX 3070 Laptop with 8 GB VRAM. Take that into account when choosing policies and batch sizes.
- Calibration: after every recalibration, copy the JSONs from `~/.cache/huggingface/lerobot/calibration` to `calibration/`.
- Datasets, checkpoints, outputs and wandb runs stay out of git (HF Hub or local storage).

## Hardware safety
- **The follower runs on 12 V and the leader on 5 V.** Never connect the 12 V supply to the leader: its servos are rated for 7.4 V at most.
- Get the user's go-ahead before running anything that moves an arm. For the first run of new motion code, limit the step size (`max_relative_target`).

## Upstream references
- LeRobot: https://github.com/huggingface/lerobot
- SO-ARM100/101 (STLs, BOM): https://github.com/TheRobotStudio/SO-ARM100
- Isaac Lab: https://github.com/isaac-sim/IsaacLab
- LeKiwi: https://github.com/SIGRobotics-UIUC/LeKiwi

## Privacy
This repo will be public, and so will its git history. Never commit personal information: names, email addresses, usernames in file paths, personal or career plans, network names, tokens, or photos and videos that show private details.
- Before each commit, check the staged diff and the commit author. Commit with the GitHub `noreply` address.
- Write paths relative to the repo or with `~`, never with a username.
- Machine-specific and personal notes go in `CLAUDE.local.md`, which is gitignored. It holds the location of the planning notes; each machine needs its own copy.
