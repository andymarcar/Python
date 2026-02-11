x1=int(input("Por favor ingrese el primer valor: "))
x2=int(input("Por favor ingrese el segundo valor: "))
x3=int(input("Por favor ingrese el tercer valor: "))

y1=x1
y2=x2
y3=x3

x1=y2
x2=y3
x3=y1

print("La rotacion es: ", (x1,x2,x3))

#Capital inicial
z1=int(input("Cantidad en pesos: "))
z2=float(input("Tasa de Interes: "))
z3=int(input("Años: "))


Capital_inicial= z1*(1+z2/100)**z3
#C * (1 + x /100)n
print(Capital_inicial)
