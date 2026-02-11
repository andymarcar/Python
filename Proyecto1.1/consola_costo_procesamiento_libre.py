import calculadora_aws as mod

def consola_costo_procesamiento_libre ()->None:
    
    print("Inserte los servidores dedicados y de instancias compartidas, con el debido precio de la empresa si es libre")
    dedicados=int(input("Numero de servidores dedicados: "))
    compartidas=int(input("Numero de instancias compartidas: "))
    costo=float(input("Costo: "))

    
    respuesta = mod.costo_procesamiento_libre (dedicados,compartidas,costo)
    
    print(respuesta)

def iniciar_aplicacion()->None:
    print("BIENVENIDO ")
    consola_costo_procesamiento_libre()
    
iniciar_aplicacion()
