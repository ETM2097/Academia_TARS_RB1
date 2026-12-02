# Chuleta de comandos

| Para | Comando |
|---|---|
| Entorno de trabajo | `source ~/rb1-ros2-control-curso/entorno/entorno_local.sh` |
| Entorno para mirar el robot | `source ~/rb1-ros2-control-curso/entorno/entorno_robot.sh` |
| Crear paquete C++/config | `ros2 pkg create --build-type ament_cmake <nombre>` |
| Crear paquete Python | `ros2 pkg create --build-type ament_python <nombre>` |
| Compilar | `colcon build --symlink-install` y luego `source install/setup.bash` |
| Ver el URDF generado | `xacro <fichero>.urdf.xacro` |
| Componentes de hardware | `ros2 control list_hardware_components` |
| Interfaces de hardware | `ros2 control list_hardware_interfaces` |
| Controladores | `ros2 control list_controllers` |
| Mover (lento, 0,1 m/s) | `ros2 topic pub -r 20 /diff_drive_controller/cmd_vel geometry_msgs/msg/TwistStamped "{twist: {linear: {x: 0.1}}}"` |
| Ver la odometría | `ros2 topic echo /diff_drive_controller/odom nav_msgs/msg/Odometry --field twist.twist` |
| Estado de la base (seta…) | `ros2 topic echo /base_gpio_controller/gpio_states control_msgs/msg/DynamicInterfaceGroupValues` |
| Árbol de TF | `ros2 run tf2_tools view_frames` |
| Robot: parar / arrancar su sistema | `rb1 stop` / `rb1 start` / `rb1 status` |
