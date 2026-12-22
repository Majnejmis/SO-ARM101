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
- Follower port (Windows / Linux): COM5 / `/dev/serial/by-id/usb-1a86_USB_Single_Serial_5C85010102-if00`
- Leader port (Windows / Linux): COM6 / `/dev/serial/by-id/usb-1a86_USB_Single_Serial_5C85009782-if00`

## Cameras

| Camera | Role | Notes |
|--------|------|-------|
| Logitech C922 Pro Stream | top-down view | |
| InnoMaker 1080p USB UVC, 121° | wrist (planned) | built-in mic, could be used for voice commands |

## Print settings (Bambu Lab X2D)

Base settings, used for all arm parts (follower and leader) unless a row below says otherwise:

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

**Why PETG:** it's tougher and handles heat better than PLA, which helps around the servos, since the 12 V follower servos warm up under load. The colour doesn't matter for function.

**Zero-gap supports:** PETG and PLA don't bond, so the PLA interface peels off cleanly even with no gap, and the supported surfaces come out smooth. A 0 mm gap only works with a different interface material: PETG on PETG would fuse to the part.

### Per-part notes

| Part | Changes from the base settings | Result / notes |
|------|-------------------------------|----------------|
| | | |

## Bill of materials / extras

- Screw kit M2/M3, heat-set inserts, washers and nuts, cable ties (see the vault note `03 Projects/SO-ARM101.md`)
