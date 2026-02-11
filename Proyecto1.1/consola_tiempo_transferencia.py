import calculadora_aws as mod

def consola_tiempo_de_transferencia ()->None:
    
    print("Porfavor ingrese el tamaño de su archivo en GB y el ancho de banda de su casa, para calcular el tiempo estimado que tiene que esperar para descargarlo.")
    tamano=float(input("Tamaño Archivo (GB): "))
    ancho_banda=int(input("Ancho de banda: "))

    
    respuesta = mod.tiempo_transferencia  (tamano,ancho_banda)
    
    print(respuesta)

def iniciar_aplicacion()->None:
    print("BIENVENIDO ")
    consola_tiempo_de_transferencia()
    
iniciar_aplicacion()
