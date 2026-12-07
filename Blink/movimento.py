from frauches import *
import time

try: 
    estadoAnterior = LOW
    while True: 
        estado = digitalRead(15)
        if estado == HIGH and estadoAnterior == LOW:
            print("Movimento detectado.")
        estadoAnterior = estado
        time.sleep(0.05)
except KeyboardInterrupt:
    print("Programa encerrado.")
