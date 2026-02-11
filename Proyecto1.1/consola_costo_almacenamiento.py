import calculadora_aws as mod

def consola_costo_almacenamiento ()->None:
    
    print("Inserte los solicitudes de lectura, escritura y el tamaño de lo que desea almacenar")
    lectura=int(input("Numero de solicitudes de lectura: "))
    escritura=int(input("Numero de isolicitudes de escritura: "))
    almacenamiento=float(input("Tamaño informacion: "))

    
    respuesta = mod.costo_almacenamiento (lectura,escritura,almacenamiento)
    
    print(respuesta)

def iniciar_aplicacion()->None:
    print("BIENVENIDO ")
    consola_costo_almacenamiento()
    
iniciar_aplicacion()
