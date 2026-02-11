import calculadora_parcial as mod

def ejecutar_llegada_vuelo()->None:
    
    print("Por favor ingrese la hora de partida") 
    hora_p = int(input("Hora: "))
    min_p = int(input("Minutos: "))
    seg_p = int(input("Segundos: "))

    print("Por favor ingrese la duracion del vuelo") 
    hora_v = int(input("Hora: "))
    min_v = int(input("Minutos: "))
    seg_v = int(input("Segundos: "))
    
    r1=mod.hora_llegada_segundos (hora_p, min_p, seg_p, hora_v, min_v, seg_v)
    seg1=round(r1%60)
    seg2=r1/60
    minu=round(seg2%60)
    hora=round(seg2/60)
    print("El vuelo llegara a las: " + str(hora) + ":" + str(minu) + ":" + str(seg1))
    
ejecutar_llegada_vuelo()