# Curso: mover el RB-1 con ros2_control

En este curso vas a construir, **desde un workspace vacío**, todo lo necesario para que el robot
**RB-1** (base móvil Robotnik de la academia TARS) se mueva con **ros2_control** y conducirlo con el
**mando Xbox**. Al terminar sabrás montar la misma cadena para cualquier robot, también uno tuyo.

## Qué te damos

- `rb1_course_description/`: el **cuerpo** del RB-1 (URDF/xacro y mallas): chasis, ruedas y
  sensores. **No** trae el bloque `<ros2_control>`: eso lo escribes tú.
- El **driver de los motores** (`rb1_hardware`) ya está instalado **en el robot**. No lo programas:
  lo usas, igual que usarías el driver que da el fabricante de tu robot.
- `entorno/`: dos ficheros para preparar la terminal (trabajar en local o mirar el robot).
- `docs/`: la guía, un fichero por hito.

## Qué construyes tú

Dos paquetes con tu nombre como prefijo (por ejemplo `lucia_rb1_bringup` y `lucia_rb1_teleop`):
la descripción completa del robot con su `<ros2_control>`, la configuración de los controladores,
los launch y **tu propio nodo de teleoperación**.

## Hitos

| Sesión | Hito | Guía |
|---|---|---|
| 1 | H0 Workspace y repaso | [01-workspace.md](docs/01-workspace.md) |
| 1 | H1 La descripción del robot | [02-descripcion.md](docs/02-descripcion.md) |
| 2 | H2 El bloque ros2_control | [03-ros2-control.md](docs/03-ros2-control.md) |
| 2 | H3 Los controladores | [04-controladores.md](docs/04-controladores.md) |
| 3 | H4 Comprobar la odometría | [05-odometria.md](docs/05-odometria.md) |
| 4 | H5 Tu nodo de teleoperación | [06-teleop.md](docs/06-teleop.md) |
| 5 | H6 Seguridad y demo final | [07-seguridad.md](docs/07-seguridad.md) |
| 5 | Reto final (opcional) | [reto-final.md](docs/reto-final.md) |

Antes de nada: [00-preparacion.md](docs/00-preparacion.md). Para probar en el robot:
[turno-robot.md](docs/turno-robot.md). Comandos a mano: [chuleta.md](docs/chuleta.md).

**El robot es tu banco de pruebas**: cada hito desde H2 se comprueba en el RB-1 real, por turnos.
El modo simulado (`use_mock:=true`) es opcional, para avanzar mientras otro compañero tiene el robot.
