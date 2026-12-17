import machine
import time
import network
from umqtt.simple import MQTTClient

#--Datos de Adafruit
AIO_User = "TU_USUARIO"
AIO_Key = "TU_AIO_KEY"
MQTT_Server = "io.adafruit.com"
port = 1883

#--Indicador y Topicos
Client_ID = "esp32ascensor"
Topic_Pedir = f"{AIO_User}/feeds/pedir-piso"
Topic_Piso_Actual = f"{AIO_User}/feeds/piso-actual"
Topic_Cola = f"{AIO_User}/feeds/cola-peticiones"
Topic_Estado = f"{AIO_User}/feeds/estado-ascensor"

#--Red a utilizar
ssid = "Wokwi-GUEST"
wifipassword = ""

# constantes
SET_MANT = "*"
SET_ERR = "#"

#--Variables globales del modulo
TEC_SERVICIO = ["3", "*", "#"]
PISOS_VALIDOS = ["0", "1", "2"]
cola = []
client = None
pedidoEspecial = None

#--Callback
def fun_cal(topic, msg):
    global pedidoEspecial
    dato = msg.decode('UTF-8')
    top = topic.decode('UTF-8')
    print(f"Mensaje en el Topico {top}: {dato}")
    
    if top == Topic_Pedir:
        if dato in TEC_SERVICIO:
            if dato == SET_MANT or dato == SET_ERR:
                pedidoEspecial = dato
            else:
                pedidoEspecial = int(dato)
        elif dato in PISOS_VALIDOS:
            if int(dato) not in cola:
                cola.append(int(dato))
                publicarCola(cola)
                print(f"Piso {dato} añadido a la cola")
        else:
            print("Dato invalido recibido:", dato)

#--Funcion de Conexion (WiFi + Broker)
def conectar():
    global client
    wifi = network.WLAN(network.STA_IF)
    wifi.active(True)
    wifi.connect(ssid, wifipassword)
    
    print("Conectando", end="")
    while not wifi.isconnected():
        print(".", end="")
        time.sleep(1)
    print("\nConectado a Wifi!")

    try:
        client = MQTTClient(Client_ID, MQTT_Server, user=AIO_User, password=AIO_Key, port=port)
        client.set_callback(fun_cal)
        client.connect()
        client.subscribe(Topic_Pedir)
        print("Conexion Exitosa con Adafruit IO!")
    except OSError as e:
        print("Fallo la conexion con el Broker:", e)
        time.sleep(5)
        machine.reset()

def verificar():
  client.check_msg()
  time.sleep(0.5)

def obtenerDatos():
    global pedidoEspecial
    pedido = None

    if pedidoEspecial != None:
        pedido = pedidoEspecial
        pedidoEspecial = None
    elif len(cola) > 0:
            pedido = cola.pop(0)
            publicarCola(cola)

    return pedido

def publicarPiso(piso):
    client.publish(Topic_Piso_Actual, str(piso))

def publicarEstado(estado):
    client.publish(Topic_Estado, str(estado))

def publicarCola(cola):
    colaAux = ""

    if len(cola) == 0:
        colaAux = "No hay pedidos"
    else:
        for aux in cola:
            colaAux += "Piso " + str(aux) + ", "

    client.publish(Topic_Cola, colaAux)

def hayError():
    if pedidoEspecial == SET_ERR:
        return pedidoEspecial

def limpiarCola():
    cola.clear()
    publicarCola(cola)