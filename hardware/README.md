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

- Follower servo voltage: 7.4 V or 12 V (check before connecting the power supply)
- Follower port (Windows / Linux):
- Leader port (Windows / Linux):

## Cameras

| Camera | Role | Notes |
|--------|------|-------|
| Logitech C922 Pro Stream | top-down view | |
| InnoMaker 1080p USB UVC, 121° | wrist (planned) | built-in mic, could be used for voice commands |

## Print settings (Bambu Lab X2D)

| Part | Material | Layer height | Infill | Supports | Notes |
|------|----------|--------------|--------|----------|-------|
| | | | | | |

## Bill of materials / extras

- Screw kit M2/M3, heat-set inserts, washers and nuts, cable ties (see the vault note `04 Projects/SO-ARM101.md`)
