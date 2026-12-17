#-- Lógica de estados
#
#    si 0 neutro
#    si 1 en movimiento
#    si 2 error
#    si 3 mantenimiento
#

#archivos predefinidos
import time

#archivos locales
import mqtt_ada_c
import pisos
import varios

#declaracion de constantes
S_NEU = 0
S_MOV = 1
S_ERR = 2
S_MANT = 3

RESET = 3
MANT = "*"
ERR = "#"

#declaracion de variables
pisoPedido = None
pisoActual = 0
estado = 0
hayPedido = False

#pre set de algunos elementos
mqtt_ada_c.conectar()
mqtt_ada_c.publicarEstado(estado)
varios.Sluces(estado)
if pisos.actualizarPiso() >= 0:
    mqtt_ada_c.publicarPiso(pisos.actualizarPiso())

#--Bucle Principal
while True:
    mqtt_ada_c.verificar()
    pisoPedido = mqtt_ada_c.obtenerDatos()

    if pisoPedido == ERR:
        estado = S_ERR
    elif pisoPedido == MANT:
        estado = S_MANT
    elif pisoPedido != None and pisoPedido <= 2:
        hayPedido = True
    else:
        hayPedido = False

    #manda error si el ascensor no está en ningún estado
    if pisos.actualizarPiso() < 0 and estado != S_MANT:
        estado = S_ERR

    if pisoPedido != pisos.actualizarPiso():
        while hayPedido and estado < 2:
    
            time.sleep(2.5) #simula aprtura y cierre de puertas
            varios.Sluces(S_MOV)
            mqtt_ada_c.publicarEstado(S_MOV)
            estado = pisos.irAPiso(pisoPedido)

            if estado == S_NEU:
                varios.Sluces(S_NEU)
                varios.Sparlante(S_NEU)
                mqtt_ada_c.publicarEstado(estado)
                pisoPedido = mqtt_ada_c.obtenerDatos()
    
            if pisoPedido == ERR:
                estado = S_ERR
            elif pisoPedido == MANT:
                estado = S_MANT
            elif pisoPedido == None or pisoPedido == RESET:
                hayPedido = False

  #bloque de error
    if estado == S_ERR:
        mqtt_ada_c.publicarEstado(S_ERR)
        varios.Sluces(S_ERR)
        mqtt_ada_c.limpiarCola()

    while estado == S_ERR:

        varios.Sparlante(S_ERR)
        mqtt_ada_c.verificar()
        pisoPedido = mqtt_ada_c.obtenerDatos()

        if pisoPedido == MANT:
            estado = S_MANT

        time.sleep(2.5)

  #bloque de mantenimiento
    if estado == S_MANT:
        varios.Sluces(S_MANT)
        mqtt_ada_c.publicarEstado(S_MANT)
        mqtt_ada_c.limpiarCola()

    while estado == S_MANT:

        mqtt_ada_c.verificar()
        pisoPedido = mqtt_ada_c.obtenerDatos()

        if pisoPedido == RESET:
            estadoAux = pisos.resetPB()

            if estadoAux == S_NEU:
                estado = S_NEU
                varios.Sluces(0)
                mqtt_ada_c.publicarEstado(S_NEU)