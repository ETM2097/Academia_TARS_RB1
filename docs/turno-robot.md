# Turno en el robot

Solo hay un RB-1: lo usamos **por turnos**, por SSH. Cada turno empieza y termina igual.

## Antes de mover nada

- El **profesor está presente**.
- El robot está **en el suelo con espacio libre** alrededor.
- La **seta de emergencia** (botón rojo) está **al alcance** de alguien. Pulsarla para el robot al
  instante; para volver a moverlo hay que soltarla y **acusarla** (lo verás en H6).

## 1. Entrar y parar el sistema del robot

```bash
ssh tars@rb1.local          # la contraseña te la da el profesor
rb1 stop                    # para el sistema propio del robot: libera los motores para ti
rb1 status                  # debe decir "inactive"
```

El robot tiene su propio sistema (drivers, sensores, navegación) que arranca solo al encenderlo.
Mientras corre, él controla los motores: **dos programas no pueden mandar a la vez en el bus de
los motores**. Por eso `rb1 stop`.

## 2. Tu workspace en el robot

Cada alumno tiene su carpeta: `~/alumnos/<tu_nombre>/ws`. Copia tu código desde el portátil
(desde **otra terminal del portátil**):

```bash
rsync -aL --delete --exclude build --exclude install --exclude log \
      ~/ws_rb1/src/ tars@rb1.local:alumnos/<tu_nombre>/ws/src/
```

> **`-L` importa:** en H0 enlazaste `rb1_course_description` con `ln -s`. Sin `-L`, `rsync` copia el
> enlace tal cual, que en el robot apunta a una carpeta de tu portátil que no existe, y desde H1
> `xacro` no encuentra el cuerpo del robot. Con `-L` copia los ficheros de verdad.

Y compílalo **en el robot**, encima del driver ya instalado (`~/rb1_ros2/install`):

```bash
cd ~/alumnos/<tu_nombre>/ws
source ~/rb1_ros2/install/setup.bash      # el driver rb1_hardware (el "underlay")
colcon build --symlink-install
source install/setup.bash
```

## 3. Lanzar y probar

Lo que diga el hito, por ejemplo:

```bash
ros2 launch <tu_nombre>_rb1_bringup bringup.launch.py
```

Desde tu portátil puedes mirar con `entorno_robot.sh` (RViz, `ros2 topic echo`).

## 4. Al terminar (siempre)

```bash
# Ctrl-C en tus launch
rb1 start                   # el robot vuelve a su sistema normal
rb1 status                  # debe decir "active"
exit
```

## Nunca

- `cansend` ni nada que escriba directamente en el bus CAN: puede dejar los motores en fallo.
- Tocar `~/rb1_ros2` (es el sistema del robot) ni las carpetas de otros compañeros.
- Irte sin `rb1 start`.
