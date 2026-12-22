# SEMÁFORO

from frauches import *
import time

ledDelay = 10  # espera entre as alterações (segundos)

redPin = 2
yellowPin = 3
greenPin = 4

pinMode(redPin, OUTPUT)
pinMode(yellowPin, OUTPUT)
pinMode(greenPin, OUTPUT)

while True:

    digitalWrite(redPin, HIGH) # acende a luz vermelha
    time.sleep(ledDelay) #espera 10 segundos

    digitalWrite(yellowPin, HIGH) # acende a luz amarela
    time.sleep(2) # espera 2 segundos

    digitalWrite(greenPin, HIGH) # acende a luz verde
    digitalWrite(redPin, LOW) # apaga a luz vermelha
    digitalWrite(yellowPin, LOW) # apaga a luz amarela
    time.sleep(ledDelay) #espera ledDelay segundos

    digitalWrite(yellowPin, HIGH) #acende a luz amarela
    digitalWrite(greenPin, LOW) #apaga a luz verde
    time.sleep(2) #espera 2 segundos

    digitalWrite(yellowPin, LOW) # apaga a luz amarela