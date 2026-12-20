# Setup log

Dated notes on setup steps, decisions and gotchas. Newest first.

## 2026-12-20 Servo IDs set (Windows)

- Ran `lerobot-setup-motors` for the follower (`so101_follower`, COM5, 12 V supply) and the leader (`so101_leader`, COM6, 5 V supply). One servo connected at a time; the script goes from the gripper (ID 6) down to shoulder_pan (ID 1). Every servo was labelled (F1–F6, L1–L6).
- Any follower servo can take any ID, since all six are identical (1/345). Leader servos must match their joint's gear ratio (see `hardware/README.md`).
- The 7.4 V leader servos run on 5 V: 7.4 V is their maximum voltage. At 5 V they have less torque, which is fine for an arm that is moved by hand.
- On Windows, each driver board keeps its own COM number whichever USB port it's in, because the USB-serial chip reports a unique serial number. On Linux, use `/dev/serial/by-id/...` instead of `ttyACM*`, whose numbers depend on plug-in order.
- The Seeed "Bus Servo Driver Board for XIAO" is not a Waveshare board. USB mode needs the front 2-pin jumper cap on and the back solder bridge closed.
