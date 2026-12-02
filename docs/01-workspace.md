# H0 · Tu workspace (sesión 1)

**Objetivo:** un workspace con tus dos paquetes que compila, un launch mínimo que funciona, y tu
primer acceso al robot.

> **Refuerzo · qué es un workspace.** Una carpeta con `src/` (tu código) donde `colcon build` crea
> `build/`, `install/` y `log/`. Tras compilar, `source install/setup.bash` añade tus paquetes a
> esa terminal. Un workspace puede apoyarse en otro ya instalado (*underlay*): en el robot, el
> tuyo se apoya en `~/rb1_ros2/install`, donde está el driver de los motores.

## Pasos (en tu portátil)

```bash
source ~/rb1-ros2-control-curso/entorno/entorno_local.sh
mkdir -p ~/ws_rb1/src && cd ~/ws_rb1/src
ln -s ~/rb1-ros2-control-curso/rb1_course_description .     # el cuerpo del robot que te damos
ros2 pkg create --build-type ament_cmake  --license Apache-2.0 <tu_nombre>_rb1_bringup
ros2 pkg create --build-type ament_python --license Apache-2.0 <tu_nombre>_rb1_teleop
```

> **Refuerzo · dos tipos de paquete.** `ament_cmake` para configuración, URDF y launch (y C++);
> `ament_python` para nodos en Python. El bringup no tendrá código C++: borra `include/` y `src/`.

Crea `launch/hola.launch.py` en el bringup:

```python
from launch import LaunchDescription
from launch.actions import LogInfo


def generate_launch_description():
    return LaunchDescription([LogInfo(msg='Hola, RB-1: el workspace funciona')])
```

y dile a CMake que instale la carpeta (en `CMakeLists.txt`, tras `find_package(ament_cmake ...)`):

```cmake
install(DIRECTORY launch DESTINATION share/${PROJECT_NAME})
```

> **Refuerzo · por qué instalar.** `ros2 launch` busca los ficheros en `install/<paquete>/share/`,
> no en tu carpeta `src/`. Lo que no instalas, no existe para ROS.

```bash
cd ~/ws_rb1 && colcon build --symlink-install && source install/setup.bash
ros2 launch <tu_nombre>_rb1_bringup hola.launch.py
```

**Esperado:** `[INFO] [launch.user]: Hola, RB-1: el workspace funciona`.

## Comprobación en el robot

Sigue [turno-robot.md](turno-robot.md): `rb1 stop`, copia tu `src/` con `rsync -aL` (la `L` copia el
contenido del enlace de `rb1_course_description`, no el enlace), compila sobre el
underlay y lanza `hola.launch.py` en el robot. Termina con `rb1 start`.

**Esperado:** el mismo mensaje, ahora en el robot. Ya sabes llevar tu código al robot.

## Errores típicos

| Síntoma | Causa |
|---|---|
| `Package '<x>' not found` | no hiciste `source install/setup.bash` en esa terminal |
| `file 'hola.launch.py' was not found` | falta el `install(DIRECTORY launch ...)` o no recompilaste |
| En el robot, `rb1_hardware` no aparece después | compilaste sin `source ~/rb1_ros2/install/setup.bash` antes |
