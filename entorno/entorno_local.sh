# SPDX-License-Identifier: Apache-2.0
# Entorno de TRABAJO en tu portátil (el normal): ROS 2 solo habla dentro de tu ordenador.
#   source ~/rb1-ros2-control-curso/entorno/entorno_local.sh
# Por qué: los 8 portátiles comparten la Wi-Fi del robot. Si probases en simulado (use_mock:=true)
# con el dominio del robot (42), tus topics se mezclarían con los del robot real.
[ -f /opt/ros/jazzy/setup.bash ] && source /opt/ros/jazzy/setup.bash
unset ROS_DOMAIN_ID
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
echo "Entorno LOCAL: ROS 2 solo dentro de este portátil (ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST)"
