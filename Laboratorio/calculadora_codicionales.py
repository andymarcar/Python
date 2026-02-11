import math


def lanzamiento_moneda(nombre1:str, nombre2:str , resp: str)->str:

    if resp == "cara":
        return nombre1
    else :
        return nombre2

def clasificar(a1:float, a2: float, a3:float)-> str:
    
    respuesta=""
    
    if a1==a2 and a2 !=a3:
        respuesta="Triangulo isoseles"
    elif a1!=a3 and a3 !=a2:
        respuesta="Triangulo escaleno"
    else:
        respuesta="Triangulo equilatero"
    return respuesta

def solucionar(a:float, b:float, c:float)->str:
    
    x= float( math.sqrt((b**2)-4(a*c)))
    x1= -(b)+x
    x2= x1/(2*a)
    respuesta= x2
    
    return respuesta



    
