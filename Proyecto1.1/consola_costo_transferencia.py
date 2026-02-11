import calculadora_aws as mod

def consola_costo_transferencia ()->None:
    
    print("Ayudara a calcular el costo mensual de la transferencia de datos")
    datos=int(input("Numero datos: "))
    porcentaje=int(input("Porcentaje de datos tranferidos a AWS "))
    

    
    respuesta = mod.costo_transferencia (datos,porcentaje)
    
    print(respuesta)

def iniciar_aplicacion()->None:
    print("BIENVENIDO ")
    consola_costo_transferencia()
    
iniciar_aplicacion()
