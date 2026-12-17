import machine
import time
from machine import Pin, PWM

#leds
ledRojo = Pin(7, Pin.OUT)
ledAmarillo = Pin(6, Pin.OUT)
ledAzul = Pin(5, Pin.OUT)
ledVerde = Pin(4, Pin.OUT)

ledRojo.value(0)
ledAmarillo.value(0)
ledAzul.value(0)
ledVerde.value(1)
#

#parlante
parlante = PWM(Pin(8))
parlante.duty(0)
#

#constantes
S_NEU = 0


def Sparlante(estado):

    if estado == 0:
        parlante.freq(440)
        parlante.duty(512)
    else:
        parlante.freq(200)
        parlante.duty(700)

    time.sleep(2.5)
    parlante.duty(0)

def Sluces(estado):
    if estado == S_NEU:
        ledRojo.value(0)
        ledAmarillo.value(0)
        ledAzul.value(0)
        ledVerde.value(1)
    elif estado == 1:
        ledRojo.value(0)
        ledAmarillo.value(0)
        ledAzul.value(1)
        ledVerde.value(0)
    elif estado == 2:
        ledRojo.value(1)
        ledAmarillo.value(0)
        ledAzul.value(0)
        ledVerde.value(0)
    elif estado == 3:
        ledRojo.value(0)
        ledAmarillo.value(1)
        ledAzul.value(0)
        ledVerde.value(0)
