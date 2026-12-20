# Hardware

Upstream STLs and BOM: https://github.com/TheRobotStudio/SO-ARM100 (SO-101 folder). Link to them here; don't copy them.

## Servos (Feetech STS3215)

Check the gear ratios against your kit and the LeRobot SO-101 docs. The leader arm uses a different gear ratio at each joint, so **label every servo** once its ID is set.

| ID | Joint         | Follower | Leader |
|----|---------------|----------|--------|
| 1  | shoulder_pan  | 1/345    | 1/191  |
| 2  | shoulder_lift | 1/345    | 1/345  |
| 3  | elbow_flex    | 1/345    | 1/191  |
| 4  | wrist_flex    | 1/345    | 1/147  |
| 5  | wrist_roll    | 1/345    | 1/147  |
| 6  | gripper       | 1/345    | 1/147  |

- Kit: Seeed AI Arm Servo Motor Kit Pro
  - Follower: 12 V servos, powered by the **12 V** supply
  - Leader: 7.4 V servos, powered by the **5 V** supply
- Driver board: Seeed Studio Bus Servo Driver Board for XIAO v1.0. USB mode needs the front 2-pin jumper cap on and the back solder bridge closed. No XIAO module is plugged in.
- The two 3-pin connectors on each servo are equivalent (same bus); use either one for daisy-chaining.
- Follower port (Windows / Linux): COM5 /
- Leader port (Windows / Linux): COM6 /

## Cameras

| Camera | Role | Notes |
|--------|------|-------|
| Logitech C922 Pro Stream | top-down view | |
| InnoMaker 1080p USB UVC, 121Â° | wrist (planned) | built-in mic, could be used for voice commands |

## Print settings (Bambu Lab X2D)

| Part | Material | Layer height | Infill | Supports | Notes |
|------|----------|--------------|--------|----------|-------|
| | | | | | |

## Bill of materials / extras

- Screw kit M2/M3, heat-set inserts, washers and nuts, cable ties (see the vault note `04 Projects/SO-ARM101.md`)
