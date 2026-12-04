# H3 · Los controladores (sesión 2)

**Objetivo:** que el RB-1 se mueva con órdenes de velocidad del robot entero («avanza a 0,1 m/s»),
y ver su odometría.

> **Tres controladores.**
> - `joint_state_broadcaster`: lee el estado de las ruedas y publica `/joint_states` (con eso
>   `robot_state_publisher` ya puede mover las ruedas en RViz).
> - `diff_drive_controller`: recibe una velocidad del robot en `~/cmd_vel` y la convierte en una
>   velocidad para cada rueda; además calcula la **odometría** (`~/odom` y la TF `odom → base_footprint`).
> - `gpio_controllers/GpioCommandController`: publica las señales de la base (`~/gpio_states`:
>   seta, tensión...) y acepta la orden de acuse (`~/commands`). Lo usarás en H6.

## Pasos

1. En `config/controllers.yaml`, dentro de `controller_manager`, declara los tres con su tipo
   (`type: joint_state_broadcaster/JointStateBroadcaster`, `diff_drive_controller/DiffDriveController`,
   `gpio_controllers/GpioCommandController`), y debajo, la configuración de cada uno:
   - `diff_drive_controller`: ruedas `left_wheel_joint` / `right_wheel_joint`, **radio 0.07724 m**
     y **separación 0.4336 m** (medidos en este robot), `odom_frame_id: odom`,
     `base_frame_id: base_footprint`, `enable_odom_tf: true`, `cmd_vel_timeout: 0.25` y
     **límites de clase**: 0,5 m/s y 1,0 rad/s en los dos sentidos; para acelerar, 1,0 m/s² y
     2,0 rad/s²; para frenar, el doble. Van anidados así dentro de `ros__parameters`:
     ```yaml
     linear:
       x:
         max_velocity: 0.5
         min_velocity: -0.5      # marcha atrás
         max_acceleration: 1.0
         max_deceleration: -2.0  # frenar, con signo negativo
     angular:
       z:
         max_velocity: 1.0
         min_velocity: -1.0
         max_acceleration: 2.0
         max_deceleration: -4.0
     ```
     Un límite se aplica en cuanto le das valor. Los `has_velocity_limits` / `has_acceleration_limits`
     que verás en tutoriales antiguos están obsoletos: no los pongas.
   - `base_gpio_controller`: `gpios: [base]`, command `acknowledge` y las 11 state interfaces de H2.
     Este formato apenas está documentado, así que aquí lo tienes entero:
     ```yaml
     base_gpio_controller:
       ros__parameters:
         gpios: [base]                 # el name de tu <gpio name="base"> del URDF
         command_interfaces:
           base:                       # una clave por cada gpio de la lista de arriba
             interfaces: [acknowledge]
         state_interfaces:
           base:
             interfaces: [estop, fault, ack_required, enabled, armed, voltage, current,
                          inputs_node1, inputs_node2, outputs_node1, outputs_node2]
     ```
     Los nombres van **sin** el prefijo `base/`: el controlador lo añade él (`base/estop`), y tiene
     que coincidir con lo que muestra `ros2 control list_hardware_interfaces`.
2. En `bringup.launch.py`, un nodo `spawner` (paquete `controller_manager`) con los tres nombres.
   Añade a `package.xml` las dependencias de los tres controladores.

> **Refuerzo · parámetros desde YAML.** `ros2_control_node` recibe tu YAML; cada controlador lee
> la sección con su nombre. Un nombre mal escrito = un controlador con parámetros por defecto (o que
> no arranca). Compruébalo con `ros2 param list /diff_drive_controller`.

## Mover el robot a mano

En Jazzy, `diff_drive_controller` espera **`geometry_msgs/msg/TwistStamped`** (con cabecera), no
`Twist`. Un `Twist` publicado en su topic no hace **nada**.

```bash
# avanzar a 0,1 m/s (20 veces por segundo; Ctrl-C para parar)
ros2 topic pub -r 20 /diff_drive_controller/cmd_vel geometry_msgs/msg/TwistStamped \
  "{header: {frame_id: base_footprint}, twist: {linear: {x: 0.1}}}"
# girar a 0,3 rad/s
ros2 topic pub -r 20 /diff_drive_controller/cmd_vel geometry_msgs/msg/TwistStamped \
  "{header: {frame_id: base_footprint}, twist: {angular: {z: 0.3}}}"
```

> **¿Por qué `-r 20`?** Con `cmd_vel_timeout: 0.25`, si no llega una orden en 0,25 s el robot se
> para. Es una seguridad: si tu programa o la red se cae, el robot no sigue solo.

## Comprobación en el portátil (opcional)

Con `entorno_local.sh` en todas las terminales: `bringup.launch.py use_mock:=true`,
`ros2 control list_controllers` (tres `active`), el `topic pub` de arriba y RViz con
`Fixed Frame: odom`: el robot avanza.

## Comprobación en el robot

1. `ros2 launch <tu_nombre>_rb1_bringup bringup.launch.py` y `ros2 control list_controllers`:
   tres `active`. En el log: `wheel velocity interfaces claimed: disarmed, a controller must
   command 0 before the wheels move` → el driver no se mueve hasta recibir un 0;
   `diff_drive_controller` lo manda solo al empezar.
2. **Despacio**: el `topic pub` de 0,1 m/s. El robot avanza; Ctrl-C y se para (en 0,25 s).
3. En tu portátil (`entorno_robot.sh`): `ros2 topic echo /diff_drive_controller/odom nav_msgs/msg/Odometry --field pose.pose.position`.

## Errores típicos

| Síntoma | Causa |
|---|---|
| El `topic pub` no mueve nada y no da error | publicaste `Twist` en vez de `TwistStamped` (mira `ros2 topic info -v`) |
| `Failed loading controller` | el tipo mal escrito en `controller_manager`, o falta el paquete del controlador |
| Se mueve a tirones | publicas a menos de 4 Hz: salta el `cmd_vel_timeout` |
| `base_gpio_controller` no se activa (`unable to claim` / interfaz no encontrada) | un nombre de `gpios` o de `interfaces` no coincide con el URDF, o escribiste `base/estop` en vez de `estop` |
| Gira cuando le pides avanzar | izquierda y derecha cambiadas en `left_wheel_names`/`right_wheel_names` |
