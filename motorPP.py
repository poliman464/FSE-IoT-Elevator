import machine
import time
from machine import Pin

paso = Pin(9, Pin.OUT)
dirMotor = Pin(10, Pin.OUT)

def moverMotor(direccion):
  pasos = 10

  if direccion > 0:     # define el sentido segun el signo
    dirMotor.value(0)   # subida (horario)
  else:
    dirMotor.value(1)   # bajada (anti-horario)

  while pasos > 0:
    pasos -= 1

    paso.value(1)
    time.sleep_ms(100)
    paso.value(0)
    time.sleep_ms(100)