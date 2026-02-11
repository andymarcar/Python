import calculadora_espacial as mod

def ejecutar_constante_K ()->None:
    
    print("Porfavor ingrese la masa de la cual quiera sacar la constante de Kepler")
    masa=float(input("Inserte la masa: "))
    
    respuesta= mod.calcular_constante_K(masa)
    print(respuesta)

def iniciar_aplicacion()->None:
    print("BIENVENIDO A LA CALCULADORA DE LA CONSTANTE DE KEPLER ")
    ejecutar_constante_K()
    
iniciar_aplicacion()
