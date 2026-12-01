#!/usr/bin/env bash
# Usage: scripts/save_map.sh [name]   (run while the simulation + SLAM are running)
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
NAME="${1:-room}"
source /opt/ros/jazzy/setup.bash
source "$ROOT/install/setup.bash"
# 1) Occupancy grid (.pgm + .yaml) for Nav2 / map_server
ros2 run nav2_map_server map_saver_cli -f "$ROOT/maps/$NAME"
# 2) slam_toolbox pose graph (.posegraph + .data) so mapping can be resumed later
ros2 service call /slam_toolbox/serialize_map slam_toolbox/srv/SerializePoseGraph \
  "{filename: '$ROOT/maps/${NAME}_posegraph'}"
