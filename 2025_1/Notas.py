n1=float(input("Ingrese la primera nota: "))
n2=float(input("Ingrese la segunda nota: "))
n3=float(input("Ingrese la tercera nota: "))

n1t= n1*0.15
n2t= n2*0.20
n3t= n3*0.25

sum = n1t+n2t+n3t

nes = 70-sum

res = (nes*100)/40

print("El nota necesaria para obtener la nota minima es: ",round(res,2) )


