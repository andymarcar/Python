import calculadora_codicionales as mod

def ejecutar_lanzamiento()->None:
    print("Vamos a determinar quién ganará en el lanzamiento de moneda")
    nom1 = str (input("Digite su nombre si selecciono cara: "))
    nom2 = str (input("Digite su nombre si selecciono sello: "))
    resp = str(input("Introdusca por cual lado callo: "))
    respuesta = mod.lanzamiento_moneda(nom1,nom2,resp)
    print("El  gandador es,", respuesta)

             
def ejecutar_clasificar()->None:
    print("Vamos a determinar de qué tipo es un triángulo dados sus ángulos")
    a1=float(input("Inserte el primer angulo: "))
    a2=float(input("Inserte el segundo angulo: "))
    a3=float(input("Inserte el tercer angulo: "))
    respuesta= mod.clasificar(a1,a2,a3)
    print(respuesta)

def ejecutar_solucionar()->None:
    print("Vamos a tratar de hallar las soluciones de una ecuación cuadrática")
    a=float(input("Inserte el primer angulo: "))
    b=float(input("Inserte el segundo angulo: "))
    c=float(input("Inserte el tercer angulo: "))
    respuesta=mod.solucionar(a,b,c)
    print(respuesta)

def mostrar_menu()->None:
    print ("Menu principal")
    print ("(1) Lanzamiento moneda")
    print ("(2) Tipo de triángulo")
    print ("(3) Solución ecuación cuadrática")

    x = input("Seleccione su opción: ")

    if x == "1":
        ejecutar_lanzamiento()
    elif x == "2":
        ejecutar_clasificar()
    elif x == "3":
        ejecutar_solucionar()
    else:
        print("Selección inválida")

def iniciar_aplicacion()->None:
    print("Bienvenido al laboratorio de condicionales")
    mostrar_menu()

#PROGRAMA PRINCIPAL
iniciar_aplicacion()

    