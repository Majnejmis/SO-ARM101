# Hardware

STLs and parts list: [TheRobotStudio/SO-ARM100](https://github.com/TheRobotStudio/SO-ARM100) (SO-101 folder). I also used M2/M3 screws, heat-set inserts, washers, nuts and cable ties.

## Servos (Feetech STS3215)

The leader uses different gear ratios, so **label every servo** once its ID is set. Follower servos are all the same.

| ID | Joint         | Follower | Leader |
|----|---------------|----------|--------|
| 1  | shoulder_pan  | 1/345    | 1/191  |
| 2  | shoulder_lift | 1/345    | 1/345  |
| 3  | elbow_flex    | 1/345    | 1/191  |
| 4  | wrist_flex    | 1/345    | 1/147  |
| 5  | wrist_roll    | 1/345    | 1/147  |
| 6  | gripper       | 1/345    | 1/147  |

- **Kit:** Seeed AI Arm Servo Motor Kit Pro
- **Power:** the follower has 12 V servos on a **12 V** supply. The leader has 7.4 V servos on a **5 V** supply. Never connect 12 V to the leader: 7.4 V is its maximum.
- **Driver boards:** Seeed Bus Servo Driver Board for XIAO v1.0, without a XIAO module. USB mode needs the front 2-pin jumper cap on and the back solder bridge closed.
- The two 3-pin connectors on each servo are equivalent, so use either one for daisy-chaining.

## Cameras

- **Top-down:** Logitech C922 Pro Stream, on a printed arm
- **Wrist:** InnoMaker 1080p USB UVC, 121°, mounted on its side (the config rotates the image)

## Print settings (Bambu Lab X2D)

Used for all parts of both arms:

| Setting | Value |
|---------|-------|
| Printer / nozzle | Bambu Lab X2D, 0.4 mm |
| Filament | PETG, matte grey |
| Layer height | 0.2 mm |
| Walls | 2 loops |
| Top / bottom shells | 5 / 3 layers, monotonic |
| Sparse infill | 15 %, grid |
| Supports | Tree supports (PETG) |
| Support interface | PLA Basic from the aux nozzle, with a 0 mm top Z distance and 0 mm interface spacing (2 top interface layers, rectilinear) |
| Orientation | As the STLs are laid out upstream |

**Why PETG:** it's tougher and handles heat better than PLA, which helps around the servos, since the 12 V follower servos warm up under load.

**Zero-gap supports:** PETG and PLA don't bond, so the PLA interface peels off cleanly even with no gap, and the supported surfaces come out smooth. A 0 mm gap only works with a different interface material: PETG on PETG would fuse to the part.
