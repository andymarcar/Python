import random


def x ()->int:
    numero = random.randint(1,50)
    return numero



def comparar_numeros ( numero_usuario: int)->str:

    intentos = 0
    
    numero=x()
    
    absoluto= abs(int(numero_usuario)-int(numero))
    
    juego= True
    
    while juego:
        
        intentos+=1
    
        
    
        if intentos <=5:
            escogido = int(input("Introdusca un numero entre 1 y 50: "))
            if escogido == numero:
                print("¡Has adivinado mi numero!. Ganaste")
                juego=False
            elif escogido > numero:
                print("Tu numero es mas alto que el mio.")
            elif escogido < numero:
                print("Tu numero es mas bajo que el mio.")
            elif escogido > numero and absoluto<=5:
                print("Tu numero es mas alto que el mio, pero estas muy cerca")
            elif escogido < numero and absoluto<=5:
                print("Tu numero es mas bajo que el mio, pero estas muy cerca")
        else:
            print("Se acabaron tus intentos. Perdiste")
            juego = False
    
    
def insertar_numero()->None:
    n=input("Inserte un numero: ")
    comparar_numeros (n)

insertar_numero()
    
    