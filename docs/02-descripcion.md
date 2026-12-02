# H1 · La descripción de tu robot (sesión 1)

**Objetivo:** tu robot (`<tu_nombre>_rb1`) definido en xacro a partir del cuerpo que te damos,
publicado con `robot_state_publisher` y visto en RViz, primero en el portátil y luego en el robot.

> **Refuerzo · URDF y xacro.** El URDF describe el robot como **links** (piezas) unidos por
> **joints** (articulaciones: `fixed`, `continuous`...). xacro es URDF con macros e includes.
> `robot_state_publisher` lee el URDF y publica la TF de cada pieza; las articulaciones que se
> mueven necesitan además su posición en `/joint_states`.

## Pasos

1. Explora lo que te damos:
   ```bash
   xacro ~/rb1-ros2-control-curso/rb1_course_description/urdf/rb1_body.urdf.xacro | less
   ros2 launch rb1_course_description view.launch.py
   ```
   Busca: el frame del robot (`base_footprint`), las dos ruedas motrices (`left_wheel_joint`,
   `right_wheel_joint`, `continuous`) y el láser (`front_laser_link`).
2. Crea `urdf/<tu_nombre>_rb1.urdf.xacro` en tu bringup:
   ```xml
   <?xml version="1.0"?>
   <robot name="<tu_nombre>_rb1" xmlns:xacro="http://www.ros.org/wiki/xacro">
     <xacro:include filename="$(find rb1_course_description)/urdf/rb1_body.xacro"/>
     <xacro:rb1_body/>
   </robot>
   ```
3. Escribe `launch/description.launch.py`: un `robot_state_publisher` cuyo parámetro
   `robot_description` sea la salida de `xacro` sobre tu fichero, y un argumento `gui` (por defecto
   `false`) que añada `joint_state_publisher_gui` y RViz (`-d` con
   `$(find rb1_course_description)/rviz/view.rviz`).
   - Pista: `Command(['xacro ', fichero])` envuelto en `ParameterValue(..., value_type=str)`.
   - Instala también la carpeta `urdf` en `CMakeLists.txt`, y añade las dependencias de ejecución a
     `package.xml` (`rb1_course_description`, `xacro`, `robot_state_publisher`,
     `joint_state_publisher_gui`, `rviz2`).
4. Compila y prueba en el portátil:
   ```bash
   ros2 launch <tu_nombre>_rb1_bringup description.launch.py gui:=true
   ```
   **Esperado:** el RB-1 en RViz; al mover los deslizadores giran las ruedas.

## Comprobación en el robot

En tu turno: `ros2 launch <tu_nombre>_rb1_bringup description.launch.py` (sin `gui`). En tu
portátil, otra terminal:

```bash
source ~/rb1-ros2-control-curso/entorno/entorno_robot.sh
rviz2 -d ~/rb1-ros2-control-curso/rb1_course_description/rviz/view.rviz
ros2 run tf2_ros tf2_echo base_footprint front_laser_link
```

**Esperado:** RViz muestra el robot (las ruedas aún en rojo/sin TF: nadie publica `/joint_states`
todavía, eso llega en H3) y `tf2_echo` imprime la posición del láser respecto al suelo.

## Errores típicos

| Síntoma | Causa |
|---|---|
| `Unable to parse the value of parameter robot_description as yaml` | falta `ParameterValue(..., value_type=str)` |
| `package 'rb1_course_description' not found` dentro de xacro | no está en tu workspace (el enlace de H0) o no hiciste `source` |
| Las ruedas no aparecen en RViz | normal sin `/joint_states`; con `gui:=true` sí |
| RViz en el portátil no ve nada del robot | usaste `entorno_local.sh` en vez de `entorno_robot.sh` |
