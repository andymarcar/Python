import calculadora_espacial as mod

def ejecutar_fuerza_gravedad ()->None:
    
    print("Porfavor ingrese las masas y su respectiva distancia para asi calcular la fuerza de atracción")
    masa_1=float(input("Primera masa: "))
    masa_2=float(input("Segunda masa: "))
    distancia=float(input("Distancia entre las masas: "))
    
    respuesta = mod.calcular_fuerza_gravedad (masa_1, masa_2, distancia)
    
    print(respuesta)

def iniciar_aplicacion()->None:
    print("BIENVENIDO A LA CALCULADORA DE LA FUERZA DE GRAVEDAD ")
    ejecutar_fuerza_gravedad()
    
iniciar_aplicacion()
