import calculadora_espacial as mod

def ejecutar_periodo ()->None:
    
    print("Porfavor ingrese la masa y la distancia media de cualquier planeta para saber su periodo orbital")
    masa=float(input("Ingrese la masa: "))
    dm=float(input("Ingrese la distancia media: "))
    respuesta= mod.calcular_periodo(masa,dm)
    print(respuesta)

def iniciar_aplicacion()->None:
    print("BIENVENIDO A LA CALCULADORA DEL PERIODO DEL ORBITAl ")
    ejecutar_periodo()
    
iniciar_aplicacion()
