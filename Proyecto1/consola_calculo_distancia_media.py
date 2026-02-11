import calculadora_espacial as mod

def ejecutar_distancia_media ()->None:
    print("Porfavor ingrese la masa y el periodo de un planeta, para asi saber la distancia media")
    masa=float(input("Ingrese la masa: "))
    periodo=float(input("Ingrese el periodo: "))
    
    respuesta= mod.calcular_distancia_media(masa,periodo)
    print(respuesta)
    
def iniciar_aplicacion()->None:
    print("BIENVENIDO A LA CALCULADORA  DE LA DISTANCIA MEDIA ")
    ejecutar_distancia_media()
    
iniciar_aplicacion()
