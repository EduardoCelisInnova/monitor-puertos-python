# Monitor Automático de Puertos

Script en Python que monitorea un puerto de red y alerta cuando su estado cambia (abierto → cerrado o cerrado → abierto).

## Características

- Monitorea un puerto específico de una IP
- Intervalo de tiempo configurable
- Muestra solo cambios de estado (sin ruido)
- Incluye hora en cada alerta
- Bucle infinito con `time.sleep()`

## Uso

```bash
python monitorAutomaticoPuertos.py

EJEMPLO DE EJECUCION

Crearemos un monitor automatico para escanear puertos.
Estimado usuario ingrese la direccion IP a monitorear: 127.0.0.1
Estimado usuario ingrese puerto a monitorear: 135
--- MONITOREANDO EL PUERTO ---
El puerto 135 en 127.0.0.1 ahora está ABIERTO
El puerto 135 en 127.0.0.1 ahora está CERRADO

REQUISITOS

    Python 3.x

    Módulos: socket, time (incluidos en Python estándar)

AUTOR
Ing. Eduardo Celis
