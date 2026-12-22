# SINALIZADOR DE CÓDIGO MORSE S.O.S

from frauches import *
import time

ledPin = 2

pinMode(ledPin, OUTPUT)

while True:

    #3 pontos
    for x in range(3):
        digitalWrite(ledPin, HIGH)
        time.sleep(0.150)
        digitalWrite(ledPin, LOW)
        time.sleep(0.100)

    time.sleep(0.100) #intervalo entre as letras

    #3 traços
    for x in range(3):
            digitalWrite(ledPin, HIGH)
            time.sleep(0.400)
            digitalWrite(ledPin, LOW)
            time.sleep(0.100)

    time.sleep(0.100) #intervalo entre as letras

    #3 pontos
    for x in range(3):
            digitalWrite(ledPin, HIGH)
            time.sleep(0.150)
            digitalWrite(ledPin, LOW)
            time.sleep(0.100)

    time.sleep(5)

