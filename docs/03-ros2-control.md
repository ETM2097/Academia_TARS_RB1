# H2 · El bloque ros2_control (sesión 2)

**Objetivo:** que ros2_control cargue el driver de los motores del RB-1 a partir de **tu** URDF, y
entender qué ofrece: qué se puede mandar y qué se puede leer.

> **La idea de ros2_control.** Tres capas: el **hardware** (un driver que sabe hablar con los
> motores: aquí `rb1_hardware`), el **controller manager** (que lo carga y lo ejecuta en un bucle
> de 50 Hz) y los **controladores** (que convierten órdenes de alto nivel —«avanza a 0,3 m/s»— en
> órdenes de cada rueda, en H3). El URDF dice qué driver cargar y qué **interfaces** tiene:
> - **command interfaces**: lo que se puede mandar (la velocidad de cada rueda),
> - **state interfaces**: lo que se puede leer (posición y velocidad de cada rueda),
> - **gpio**: señales que no son de una articulación (el estado de la seta, la tensión de la batería,
>   y la orden de *acusar* la seta).

## Pasos

1. Crea `urdf/<tu_nombre>_rb1.ros2_control.xacro` con una macro que reciba `use_mock` y
   `can_interface` y escriba un `<ros2_control name="RB1Base" type="system">`:
   - **Hardware real** (`use_mock` falso): `<plugin>rb1_hardware/RB1SystemHardware</plugin>` y sus
     parámetros. Este es el «contrato» del driver, como el que te daría el fabricante:

     | Parámetro | Valor | Qué es |
     |---|---|---|
     | `can_interface` | `can0` | interfaz CAN de los drives |
     | `counts_per_motor_rev` | `4000` | pulsos del encoder por vuelta del motor |
     | `gearbox_ratio` | `12.52` | reductora motor → rueda |
     | `velocity_scale` | `6.5536` | conversión de velocidad del drive |
     | `voltage_scale` / `voltage_offset` | `174.8` / `0.49` | conversión de la tensión |
     | `current_scale` | `-0.0152587890625` | conversión de la corriente |
     | `auto_recovery` | `false` | tras la seta, esperar el acuse (norma de la academia) |
     | `recovery_period` | `10.0` | s |
     | `sdo_timeout` | `0.1` | s |
     | `max_wheel_velocity` | `20.0` | rad/s |
   - **Hardware simulado** (`use_mock` verdadero): `<plugin>mock_components/GenericSystem</plugin>`
     y `<param name="calculate_dynamics">true</param>` (integra la velocidad en la posición).
   - Las mismas interfaces en los dos casos: `left_wheel_joint` y `right_wheel_joint` (command
     `velocity`; state `position` y `velocity`) y un `<gpio name="base">` con command `acknowledge` y
     states `estop fault ack_required enabled armed voltage current inputs_node1 inputs_node2
     outputs_node1 outputs_node2`.
   - Pista: `<xacro:if value="${use_mock}">` / `<xacro:unless ...>`.
   - En simulado, cada state interface empieza valiendo **NaN** salvo que le des un valor inicial.
     Para que la base simulada parezca sana, solo con `use_mock`, dale a cada una su valor inicial:
     `enabled` y `armed` **1.0**, `voltage` **26.0** y todas las demás (`estop`, `fault`,
     `ack_required`, `current`, `inputs_*`, `outputs_*`) **0.0**. Por ejemplo:
     `<state_interface name="estop"><param name="initial_value">0.0</param></state_interface>`.
     Si dejas alguna en NaN, en H6 tu teleop verá una base en estado desconocido.
2. En tu `<tu_nombre>_rb1.urdf.xacro`: dos `<xacro:arg>` (`use_mock` por defecto **`false`**:
   el destino normal es el robot; `can_interface` por defecto `can0`), incluye tu macro y llámala.
   Haz que `description.launch.py` acepte y pase esos dos argumentos a `xacro`.
   - Pista: en la macro, `use_mock="$(arg use_mock)"`. En el launch, los argumentos van dentro del
     mismo `Command`, cada uno con su espacio delante:
     ```python
     Command(['xacro ', fichero,
              ' use_mock:=', LaunchConfiguration('use_mock'),
              ' can_interface:=', LaunchConfiguration('can_interface')])
     ```
3. `config/controllers.yaml` (instálalo) con el controller manager:
   ```yaml
   controller_manager:
     ros__parameters:
       update_rate: 50
       hardware_components_initial_state:
         shutdown_on_initial_state_failure: false
   ```
   > ¿Por qué esa última línea? Si los drives no responden (apagados, seta pulsada al arrancar),
   > el nodo sigue vivo y su error se puede leer, en vez de cerrarse.
4. `launch/bringup.launch.py`: incluye tu `description.launch.py` pasándole `use_mock` y
   `can_interface`, y lanza `ros2_control_node` (paquete `controller_manager`) con tu YAML.
   - **No le pases el URDF.** En Jazzy, `ros2_control_node` lo lee del topic `/robot_description`,
     que ya publica tu `robot_state_publisher`. Muchos tutoriales (de Humble) se lo pasan como
     parámetro `robot_description`: en Jazzy eso está obsoleto y solo da un aviso.
   - Añade a `package.xml` `controller_manager` y `mock_components`.

## Comprobación en el portátil (opcional)

> **Siempre con `entorno_local.sh`.** Un robot simulado en el dominio del robot real (42) mezclaría
> sus `/tf` y `/odom` con los del RB-1. Por eso el `bringup.launch.py` de la solución se niega a
> arrancar con `use_mock:=true` y `ROS_DOMAIN_ID=42`: hazlo tú también (pista: `OpaqueFunction` y
> `os.environ`).

```bash
source ~/rb1-ros2-control-curso/entorno/entorno_local.sh   # SIEMPRE en local para simular
xacro urdf/<tu_nombre>_rb1.urdf.xacro use_mock:=true | grep -A3 "<hardware>"
ros2 launch <tu_nombre>_rb1_bringup bringup.launch.py use_mock:=true
ros2 control list_hardware_components        # en otra terminal, también con entorno_local.sh
ros2 control list_hardware_interfaces
```

## Comprobación en el robot

En tu turno: `ros2 launch <tu_nombre>_rb1_bringup bringup.launch.py` y, en otra terminal SSH:

```bash
ros2 control list_hardware_components     # RB1Base ... state: id=3 label=active
ros2 control list_hardware_interfaces      # left_wheel_joint/velocity [available] [unclaimed] ...
```

**Esperado:** `RB1Base` en `active`, las interfaces listadas como `unclaimed` (nadie las usa todavía).
**El robot no se mueve**: aún no hay controladores. En el log verás
`wheel velocity interfaces claimed: disarmed` más adelante: el driver no mueve las ruedas hasta
que un controlador mande primero velocidad 0 (una seguridad del driver).

## Errores típicos

| Síntoma | Causa |
|---|---|
| En el **portátil**: `class 'rb1_hardware/RB1SystemHardware' ... does not exist`, y `ros2 control ...` se queda esperando | olvidaste `use_mock:=true`: el driver solo está instalado en el robot. El nodo no se cae, pero no llega a ofrecer sus servicios: Ctrl-C y relanza con `use_mock:=true` |
| En el **robot**: el mismo `does not exist` | compilaste sin `source ~/rb1_ros2/install/setup.bash` antes |
| `SDO write ... not answered` en el robot | drives sin alimentación o seta pulsada al arrancar: avisa al profesor |
| Dos interfaces con nombres distintos de los de la tabla | el driver no las reconoce: copia los nombres exactos |
