import math

x= int (input("Digite el numero: "))

if x < 0:
    print("El numero negativo ", x, "no es valido aqui.")
    y=abs(x) 
    print("Decidi cambiar tu numero ", x, "a valor absoluto", y)
    x = y
    
print("La raiz cuadrada de ", x, "es", math.sqrt(x) )
    