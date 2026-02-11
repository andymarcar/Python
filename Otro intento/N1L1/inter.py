
def transformar(letra:str)->str:
    numero= ord(letra)
    numero = numero - 2
    return chr(numero)
def preguntarTexto()->str:
    texto = input ("Ingrese un texto: ")
    return texto
def mostrarTexto (texto:str)->None:
    print("Resultado: ", texto)