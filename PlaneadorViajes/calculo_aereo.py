# -*- coding: utf-8 -*-

#Le pregunta al usuario la cantidad de adultos viajando y lo guarda en la variable cAdultos
cAdultos = int(input("Ingrese la cantidad de adultos viajando:"))

#Le pregunta al usuario la cantidad de menores viajando y lo guarda en la variable cMenores
cMenores = int(input("Ingrese la cantidad de menores viajando:"))

#Le pregunta al usuario la zona desde la que viajan los pasajeros
zona = int(input("Ingrese la zona desde la que viajan los pasajeros:"))

#TODO realice el cálculo para conocer el costo de transporte aereo e
#     imprimalo usando la funcion print
calculo = (zona*(800000*cMenores))+(zona*(1000000*cAdultos))
print("El costo del transporte aéreo es: " + str(calculo))