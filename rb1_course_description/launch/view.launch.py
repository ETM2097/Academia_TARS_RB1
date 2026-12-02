# SPDX-License-Identifier: Apache-2.0
"""Look at the RB-1 body: robot_state_publisher + joint_state_publisher_gui + RViz.

    ros2 launch rb1_course_description view.launch.py

The sliders of joint_state_publisher_gui turn the wheels: nothing here talks to the real robot.
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    share = get_package_share_directory('rb1_course_description')
    xacro_file = os.path.join(share, 'urdf', 'rb1_body.urdf.xacro')
    robot_description = ParameterValue(Command(['xacro ', xacro_file]), value_type=str)
    return LaunchDescription([
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[{'robot_description': robot_description}]),
        Node(package='joint_state_publisher_gui', executable='joint_state_publisher_gui'),
        Node(package='rviz2', executable='rviz2',
             arguments=['-d', os.path.join(share, 'rviz', 'view.rviz')]),
    ])
