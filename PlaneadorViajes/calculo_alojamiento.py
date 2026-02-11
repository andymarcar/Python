# -*- coding: utf-8 -*-

#Le pregunta al usuario la cantidad de personas que se alojaran y lo guarda en la variable viajeros
viajeros = int(input("Ingrese la cantidad de viajeros que se alojaran: "))

#Le pregunta al usuario la cantidad de noches que se alojaran y lo guarda en la variable noches
noches = int(input("Ingrese la cantidad de noches que se alojaran: "))

#TODO   realice el cálculo para conocer el costo de alojamiento aereo e
#       imprimalo usando la funcion print
#Ayuda: Calcule la cantidad de grupos de 3 completos que viajan
#       Calcule la cantidad de personas adicionales (que no completan un grupo de 3) viajando
#       Calcule el costo del alojamiento

g3 = viajeros // 3 * 70000
rest= viajeros % 3 * 50000
r= (g3 + rest) * noches

print("El costo del alojamiento es: ", r)
