import math 

def calcular_fuerza_gravedad (masa_1: float, masa_2:float, distancia:float)->float:
    G = 6.67e-11
    total_1 = G*masa_1*masa_2
    resultado = total_1/distancia**2
    return round(resultado,-20)
    
def calcular_constante_K (masa:float)-> float:
    G = 6.67e-11
    total_1 = 4*(3.14)**2
    resultado = (total_1)/(G*masa)
    return round(resultado,21)          

def calcular_periodo (masa:float, distancia_media:float)->float:
    distancia_3  = (distancia_media)**3
    periodo_1 = calcular_constante_K(masa)*distancia_3
    resultado = math.sqrt(periodo_1)
    return round (resultado,2)

def raiz_cubica (numero:float)->float:
    return numero**(1/3)

def calcular_distancia_media (masa: float, periodo: float)->float:
    K1 = calcular_constante_K(masa)
    periodo2 = (periodo)**2
    r1 = periodo2/K1
    respuesta =raiz_cubica(r1)
    return round(respuesta,2)
    
def calculos_estelares (planeta_1: str, planeta_2: str,masa: float, periodo_1:float ,proporcion: float)->str:
    periodo_e2= periodo_1**2
    porcion_e3= 1/(proporcion)**3
    r1= periodo_e2*porcion_e3
    periodo_2 = math.sqrt(r1)
    p1_d = round(periodo_1/86400,2)
    p2_d = round(periodo_2/86400,2)
    dm_1 = round(calcular_distancia_media(masa, periodo_1)/1000)
    dm_2 = round (calcular_distancia_media(masa, periodo_2)/1000)
    r_f = "Si el año de " + planeta_1 + " tarda " + str(p1_d) + " días a " + str(dm_1) + " KM de distancia, el año de " + str(planeta_2) + " tardará " + str(p2_d) + " dìas a " + str(dm_2) + " Km de distancia. " 
    return r_f
    

