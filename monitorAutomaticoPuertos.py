# Monitor automatico para puertos.

print("Crearemos un monitor automatico para escanear puertos.")

import socket
import time

def escanearPuerto (host, port):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.settimeout(5)

    try:
        server.connect((host, port))
        return True
    
    except:
        return False

    finally:
        server.close()

estadoAnterior = None

def actualizarEstado(ip, puerto):
    global estadoAnterior
    while True:
        estadoActual = escanearPuerto(ip, puerto)
        if estadoActual != estadoAnterior:
            if estadoActual == True:
                texto = "ABIERTO"
            else:
                texto = "CERRADO"

            print(f"El puerto {puerto} en {ip} ahora está {texto}")

            estadoAnterior = estadoActual
        time.sleep(10)
        

#Declaracion de las variables

ip = input("Estimado usuario ingrese la direccion IP a monitorear: ")
puerto = int(input("Estimado usuario ingrese puerto a monitorear: "))


print("--- MONITOREANDO EL PUERTO ---")

actualizarEstado(ip, puerto)





