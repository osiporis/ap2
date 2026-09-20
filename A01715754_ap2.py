def validar(ci, cf, t):
    if ci <= 0:
        print("la cantidad inicial debe ser mayor a 0")
        return False
    elif cf <= ci:
        print("la cantidad final debe ser mayor a la cantidad inicial")
        return False
    elif t <= 0:
        print("el numero de periodos debe ser mayor a 0")
        return False
    else:
        return True

def calctasa(ci, cf, t):
    tasa = (cf / ci)**( 1 / t) - 1
    return tasa

def periodostasa(ci, cf, t):
    tasa = calctasa(ci, cf, t)
    capact = ci
    periodo = 1
    print("tasa de interés necesaria:", round(tasa * 100, 2), "%")
    interes = 0
    while periodo <= t:
        interes = capact * tasa
        capact = capact + interes
        print("periodo:", periodo)
        print("capital ganado:", round(interes, 2))
        print("capital acumulado:", round(capact, 2))
        periodo = periodo + 1
    return capact

def calccant(ci, cf, t):
    cantfija = (cf - ci) / t
    return cantfija

def periodoscan(ci, cf, t):
    cantfija = calccant(ci, cf, t)
    capact = ci
    periodo = 1
    print("cantidad fija por periodo:", round(cantfija, 2))
    while periodo <= t:
        tasa = cantfija / capact
        capact = capact + cantfija
        print("periodo:", periodo)
        print("tasa de interes:", round(tasa * 100, 2), "%")
        print("capital ganado:", round(cantfija, 2))
        print("capital acumulado:", round(capact, 2))
        periodo = periodo + 1
    return capact

def main():
    print("calculadora de intereses")
    datos = False
    while datos == False:
        ci = float(input("cantidad inicial: "))
        cf = float(input("cantidad final deseada: "))
        t = int(input("número de periodos: "))
        datos = validar(ci, cf, t)
    opcion = ""
    while opcion != "3":
        print("1. interés porcentual fijo")
        print("2.  cantidad fija")
        print("3. salir")
        opcion = input("escoge una opción: ")
        match opcion:
            case "1":
                periodostasa(ci, cf, t)
            case "2":
                periodoscan(ci, cf, t)
            case "3":
                print("programa terminado.")
            case _:
                print("opción inválida.")
main()