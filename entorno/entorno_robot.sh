# SPDX-License-Identifier: Apache-2.0
# Entorno para MIRAR el robot desde tu portátil (RViz, ros2 topic echo...), en la Wi-Fi del robot.
#   source ~/rb1-ros2-control-curso/entorno/entorno_robot.sh
# Úsalo solo para observar: no lances en simulado (use_mock:=true) con este entorno.
[ -f /opt/ros/jazzy/setup.bash ] && source /opt/ros/jazzy/setup.bash
export ROS_DOMAIN_ID=42
export ROS_AUTOMATIC_DISCOVERY_RANGE=SUBNET
echo "Entorno ROBOT: dominio 42, red local (ROS_AUTOMATIC_DISCOVERY_RANGE=SUBNET)"
