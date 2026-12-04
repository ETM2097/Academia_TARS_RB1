# H4 · Comprobar la odometría (sesión 3)

**Objetivo:** comprobar con una cinta métrica que lo que el robot **cree** que ha recorrido
(odometría) es lo que **de verdad** ha recorrido, y entender qué parámetros lo deciden.

> **Odometría.** `diff_drive_controller` integra el giro de las ruedas: distancia = ángulo girado
> × **radio**; y el giro del robot sale de la diferencia entre ruedas dividida por la
> **separación**. Un radio un 2 % grande → la odometría se pasa un 2 % en cada metro. Una separación
> mal medida → los giros salen de más o de menos.

## Prueba 1 · Un metro en línea recta (en el robot)

1. Marca en el suelo la posición de la rueda izquierda (cinta de carrocero).
2. Apunta la posición de partida de la odometría:
   ```bash
   ros2 topic echo --once /diff_drive_controller/odom nav_msgs/msg/Odometry --field pose.pose.position
   ```
3. Avanza a 0,2 m/s durante 5 s (100 mensajes a 20 Hz):
   ```bash
   ros2 topic pub -r 20 --times 100 /diff_drive_controller/cmd_vel geometry_msgs/msg/TwistStamped \
     "{header: {frame_id: base_footprint}, twist: {linear: {x: 0.2}}}"
   ```
4. Lee otra vez la posición, y mide con la cinta lo que avanzó la marca.

**Esperado:** algo más de 1 m (unos 1,04 m: tras el último mensaje el robot sigue 0,25 s hasta que
salta el `cmd_vel_timeout`). Lo que importa no es eso, sino que **la odometría y la cinta coincidan
en ±2 cm**.

## Prueba 2 · Una vuelta completa

0,5 rad/s durante 4π s ≈ 12,6 s (251 mensajes): el robot da aproximadamente una vuelta (unos grados
de más por el mismo timeout). Compara la odometría con el giro real, no con lo pedido.

```bash
ros2 topic pub -r 20 --times 251 /diff_drive_controller/cmd_vel geometry_msgs/msg/TwistStamped \
  "{header: {frame_id: base_footprint}, twist: {angular: {z: 0.5}}}"
```

Compara el ángulo real (marca en el suelo frente al robot) con el de la odometría
(`--field pose.pose.orientation`; con `z` y `w` del cuaternión: yaw = 2·atan2(z, w)). Ojo: el
cuaternión solo da el ángulo **módulo una vuelta**. Tras una vuelta y algo, `yaw` sale cerca de 0
(por ejemplo +7° o −353°, que son lo mismo): compara ese «algo» con lo que se pasó el robot de la
marca, no con 360°.

## Para pensar (y entregar)

1. Tabla: recorrido pedido / odometría / cinta, en la recta y en la vuelta.
2. Si la odometría dijera 1,05 m y la cinta 1,00 m, ¿subirías o bajarías `wheel_radius`? ¿Cuánto?
3. Prueba (en el robot, con el profesor) a poner `wheel_separation: 0.40` y repite la vuelta. ¿Qué pasa
   y por qué? Vuelve a dejar 0.4336.
