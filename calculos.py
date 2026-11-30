#biblioteca propia: calculos de interes y operaciones con matrices
#
#los historiales son matrices (lista de listas):
#cada fila es un periodo
#columna 0: tasa en porcentaje
#columna 1: interes ganado
#columna 2: capital acumulado
import math
from validaciones import FIJO
#calcula la tasa porcentual constante que se necesita
def calcular_tasa_fija(cantidad_inicial, cantidad_final, tiempo):
    tasa=math.pow(cantidad_final/cantidad_inicial, 1/tiempo)-1
    return tasa
#calcula y guarda los resultados de cada periodo con interes porcentual fijo
def interes_porcentual(cantidad_inicial, cantidad_final, tiempo):
    tasa=calcular_tasa_fija(cantidad_inicial, cantidad_final, tiempo)
    capital_actual=cantidad_inicial
    historial=[]
    periodo=1
    while periodo<=tiempo:
        interes=capital_actual * tasa
        capital_actual=capital_actual + interes
        historial.append([tasa * 100, interes, capital_actual])
        periodo=periodo + 1
    return historial
#calcula la cantidad de dinero que se ganara en cada periodo adaptativo
def calcular_interes_fijo(cantidad_inicial, cantidad_final, tiempo):
    interes_fijo=(cantidad_final-cantidad_inicial)/tiempo
    return interes_fijo
#calcula y guarda los resultados de cada periodo con interes adaptativo
def interes_adaptativo(cantidad_inicial, cantidad_final, tiempo):
    interes_fijo=calcular_interes_fijo(cantidad_inicial, cantidad_final, tiempo)
    capital_actual=cantidad_inicial
    historial=[]
    periodo=1
    while periodo<=tiempo:
        tasa=interes_fijo/capital_actual
        capital_actual=capital_actual+interes_fijo
        historial.append([tasa*100, interes_fijo, capital_actual])
        periodo=periodo+1
    return historial
#elige el calculo que corresponde a la modalidad
def generar_historial(modalidad, cantidad_inicial, cantidad_final, tiempo):
    if modalidad==FIJO:
        return interes_porcentual(cantidad_inicial, cantidad_final, tiempo)
    else:
        return interes_adaptativo(cantidad_inicial, cantidad_final, tiempo)
#recorre las filas de una matriz y regresa una de sus columnas
def obtener_columna(matriz, columna):
    return [fila[columna] for fila in matriz]
#calcula estadisticas usando las columnas del historial
def calcular_estadisticas(historial):
    tasas=obtener_columna(historial, 0)
    intereses=obtener_columna(historial, 1)
    capitales=obtener_columna(historial, 2)
    interes_total=sum(intereses)
    promedio_tasa=sum(tasas) / len(tasas)
    capital_final=capitales[-1]
    return [interes_total, promedio_tasa, max(tasas), min(tasas), capital_final]
#crea una matriz on: capital fijo, capital adaptativo y diferencia
def comparar_modalidades(historial_fijo, historial_adaptativo):
    comparacion=[]
#zip une la fila del mismo periodo de las dos matrices
    for fila_fija, fila_adaptativa in zip(historial_fijo, historial_adaptativo):
        capital_fijo=fila_fija[2]
        capital_adaptativo=fila_adaptativa[2]
        diferencia=capital_fijo-capital_adaptativo
        #evita mostrar -0.00 por la precision de los decimales
        if abs(diferencia)<0.005:
            diferencia=0.0
        comparacion.append([capital_fijo, capital_adaptativo, diferencia])
    return comparacion
#regresa el periodo con la diferencia mas grande
def buscar_mayor_diferencia(comparacion):
    diferencias=obtener_columna(comparacion, 2)
    #abs permite comparar el tamano sin importar el signo
    mayor=max(diferencias, key=abs)
    periodo=diferencias.index(mayor)+1
    return [periodo, mayor]
#ordena las simulaciones de la menor a la mayor tasa promedio
def ordenar_por_tasa(registro):
    #cada fila guarda: numero de simulacion, modalidad y tasa promedio
    tabla=[]
    for numero, simulacion in enumerate(registro, start=1):
        promedio=calcular_estadisticas(simulacion[4])[1]
        tabla.append([numero, simulacion[0], promedio])
    return sorted(tabla, key=lambda fila: fila[2])