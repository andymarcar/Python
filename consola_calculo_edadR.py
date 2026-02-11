import calculo_edadR as mod

def ejecutar_calcular_edad()->None:
    

    print("Por favor ingrese la fecha actual") 
    anio_a = int(input("Año: "))
    mes_a = int(input("Mes: "))
    dia_a = int(input("Día: "))

    print("\nAhora ingrese la fecha de nacimiento") 
    anio_n = int(input("Año: "))
    mes_n = int(input("Mes: "))
    dia_n = int(input("Día: "))
    
    respuesta= mod.calcular_edad (anio_a, mes_a, dia_a, anio_n, mes_n, dia_n)
    print (respuesta)

def iniciar_aplicacion()->None:
    print("BIENVENIDO A LA CALCULADORA DE EDADES \n")
    ejecutar_calcular_edad()


iniciar_aplicacion()


