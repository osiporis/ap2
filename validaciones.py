#biblioteca propia: revisa y limpia los datos del programa

FIJO="interes porcentual fijo"
ADAPTATIVO="interes adaptativo"
MODALIDADES=[FIJO, ADAPTATIVO]

CANTIDAD_MINIMA=0.01
CANTIDAD_MAXIMA=1000000000
PERIODOS_MAXIMOS=600


#revisa si un texto se puede convertir a numero entero positivo
def es_entero(texto):
    return texto.isdecimal() and len(texto)<=15


#revisa si un texto se puede convertir a numero con decimales
def es_numero(texto):
    #se quita un solo punto y lo que queda deben ser digitos
    sin_punto=texto.replace(".", "", 1)
    return sin_punto.isdecimal()


#quita espacios, mayusculas y acentos para comparar textos
def normalizar(texto):
    texto=texto.strip().lower()
    acentos=["á", "é", "í", "ó", "ú"]
    vocales=["a", "e", "i", "o", "u"]

    for acento, vocal in zip(acentos, vocales):
        texto=texto.replace(acento, vocal)

    return texto


#regresa un mensaje de error, o un texto vacio si los datos son validos
def validar_datos(cantidad_inicial, cantidad_final, tiempo):
    if cantidad_inicial<CANTIDAD_MINIMA:
        return "la cantidad inicial debe ser al menos 0.01"
    elif cantidad_final<=cantidad_inicial:
        return "la cantidad final debe ser mayor a la cantidad inicial"
    elif cantidad_final>CANTIDAD_MAXIMA:
        return "la cantidad final no puede ser mayor a "+str(CANTIDAD_MAXIMA)
    elif tiempo<=0:
        return "el numero de periodos debe ser mayor a 0"
    elif tiempo>PERIODOS_MAXIMOS:
        return "el numero maximo de periodos es " + str(PERIODOS_MAXIMOS)
    else:
        return ""
