# SPDX-License-Identifier: Apache-2.0
"""The RB-1 body given to the students: valid URDF, no ros2_control, every mesh shipped."""
import os
import re
import subprocess
import xml.etree.ElementTree as ET

import pytest
from ament_index_python.packages import get_package_share_directory

SHARE = get_package_share_directory('rb1_course_description')
ROBOT = os.path.join(SHARE, 'urdf', 'rb1_body.urdf.xacro')


@pytest.fixture(scope='module')
def urdf():
    return subprocess.run(['xacro', ROBOT], check=True, capture_output=True, text=True).stdout


def test_wheel_joints_are_continuous(urdf):
    joints = {j.get('name'): j.get('type') for j in ET.fromstring(urdf).iter('joint')}
    assert joints['left_wheel_joint'] == 'continuous'
    assert joints['right_wheel_joint'] == 'continuous'


def test_robot_frame_is_base_footprint(urdf):
    links = {link.get('name') for link in ET.fromstring(urdf).iter('link')}
    assert 'base_footprint' in links
    assert 'base_link' in links


def test_no_ros2_control_block(urdf):
    """Writing the <ros2_control> block is the students' job (milestone H2)."""
    assert ET.fromstring(urdf).find('ros2_control') is None


def test_every_mesh_is_shipped(urdf):
    meshes = re.findall(r'package://rb1_course_description/([^"]+)', urdf)
    assert meshes
    for rel in meshes:
        assert os.path.isfile(os.path.join(SHARE, rel)), rel
    assert 'package://rb1_description/' not in urdf
