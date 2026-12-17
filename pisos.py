#       Lógica para pisoActual
#   si == -1 no sabe en que piso está (error, depende)
#   si == -2 hay más de 1 slider activo al mismo tiempo (error)
#   cualquier numero > -1 representa su piso correspondiente 
#

#       Dirección de sliders
#   arriba = activos
#   abajo = inactivos
#

import machine
from machine import Pin, ADC
import motorPP
import mqtt_ada_c

#variables de sliders
sld0 = ADC(Pin(0))
sld1 = ADC(Pin(1))
sld2 = ADC(Pin(3))

sld0.atten(ADC.ATTN_11DB)
sld1.atten(ADC.ATTN_11DB)
sld2.atten(ADC.ATTN_11DB)

#constantes
S_NEU = 0 # neutro
S_ERR = 2 # error
S_MANT = 3 # mantenimiento

NO_CUR_FL = -1 # no encuentra piso actual
M_SLD = -2 # mas de 1 slider activo a la vez

ERR = "#"

MAX_INTENTOS = 15

##############defino funcion de actualizar piso##############
def actualizarPiso ():

    activos = 0
    currFl = NO_CUR_FL

    if sld0.read() >= 4000:
        currFl = 0
        activos += 1
    if sld1.read() >= 4000:
        currFl = 1
        activos += 1
    if sld2.read() >= 4000:
        currFl = 2
        activos += 1

    if activos > 1:
        currFl = M_SLD

    return currFl

def irAPiso(pisoSel):

    intentos = 0
    estado = S_ERR
    pisoActual = actualizarPiso()
    pedido = None 

    if pisoActual >= 0:
        direccion = pisoSel - pisoActual
        
        while direccion and pisoActual != M_SLD and intentos < MAX_INTENTOS and pedido != ERR:

            motorPP.moverMotor(direccion)
            pisoActual = actualizarPiso()
            intentos += 1

            mqtt_ada_c.verificar()
            pedido = mqtt_ada_c.hayError()

            if pisoActual >= 0:
                intentos = 0
                direccion = pisoSel - pisoActual
                mqtt_ada_c.publicarPiso(pisoActual)
        
        if pisoActual != M_SLD and intentos < MAX_INTENTOS and pedido != ERR:
            estado = S_NEU

    return estado
            
def resetPB():

    intentos = 0
    estado = S_MANT
    pisoActual = actualizarPiso()
    
    while pisoActual != 0 and pisoActual != M_SLD and intentos < MAX_INTENTOS:

        motorPP.moverMotor(-1)
        pisoActual = actualizarPiso()
        intentos += 1

        if pisoActual >= 0:
            mqtt_ada_c.publicarPiso(pisoActual)

    if pisoActual == 0:
        estado = S_NEU
        mqtt_ada_c.publicarPiso(0)

    return estado

