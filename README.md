# robot_sim_ws — differential-drive robot, 2D lidar SLAM (ROS 2 Jazzy + Gazebo Harmonic)

Target: Linux Mint 22.x / Ubuntu 24.04 (noble), ROS 2 Jazzy, Gazebo Harmonic (gz-sim 8).

## Layout
| Path | Purpose |
|---|---|
| `src/diffbot_description` | xacro/URDF model, Gazebo DiffDrive + lidar config, RViz view |
| `src/diffbot_gazebo` | SDF world, ROS<->Gazebo bridge config, simulation launch |
| `src/diffbot_slam` | slam_toolbox parameters, launch, RViz config |
| `src/diffbot_bringup` | One-command launch (sim + SLAM + RViz) |
| `scripts/` | `check_env.sh`, `build.sh`, `run_slam.sh`, `teleop.sh`, `save_map.sh` |
| `maps/` | Saved maps (git-ignored) |

## Quick start
```bash
./scripts/check_env.sh       # toolchain check
./scripts/build.sh           # rosdep + colcon build --symlink-install
./scripts/run_slam.sh        # terminal 1: Gazebo + SLAM + RViz
./scripts/teleop.sh          # terminal 2: drive (i/j/l/, keys; k = stop)
./scripts/save_map.sh room   # terminal 3: write maps/room.{pgm,yaml}
```

## Bring-up checkpoints (run one at a time when debugging)
1. Model only: `ros2 launch diffbot_description display.launch.py`
2. Simulator:   `ros2 launch diffbot_gazebo sim.launch.py` then
   `ros2 topic hz /scan` (~10 Hz), `ros2 topic echo /odom --once`
3. Full stack:  `ros2 launch diffbot_bringup sim_slam.launch.py`
   TF tree check: `ros2 run tf2_tools view_frames` -> map -> odom -> base_footprint -> base_link -> {wheels, casters, lidar_link}

## Notes
* Every ROS node uses `use_sim_time:=true`; the bridge publishes `/clock`.
* Joint-state bridge topic is `/world/example_world/model/diffbot/joint_state`;
  update `diffbot_gazebo/config/bridge.yaml` if you rename the world or the model.
* If the lidar scan is empty or Gazebo crashes on your GPU, change `ogre2` to `ogre`
  in `worlds/example_world.sdf` (Sensors plugin).
