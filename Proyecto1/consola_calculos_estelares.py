import calculadora_espacial as mod

def ejecutar_calculos_estelares ()->None:
    print("Porfavor ingrese dos planetas, acompañado por la masa, el periodo y la proporcion para saber los dias y los kilometros de ambos planetas")
    planeta1=str(input("Ingrese el primer planeta: "))
    planeta2=str(input("Ingrese el segundo planeta: "))
    masa=float(input("Ingrese la masa: "))
    periodo=float(input("Ingrese el periodo: "))
    proporcion=float(input("Ingrese la proporcion: "))
    
    respuesta= mod.calculos_estelares(planeta1,planeta2,masa,periodo,proporcion)
    print(respuesta)
    
def iniciar_aplicacion()->None:
    print("BIENVENIDO A LA CALCULADORA ESPACIAL")
    ejecutar_calculos_estelares()
    
iniciar_aplicacion()

    