#calculadora de intereses - TC1038 proyecto integrador final
#programa principal: menu, entradas y salidas
from archivos import (RUTA_ARCHIVO, cargar_simulaciones, guardar_simulacion, reescribir_archivo)
from calculos import (buscar_mayor_diferencia, calcular_estadisticas, comparar_modalidades, generar_historial, ordenar_por_tasa)
from validaciones import (ADAPTATIVO, FIJO, es_entero, es_numero, normalizar, validar_datos)
#espacios que ocupa cada columna de las tablas
ANCHO=20
#pide un numero con decimales hasta que el texto sea valido
def pedir_numero(mensaje):
    texto=input(mensaje).strip()
    while not es_numero(texto):
        print("escribe un numero positivo, solo digitos y punto decimal")
        texto=input(mensaje).strip()
    return float(texto)
#pide un numero entero hasta que el texto sea valido
def pedir_entero(mensaje):
    texto=input(mensaje).strip()
    while not es_entero(texto):
        print("escribe un numero entero positivo")
        texto=input(mensaje).strip()
    return int(texto)
#solicita los datos y vuelve a pedirlos si no son validos
def solicitar_datos():
    error="sin datos"
    while error!="":
        cantidad_inicial=pedir_numero("cantidad inicial: ")
        cantidad_final=pedir_numero("cantidad final deseada: ")
        tiempo=pedir_entero("numero de periodos: ")
        error=validar_datos(cantidad_inicial, cantidad_final, tiempo)
        if error!="":
            print(error)
    return [cantidad_inicial, cantidad_final, tiempo]
#convierte un numero en texto con dos decimales
def formatear(numero):
    return format(numero, ".2f")
#imprime una matriz como tabla, recorriendo sus filas y columnas
def mostrar_matriz(encabezados, matriz):
    titulos=[titulo.upper().rjust(ANCHO) for titulo in encabezados]
    print("".join(titulos))
#el ciclo de afuera recorre filas y el de adentro recorre columnas
    for periodo, fila in enumerate(matriz, start=1):
        renglon=str(periodo).rjust(ANCHO)
        for valor in fila:
            renglon=renglon+formatear(valor).rjust(ANCHO)
        print(renglon)
#muestra las estadisticas de un historial
def mostrar_estadisticas(historial):
    estadisticas=calcular_estadisticas(historial)
    print("interes total:", formatear(estadisticas[0]))
    print("tasa promedio:", formatear(estadisticas[1]), "%")
    print("tasa mayor:", formatear(estadisticas[2]), "%")
    print("tasa menor:", formatear(estadisticas[3]), "%")
    print("capital final:", formatear(estadisticas[4]))
#muestra los datos generales de una simulacion
def mostrar_datos_generales(numero, simulacion):
    print()
    print("simulacion:", numero)
    print("modalidad:", simulacion[0].title())
    print("cantidad inicial:", formatear(simulacion[1]))
    print("cantidad final deseada:", formatear(simulacion[2]))
    print("periodos:", simulacion[3])
#muestra el detalle de los periodos y las estadisticas de una simulacion
def mostrar_simulacion(numero, simulacion):
    historial=simulacion[4]
    mostrar_datos_generales(numero, simulacion)
    print()
    mostrar_matriz(["periodo", "tasa %", "interes", "capital"], historial)
    print()
    mostrar_estadisticas(historial)
#crea una simulacion, la agrega a la lista y la guarda en el archivo
def registrar_simulacion(registro, modalidad, datos):
    cantidad_inicial=datos[0]
    cantidad_final=datos[1]
    tiempo=datos[2]
    historial=generar_historial(modalidad, cantidad_inicial, cantidad_final, tiempo)
    simulacion=[modalidad, cantidad_inicial, cantidad_final, tiempo, historial]
    registro.append(simulacion)
    guardar_simulacion(RUTA_ARCHIVO, simulacion)
    return simulacion
#opciones 1 y 2: simulacion de una sola modalidad
def nueva_simulacion(registro, modalidad):
    datos=solicitar_datos()
    simulacion=registrar_simulacion(registro, modalidad, datos)
    mostrar_simulacion(len(registro), simulacion)
#opcion 3: compara las dos modalidades con los mismos datos
def nueva_comparacion(registro):
    datos=solicitar_datos()
    simulacion_fija=registrar_simulacion(registro, FIJO, datos)
    simulacion_adaptativa=registrar_simulacion(registro, ADAPTATIVO, datos)
    historial_fijo=simulacion_fija[4]
    historial_adaptativo=simulacion_adaptativa[4]
    comparacion=comparar_modalidades(historial_fijo, historial_adaptativo)
    print()
    print("diferencia=capital fijo-capital adaptativo")
    mostrar_matriz(["periodo", "capital fijo", "capital adaptativo", "diferencia"], comparacion)
    mayor=buscar_mayor_diferencia(comparacion)
    print()
    print("mayor diferencia:", formatear(mayor[1]), "en el periodo", mayor[0])
    print()
    print(FIJO.upper())
    mostrar_estadisticas(historial_fijo)
    print()
    print(ADAPTATIVO.upper())
    mostrar_estadisticas(historial_adaptativo)
    print()
    print("las dos simulaciones se guardaron en el historial.")
#opcion 4: resumen de todas las simulaciones guardadas
def consultar_historial(registro):
    if len(registro)==0:
        print("todavia no hay simulaciones guardadas.")
    else:
        for numero, simulacion in enumerate(registro, start=1):
            mostrar_datos_generales(numero, simulacion)
            #ultima fila de la matriz, columna 2
            print("capital final:", formatear(simulacion[4][-1][2]))
#opcion 5: busca simulaciones cuyo nombre de modalidad contenga el texto
def buscar_simulaciones(registro):
    busqueda=normalizar(input("escribe fijo o adaptativo para buscar: "))
    if busqueda=="":
        print("la busqueda no puede estar vacia.")
        return
    encontradas=False
    for numero, simulacion in enumerate(registro, start=1):
        if busqueda in simulacion[0]:
            mostrar_simulacion(numero, simulacion)
            encontradas=True
    if not encontradas:
        print("no se encontraron simulaciones con ese texto.")
#opcion 6: elimina la simulacion mas reciente de la lista y del archivo
def eliminar_ultima_simulacion(registro):
    if len(registro)==0:
        print("no hay simulaciones para eliminar.")
        return
    mostrar_datos_generales(len(registro), registro[-1])
    respuesta=normalizar(input("seguro que quieres eliminarla? (s/n): "))
    if respuesta=="s" or respuesta=="si":
        registro.pop()
        reescribir_archivo(RUTA_ARCHIVO, registro)
        print("simulacion eliminada.")
    else:
        print("no se elimino nada.")
#opcion 7: ordena las simulaciones por la tasa que necesitan
def mostrar_ranking(registro):
    if len(registro)==0:
        print("todavia no hay simulaciones guardadas.")
    else:
        print("ranking de menor a mayor tasa promedio")
        for lugar, fila in enumerate(ordenar_por_tasa(registro), start=1):
            print("lugar", lugar)
            print("   simulacion:", fila[0])
            print("   modalidad:", fila[1].title())
            print("   tasa promedio:", formatear(fila[2]), "%")
#imprime las opciones disponibles
def mostrar_menu():
    print()
    print("CALCULADORA DE INTERESES")
    print("1. nueva simulacion de interes porcentual fijo")
    print("2. nueva simulacion de interes adaptativo")
    print("3. comparar ambas modalidades")
    print("4. consultar historial de simulaciones")
    print("5. buscar simulaciones por modalidad")
    print("6. eliminar ultima simulacion")
    print("7. ranking por tasa promedio")
    print("8. salir")
#controla el menu principal y conecta las funciones del programa
def main():
    #recupera lo guardado en ejecuciones anteriores
    registro_calculos, ignoradas=cargar_simulaciones(RUTA_ARCHIVO)
    print("simulaciones recuperadas del archivo:", len(registro_calculos))
    if ignoradas>0:
        print("lineas del archivo ignoradas por tener errores:", ignoradas)
    opcion=""
    while opcion!="8":
        mostrar_menu()
        opcion=input("selecciona una opcion: ").strip()
        match opcion:
            case "1":
                nueva_simulacion(registro_calculos, FIJO)
            case "2":
                nueva_simulacion(registro_calculos, ADAPTATIVO)
            case "3":
                nueva_comparacion(registro_calculos)
            case "4":
                consultar_historial(registro_calculos)
            case "5":
                buscar_simulaciones(registro_calculos)
            case "6":
                eliminar_ultima_simulacion(registro_calculos)
            case "7":
                mostrar_ranking(registro_calculos)
            case "8":
                print("programa terminado")
            case _:
                print("opcion invalida")
main()
