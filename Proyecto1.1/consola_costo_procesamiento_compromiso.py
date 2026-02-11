import calculadora_aws as mod

def consola_costo_procesamiento_compromiso ()->None:
    
    print("Inserte los servidores dedicados y de instancias compartidas, con el debido precio de la empresa")
    dedicados=int(input("Numero de servidores dedicados: "))
    compartidas=int(input("Numero de instancias compartidas: "))
    costo=float(input("Costo: "))

    
    respuesta = mod.costo_procesamiento_compromiso  (dedicados,compartidas,costo)
    
    print(respuesta)

def iniciar_aplicacion()->None:
    print("BIENVENIDO ")
    consola_costo_procesamiento_compromiso()
    
iniciar_aplicacion()
