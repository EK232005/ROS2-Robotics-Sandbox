#!/usr/bin/env bash
set -e
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
source /opt/ros/jazzy/setup.bash
cd "$ROOT"
rosdep install --from-paths src --ignore-src -r -y || true
colcon build --symlink-install "$@"
echo "Build done. Next: source $ROOT/install/setup.bash"
