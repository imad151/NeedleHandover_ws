# dVRK needle handover workspace

ROS 2 workspace that connects two simulated da Vinci Research Kit arms (patient-side manipulators) to a surgical needle in NVIDIA Isaac Sim.

## How it works

- `needle_pub.py` runs in Isaac Sim's script editor and publishes the needle pose as a 4 × 4 matrix on `needle_pose`.
- `position_pub.py` receives the pose, converts it to each arm's base frame, solves inverse kinematics and publishes joint commands to `/PSM_L/joint_commands` and `/PSM_R/joint_commands`.
- `dvrkKinematics.py` has the forward kinematics, analytic inverse kinematics and Jacobian of the arm.
- `needlepose_msg` defines the pose message. The scene is in `psm_isaac/usd/`.

## Run

```bash
colcon build
source install/setup.bash
ros2 run psm_isaac position_pub
```

Open `src/psm_isaac/usd/stage.usd` in Isaac Sim, paste `needle_pub.py` into the script editor, run it, and press Play.

## Status

Both arms move to the needle. The grasp and handover sequence is not implemented.
