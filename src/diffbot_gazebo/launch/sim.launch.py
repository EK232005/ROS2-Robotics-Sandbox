"""Gazebo Harmonic + robot spawn + ROS<->Gazebo bridge.

Usage:
  ros2 launch diffbot_gazebo sim.launch.py
  ros2 launch diffbot_gazebo sim.launch.py headless:=true x:=2.0 y:=-1.0
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition, UnlessCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, FindExecutable, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    gazebo_share = get_package_share_directory('diffbot_gazebo')
    description_share = get_package_share_directory('diffbot_description')
    ros_gz_sim_share = get_package_share_directory('ros_gz_sim')

    world = LaunchConfiguration('world')
    headless = LaunchConfiguration('headless')

    xacro_file = os.path.join(description_share, 'urdf', 'diffbot.urdf.xacro')
    robot_description = ParameterValue(
        Command([FindExecutable(name='xacro'), ' ', xacro_file]), value_type=str)

    gz_sim_launch = os.path.join(ros_gz_sim_share, 'launch', 'gz_sim.launch.py')

    gz_gui = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(gz_sim_launch),
        launch_arguments={'gz_args': ['-r -v 2 ', world],
                          'on_exit_shutdown': 'true'}.items(),
        condition=UnlessCondition(headless))

    gz_headless = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(gz_sim_launch),
        launch_arguments={'gz_args': ['-r -s -v 2 ', world],
                          'on_exit_shutdown': 'true'}.items(),
        condition=IfCondition(headless))

    robot_state_publisher = Node(
        package='robot_state_publisher', executable='robot_state_publisher',
        parameters=[{'robot_description': robot_description, 'use_sim_time': True}],
        output='screen')

    spawn = Node(
        package='ros_gz_sim', executable='create',
        arguments=['-name', 'diffbot', '-topic', 'robot_description',
                   '-x', LaunchConfiguration('x'), '-y', LaunchConfiguration('y'),
                   '-z', '0.03', '-Y', LaunchConfiguration('yaw')],
        output='screen')

    bridge = Node(
        package='ros_gz_bridge', executable='parameter_bridge',
        parameters=[{'config_file': os.path.join(gazebo_share, 'config', 'bridge.yaml')}],
        output='screen')

    return LaunchDescription([
        DeclareLaunchArgument('world', default_value=os.path.join(
            gazebo_share, 'worlds', 'example_world.sdf'),
            description='Absolute path to an SDF world'),
        DeclareLaunchArgument('headless', default_value='false',
                              description='Run Gazebo server only (no GUI)'),
        DeclareLaunchArgument('x', default_value='-0.75'),
        DeclareLaunchArgument('y', default_value='0.0'),
        DeclareLaunchArgument('yaw', default_value='0.0'),
        gz_gui,
        gz_headless,
        robot_state_publisher,
        spawn,
        bridge,
    ])
