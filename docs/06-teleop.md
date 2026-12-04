# H5 · Tu nodo de teleoperación (sesión 4)

**Objetivo:** escribir **tu propio nodo** en Python que convierte el mando Xbox (`/joy`) en
órdenes de velocidad para el robot, con un **botón de hombre muerto** y los límites de clase.

> **Refuerzo · nodo, parámetros, entry point.** Un nodo es una clase que hereda de `rclpy.node.Node`;
> se suscribe/publica en su `__init__`. Los **parámetros** (`declare_parameter`) permiten cambiar
> el comportamiento sin tocar código (desde un YAML). Para que `ros2 run` lo encuentre, se registra
> en `setup.py` → `entry_points` → `console_scripts`.

## Cómo llega el mando

El mando Xbox está emparejado por Bluetooth **con el robot**, así que el nodo que lo lee
(`game_controller_node`, paquete `joy`) corre **en el robot** y publica `sensor_msgs/msg/Joy`:

| Control | Dónde en `/joy` |
|---|---|
| Palanca izquierda, arriba/abajo | `axes[1]` (arriba = +1) |
| Palanca izquierda, izquierda/derecha | `axes[0]` (izquierda = +1) |
| LB (hombre muerto) | `buttons[9]` |
| START | `buttons[6]` (en H6) |

## Qué debe hacer tu nodo

1. Mientras **LB esté pulsado**: por cada mensaje de `/joy`, publicar un `TwistStamped` en
   `/diff_drive_controller/cmd_vel` con `linear.x = axes[1] × 0,5` y `angular.z = axes[0] × 1,0`
   (`header.frame_id = base_footprint`, `header.stamp` = ahora).
2. Al **soltar LB**: publicar **un** cero y **dejar de publicar** (así otro programa —por
   ejemplo, la navegación— podría usar el robot; el `cmd_vel_timeout` lo mantiene parado).
3. Que **no se caiga** con un mando distinto con menos ejes o botones (en tu portátil puede pasar).
4. Ejes, botón y límites como **parámetros**, con un YAML.

> **Consejo de diseño:** separa la lógica (una función pura `(axes, buttons) → (vx, wz)`) del nodo
> ROS. La función se prueba con `pytest` sin ROS, en segundos.

Y un launch `teleop.launch.py` que lance `game_controller_node` (con `autorepeat_rate: 20.0`,
para que `/joy` siga llegando mientras mantienes la palanca) y tu nodo.

## Comprobación en el portátil (sin mando)

Con tu nodo lanzado, finge un mando: LB pulsado y la palanca a medias hacia delante. **Con
`entorno_local.sh`**: este `/joy` falso, en el dominio del robot, lo movería de verdad.

```bash
source ~/Academia_TARS_RB1/entorno/entorno_local.sh   # SIEMPRE en local para simular
ros2 topic pub -r 10 /joy sensor_msgs/msg/Joy \
  "{axes: [0.0, 0.5, 0.0, 0.0, 0.0, 0.0], buttons: [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0]}"
ros2 topic echo /diff_drive_controller/cmd_vel geometry_msgs/msg/TwistStamped --field twist.linear.x   # 0.25
```

Cambia el `1` del LB por `0`: debe salir **un** `0.0` y nada más.

## Comprobación en el robot

```bash
ros2 launch <tu_nombre>_rb1_bringup bringup.launch.py        # terminal 1
ros2 launch <tu_nombre>_rb1_teleop teleop.launch.py          # terminal 2
```

Mantén LB y mueve la palanca izquierda. **Esperado:** avanza, retrocede y gira hacia el lado de la
palanca; al soltar LB se para.

## Errores típicos

| Síntoma | Causa |
|---|---|
| `IndexError` con otro mando | lees `axes[i]`/`buttons[i]` sin comprobar la longitud |
| Gira al revés | signo cambiado en `axes[0]` (izquierda debe dar `angular.z` positivo) |
| Se mueve a tirones o se para al mantener la palanca quieta | falta `autorepeat_rate` en `game_controller_node` |
| Al soltar LB sigue llegando un cero continuo | publicas siempre, no solo una vez al soltar |
| `No executable found` | falta el `entry_point` en `setup.py` o no recompilaste |
