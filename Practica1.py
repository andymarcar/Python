def calcular_diferencia(lado:float)->float:
    return calcular_cuadrado(lado) - calcular_circulo(lado/2)

def calcular_cuadrado(lado:float)->float:
    return lado*lado

def calcular_circulo(radio:float)->float:
    return 3.1416*radio*radio
    
    
lado_cuadrado=float(input("Digite el lado del cuadrado: "))

Area_total= calcular_diferencia(lado_cuadrado)

print("El area sombreada es: ", round(Area_total,2))
