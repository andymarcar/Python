def fecha_a_dias(anio: int, mes: int, dia: int)->int:

    dia_anio = anio*360
    dia_mes = mes*30
    respuesta= dia_anio + dia_mes + dia
    return respuesta



def diferencia_fechas (anio_fecha2: int, mes_fecha2: int, dia_fecha2: int,
                       anio_fecha1: int, mes_fecha1: int, dia_fecha1: int)->int:

    dia_anio1 = anio_fecha1*360
    dia_mes1 = mes_fecha1*30
    fecha1 = dia_anio1+dia_mes1+dia_fecha1
    dia_anio2 = anio_fecha2*360
    dia_mes2 = mes_fecha2*30
    fecha2 = dia_anio2+dia_mes2+dia_fecha2
    respuesta= fecha2-fecha1
    
    return respuesta
 

def calcular_edad (anio_actual: int, mes_actual: int, dia_actual: int, anio_nacimiento: int, mes_nacimiento: int, dia_nacimiento: int)->str:

    anios= diferencia_fechas(anio_actual, mes_actual, dia_actual, anio_nacimiento, mes_nacimiento, dia_nacimiento)//360
    dias= diferencia_fechas(anio_actual, mes_actual, dia_actual, anio_nacimiento, mes_nacimiento, dia_nacimiento)%360
    meses= dias//30
    dia= dias%30
    
    final = "La persona tiene " + str(anios) + " años, " + str(meses) + " meses y " + str (dia) + " dias"

    return final
