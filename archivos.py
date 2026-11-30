#biblioteca propia: lectura y escritura del archivo de simulaciones
#
#el formato de cada linea del archivo es
#modalidad-cantidad_inicial-cantidad_final-periodos
#el historial no se guarda porque se puede volver a calcular con esos datos
import os
from calculos import generar_historial
from validaciones import MODALIDADES, es_entero, es_numero, validar_datos
SEPARADOR=";"
#el archivo se guarda en la misma carpeta que el programa
CARPETA=os.path.dirname(os.path.abspath(__file__))
RUTA_ARCHIVO=os.path.join(CARPETA, "simulaciones.txt")
#convierte una simulacion en una linea de texto
def simulacion_a_linea(simulacion):
    #solo se usan los primeros 4 datos de la simulacion
    campos=[str(dato) for dato in simulacion[:4]]
    return SEPARADOR.join(campos)+"\n"
#convierte una linea en simulacion, regresa una lista vacia si no es valida
def linea_a_simulacion(linea):
    campos=linea.strip().split(SEPARADOR)
    if len(campos)!=4:
        return []
    modalidad=campos[0]
    if modalidad not in MODALIDADES:
        return []
    if not (es_numero(campos[1]) and es_numero(campos[2]) and es_entero(campos[3])):
        return []
    cantidad_inicial=float(campos[1])
    cantidad_final=float(campos[2])
    tiempo=int(campos[3])
    if validar_datos(cantidad_inicial, cantidad_final, tiempo)!="":
        return []
    historial=generar_historial(modalidad, cantidad_inicial, cantidad_final, tiempo)
    return [modalidad, cantidad_inicial, cantidad_final, tiempo, historial]
#lee el archivo (modo r) y regresa las simulaciones y las lineas ignoradas
def cargar_simulaciones(ruta):
    registro=[]
    ignoradas=0
    #la primera vez que se usa el programa el archivo puede no existir
    if os.path.exists(ruta):
        #with cierra el archivo automaticamente
        with open(ruta, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                if linea.strip()!="":
                    simulacion=linea_a_simulacion(linea)
                    if len(simulacion)==0:
                        ignoradas=ignoradas+1
                    else:
                        registro.append(simulacion)
    return registro, ignoradas
#revisa si la ultima linea del archivo quedo sin salto de linea
def falta_salto_de_linea(ruta):
    if not os.path.exists(ruta):
        return False
    with open(ruta, "r", encoding="utf-8") as archivo:
        contenido=archivo.read()
    return contenido!="" and not contenido.endswith("\n")
#agrega una simulacion al final del archivo (modo a)
def guardar_simulacion(ruta, simulacion):
    separar=falta_salto_de_linea(ruta)
    with open(ruta, "a", encoding="utf-8") as archivo:
        if separar:
            archivo.write("\n")
        archivo.write(simulacion_a_linea(simulacion))
#vuelve a escribir todo el archivo (modo w), se usa despues de eliminar
def reescribir_archivo(ruta, registro):
    with open(ruta, "w", encoding="utf-8") as archivo:
        for simulacion in registro:
            archivo.write(simulacion_a_linea(simulacion))