#!/usr/bin/env bash
# Verifies the toolchain for this project (ROS 2 Jazzy + Gazebo Harmonic).
ok()  { printf '  [ OK ] %s\n' "$1"; }
bad() { printf '  [FAIL] %s\n' "$1"; FAIL=1; }
FAIL=0

[ "${ROS_DISTRO:-}" = "jazzy" ] && ok "ROS_DISTRO=jazzy" || bad "ROS_DISTRO is '${ROS_DISTRO:-unset}' (source /opt/ros/jazzy/setup.bash)"

if command -v gz >/dev/null && gz sim --version 2>/dev/null | grep -q "version 8"; then
  ok "Gazebo Harmonic: $(gz sim --version 2>/dev/null | head -1)"
else
  bad "Gazebo Harmonic (gz sim 8.x) not found"
fi

for pkg in ros_gz_sim ros_gz_bridge slam_toolbox nav2_map_server robot_state_publisher xacro rviz2 teleop_twist_keyboard; do
  ros2 pkg prefix "$pkg" >/dev/null 2>&1 && ok "ros pkg: $pkg" || bad "missing ros pkg: $pkg  (sudo apt install ros-jazzy-${pkg//_/-})"
done

command -v colcon >/dev/null && ok "colcon" || bad "colcon missing (sudo apt install ros-dev-tools)"

if command -v glxinfo >/dev/null; then
  printf '  [INFO] GL renderer: %s\n' "$(glxinfo -B 2>/dev/null | awk -F': ' '/OpenGL renderer/{print $2}')"
fi

[ "$FAIL" = 0 ] && echo "Environment OK" || { echo "Environment has problems"; exit 1; }
