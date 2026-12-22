# SEMÁFORO INTERATIVO

from frauches import *
import time

# Estabelece o semáforo para carros
carRed = 2
carYellow = 3
carGreen = 4

# Estabelece o semáforo para pedestres
pedRed = 5
pedGreen = 6

btn = 10  # pino do botão

crossTime = 5  # tempo para os pedestres atravessarem (segundos)
changeTime = time.monotonic() # tempo desde que o botão foi pressionado

# Configuração dos pinos
pinMode(carRed, OUTPUT)
pinMode(carYellow, OUTPUT)
pinMode(carGreen, OUTPUT)
pinMode(pedRed, OUTPUT)
pinMode(pedGreen, OUTPUT)
pinMode(btn, INPUT)

# Acende a luz verde dos carros
digitalWrite(carGreen, HIGH)
digitalWrite(pedRed, HIGH)

def changeLights():
    global changeTime

    digitalWrite(carGreen, LOW)
    digitalWrite(carYellow, HIGH)
    time.sleep(2)

    digitalWrite(carYellow, LOW)
    digitalWrite(carRed, HIGH)
    time.sleep(1)

    digitalWrite(pedRed, LOW)
    digitalWrite(pedGreen, HIGH)
    time.sleep(crossTime)

    # Pisca o verde dos pedestres
    for x in range(10):
        digitalWrite(pedGreen, HIGH)
        time.sleep(0.25)

        digitalWrite(pedGreen, LOW)
        time.sleep(0.25)

    digitalWrite(pedRed, HIGH)
    time.sleep(0.5)

    digitalWrite(carYellow, HIGH)
    digitalWrite(carRed, LOW)
    time.sleep(1)

    digitalWrite(carGreen, HIGH)
    digitalWrite(carYellow, LOW)

    # Registra o tempo da última alteração
    changeTime = time.monotonic()

while True:
    state = digitalRead(btn)

    # Verifica se o botão foi pressionado e se passaram mais de 5 segundos
    if state == HIGH and (time.monotonic() - changeTime) > 5:
        changeLights()

    time.sleep(0.05)