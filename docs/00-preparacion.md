# 00 · Preparación del portátil

Tu portátil necesita **Ubuntu 24.04 con ROS 2 Jazzy** (ya lo tienes). Faltan unos paquetes:

```bash
sudo apt update
sudo apt install ros-jazzy-ros2-control ros-jazzy-ros2-controllers ros-jazzy-joy \
                 ros-jazzy-xacro ros-jazzy-joint-state-publisher-gui
```

Clona el repositorio del curso donde quieras (en la guía usamos `~/rb1-ros2-control-curso`).

## Los dos entornos

Cada terminal nueva necesita **uno** de estos dos ficheros:

```bash
source ~/rb1-ros2-control-curso/entorno/entorno_local.sh   # trabajar en tu portátil (lo normal)
source ~/rb1-ros2-control-curso/entorno/entorno_robot.sh   # mirar el robot (RViz, topics)
```

| | `entorno_local.sh` | `entorno_robot.sh` |
|---|---|---|
| Para qué | compilar, probar en simulado | ver el robot real desde tu portátil |
| Red ROS 2 | solo tu ordenador (`LOCALHOST`) | la Wi-Fi del robot, dominio **42** |

**Por qué dos:** somos 8 portátiles en la Wi-Fi del robot. Si alguien prueba en simulado con el
dominio 42, sus topics se mezclan con los del robot real (y otro compañero podría ver un robot que
no existe, o mandar órdenes al que sí existe). Por defecto, siempre `entorno_local.sh`.

Comprueba que todo está:

```bash
source ~/rb1-ros2-control-curso/entorno/entorno_local.sh
ros2 pkg list | grep -E "controller_manager|diff_drive_controller|joy$"
```

Debe listar los tres. Si falta alguno, repite el `apt install`.
