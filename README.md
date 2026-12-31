# SO-ARM101

A leader/follower [SO-ARM101](https://github.com/TheRobotStudio/SO-ARM100) robot arm that I built and run with [LeRobot](https://github.com/huggingface/lerobot). I teach it tasks by demonstrating them with the leader arm, aiming at retail-store work such as sorting products and putting them on shelves.

![The follower arm picks up a printed apple and puts it in a basket](docs/media/apple_policy.webp)

*A trained policy (ACT, 80 demonstrations) controls the arm by itself, at normal speed. This is a successful run; most attempts still fail, see [Results](#results).*

## Status

*Updated 2026-12-31*

| Step | State |
|------|-------|
| Build, calibrate and teleoperate with two cameras | Done ([setup](docs/setup.md)) |
| Record demonstrations and train a policy: apple into a basket | Done, but not reliable: 8 of 19 trials at best |
| Fit a [compliant gripper](https://github.com/Vector-Wangel/XLeRobot/blob/main/hardware/SO101_soft_fin.stl) (XLeRobot, TPU) for a better grip | **Next**: printed, not fitted yet |
| Pick the fruit named in an instruction | Planned |
| Put a milk carton on a shelf; sort cubes by colour | Planned |
| Simulate the [LeKiwi](https://github.com/SIGRobotics-UIUC/LeKiwi) mobile base in MuJoCo with [lekiwi_ros2](https://github.com/adityakamath/lekiwi_ros2), including a model of my apartment | Planned |
| Tablet streaming, voice commands, LeKiwi hardware | Planned |
| Isaac Lab simulation | Later, after MuJoCo |

## Results

Task: pick up a printed apple from different places on the table and put it in a basket. The policy is ACT, trained on an RTX 3070 Laptop (8 GB). Both tests used roughly the same 19 apple positions.

| Demonstrations | Training | Apple right of the basket | Apple below the basket | Total |
|---|---|---|---|---|
| 50 | 25,000 steps, 1 h 52 min | 6 of 12 | 2 of 7 | **8 of 19** |
| 80 | 40,000 steps, 2 h 50 min | 6 of 12 | 0 of 7 | **6 of 19** |

The 30 extra demonstrations, mostly below the basket, didn't raise the success rate. With this few trials, 8 and 6 are not clearly different.

- **Below the basket, it aims wrong:** typically by about 3 cm, estimated from the joint angles. Training longer didn't improve this.
- **To the right, it usually aims well enough but fails to grip or hold the apple.** That's why the softer gripper is next.
- **Lesson:** 80 demonstrations were too few for an area this large. Next time I'll start with a smaller area and widen it once it works.

## Usage

Follow the [setup guide](docs/setup.md) first. Then put both arms in the same pose and run these from the repo:

```bash
# Check voltage, calibration, pose and cameras. Doesn't move the arms.
python scripts/check_setup.py --config_path=configs/so101_linux.yaml

# Teleoperate. Ctrl+C stops it and the arm goes limp, so hold it.
lerobot-teleoperate --config_path=configs/so101_linux.yaml

# Record. Right arrow: end the episode or the reset time. Left arrow: redo. Esc: stop.
lerobot-record \
  --config_path=configs/so101_linux.yaml \
  --dataset.repo_id=local/apple-basket \
  --dataset.no_stamp=true \
  --dataset.single_task="Pick up the apple and place it in the basket" \
  --dataset.num_episodes=50 \
  --dataset.episode_time_s=30 \
  --dataset.reset_time_s=60 \
  --dataset.push_to_hub=false

# Train
lerobot-train \
  --dataset.repo_id=local/apple-basket \
  --policy.type=act \
  --policy.device=cuda \
  --policy.push_to_hub=false \
  --trackio.enable=false \
  --batch_size=8 \
  --steps=25000 \
  --save_freq=5000 \
  --output_dir=outputs/train/act_apple \
  --job_name=act_apple

# Run the policy for 30 s. The arm moves by itself, so keep clear.
lerobot-rollout \
  --strategy.type=base \
  --config_path=configs/so101_linux.yaml \
  --policy.path=outputs/train/act_apple/checkpoints/last/pretrained_model \
  --robot.max_relative_target=20.0 \
  --task="Pick up the apple and place it in the basket" \
  --duration=30
```

Servos, power and print settings are in [hardware/README.md](hardware/README.md).
