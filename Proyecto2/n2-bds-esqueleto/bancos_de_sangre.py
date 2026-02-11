"""
Ejercicio nivel 2: Bancos de Sangre.
Modulo de calculos.

Temas:
* Variables.
* Tipos de datos.
* Expresiones aritmeticas.
* Instrucciones basicas y consola.
* Dividir y conquistar: funciones y paso de parametros.
* Especificacion y documentacion.
* Instrucciones condicionales.
* Diccionarios.
@author: Cupi2

NOTA IMPORTANTE PARA TENER EN CUENTA EN TODAS LAS FUNCIONES DE ESTE MoDULO:
        Los diccionarios de los bancos de sangre tienen las siguientes parejas de llave-valor:
            -   nombre (str): Nombre del banco.
            -   localidad (str): Nombre de la localidad donde se encuentra el banco.
            -   donantes (int): Numero de donantes que ha tenido el banco.
            -   A+ (int): Cantidad de bolsas disponibles de tipo A positivo.
            -   A- (int): Cantidad de bolsas disponibles de tipo A negativo.
            -   B+ (int): Cantidad de bolsas disponibles de tipo B positivo.
            -   B- (int): Cantidad de bolsas disponibles de tipo B negativo.
            -   AB+ (int): Cantidad de bolsas disponibles de tipo AB positivo.
            -   AB- (int): Cantidad de bolsas disponibles de tipo AB negativo.
            -   O+ (int): Cantidad de bolsas disponibles de tipo O positivo.
            -   O- (int): Cantidad de bolsas disponibles de tipo O negativo.
"""

def crear_banco(nombre:str, loc:str, cant_donantes:int, a_positivo:int, a_negativo:int,
                b_positivo:int, b_negativo:int, ab_positivo:int, ab_negativo:int,
                o_positivo:int, o_negativo:int)->dict:
    dic_banco_sangre = {"nombre": nombre,
                        "localidad": loc,
                        "donantes": cant_donantes,
                        "A+": a_positivo,
                        "A-": a_negativo,
                        "B+": b_positivo,
                        "B-": b_negativo,
                        "AB+": ab_positivo,
                        "AB-": ab_negativo,
                        "O+": o_positivo,
                        "O-": o_negativo}
    return dic_banco_sangre


def buscar_banco(nombre_banco:str, b1:dict, b2:dict, b3:dict, b4:dict)->dict:

    resp=None
    n1=str(b1["nombre"])
    n2=str(b2["nombre"])
    n3=str(b3["nombre"])
    n4=str(b4["nombre"])
   
    if nombre_banco in n1:
        resp = b1
    elif nombre_banco in n2:
        resp = b2
    elif nombre_banco in n3:
        resp = b3
    elif nombre_banco in n4:
        resp = b4


    return resp


def validar_donante(genero:str, edad:int, peso:int)->int:
    respuesta = False
    if edad >= 18 and edad <= 64 and peso > 50:
        if genero == "M" and peso < 80:
            respuesta = True
        elif genero == "M" and peso >= 80 and peso <= 120 :
            respuesta = True
        else:
            respuesta = True
            if genero == "F" and peso < 75:
                respuesta = True
            else:
                respuesta = True

    return respuesta


def recibir_donacion(genero:str, edad:int, peso:int, tipo:str, banco:dict)->int:
    """Registra una donacion de bolsas de sangre segun las reglas descritas en
       el enunciado.
    Parametros:
        genero (str): Genero del donante, puede ser "M" o "F".
        edad (int): Edad del donante en años.
        peso (int): Peso del donante en kilogramos.
        tipo (str): Tipo de sangre del donante. Corresponde a uno de los tipos válidos
                    
        banco (banco): Banco de sangre receptor.
    Retorna:
        int: El numero de bolsas que se donaron.
    """
    res=0
    if validar_donante(genero, edad, peso) == True:
        
        

        
    

    #TODO: completar y remplazar la siguiente linea por el resultado correcto
    return 0


def suministrar_bolsas(tipo:str,cantidad:int,banco:dict)->bool:
    """Registra un suministro de bolsas de sangre a un hospital segun las reglas
       descritas en el enunciado. Esta funcion es responsable de verificar previamente
       que el suministro sea viable.
    Parametros:
        tipo (str): Tipo de sangre que se necesita. Corresponde a uno de los tipos válidos
                    A+, A-, AB+, AB-, B+, B-, O+, O-
        cantidad (int): Cantidad de bolsas que se desean suministrar.
        banco (banco): Banco de sangre que suministrara las bolsas.
    Retorna:
        bool: True si el suministro pudo ser realizado. False de lo contrario.
    """

    #TODO: completar y remplazar la siguiente linea por el resultado correcto
    return False


def transferir_bolsas(tipo:str,cantidad:int,banco1:dict,banco2:dict)->int:
    """Registra una transferencia de bolsas de sangre entre bancos segun las reglas
       descritas en el enunciado. Esta funcion es responsable de verificar previamente
       que la transferencia sea viable.
    Parametros:
        tipo (str): Tipo de sangre que se necesita. Corresponde a uno de los tipos válidos
                    A+, A-, AB+, AB-, B+, B-, O+, O-
        cantidad (int): Cantidad de bolsas que se desean transferir.
        banco1 (banco): Banco de sangre origen.
        banco2 (banco): Banco de sangre destino.
    Retorna:
        int: Numero de bolsas efectivamente transferidas. 0 en caso de que no se haya
        podido realizar la transferencia.
    """
    sumi= False
    
    if tipo == banco ["A+"]:
        banco["A+"]=banco["A+"]-cantidad
        if banco ["A+"] >= 5:
            sumi=True
        else:
            sumi
        

    #TODO: completar y remplazar la siguiente linea por el resultado correcto
    return 0


def buscar_por_localidad(b1:dict, b2:dict, b3:dict, b4:dict, cadena: str)->str:

    localidad = ""
    if b1["localidad"] >= cadena:
        localidad = localidad+ba1["nombre"]
    elif b2["localidad"] >= cadena:
        localidad = localidad+ba2["nombre"]
    elif b3["localidad"] >= cadena:
        localidad = localidad+ba3["nombre"]
    elif b4["localidad"] >= cadena:
        localidad = localidad+ba4["nombre"]
    elif localidad == "":
        localidad = None
    return localidad
ba1 = crear_banco("Techo", "Kennedy", 0, 48, 42, 36, 13, 31, 50, 43, 42)
ba2 = crear_banco("Shaio", "Suba", 0, 20, 23, 21, 28, 32, 7, 36, 5)
ba3 = crear_banco("Bachue", "Engativa", 0, 23, 42, 45, 15, 50, 34, 20, 26)
ba4 = crear_banco("Cardioinfantil", "Usaquen",  0, 7, 20, 16, 37, 7, 43, 25, 10)


    


def banco_con_mas_bolsas_de_un_tipo(b1:dict, b2:dict, b3:dict, b4:dict,tipo:str)->dict:
    """Busca el banco de sangre que tiene la mayor cantidad de bolsas del tipo recibido
       por parametro.
    Parametros:
        b1 (dict): Diccionario con la informacion del banco 1.
        b2 (dict): Diccionario con la informacion del banco 2.
        b3 (dict): Diccionario con la informacion del banco 3.
        b4 (dict): Diccionario con la informacion del banco 4.
        tipo (str): Tipo de sangre a buscar. Corresponde a uno de los tipos válidos
                    A+, A-, AB+, AB-, B+, B-, O+, O-
    Retorna:
        dict: El diccionario del banco con mayor disponibilidad de bolsas del tipo
        recibido por parametro.
    """
 

    #TODO: completar y remplazar la siguiente linea por el resultado correcto
    return None


def disponibilidad_por_tipo(b1:dict, b2:dict, b3:dict, b4:dict, tipo:str)->int:
    """Calcula la cantidad de bolsas de sangre disponibles en todos los bancos
       de un tipo de sangre en especifico.
    Parametros:
        b1 (dict): Diccionario con la informacion del banco 1.
        b2 (dict): Diccionario con la informacion del banco 2.
        b3 (dict): Diccionario con la informacion del banco 3.
        b4 (dict): Diccionario con la informacion del banco 4.
        tipo (str): Tipo de sangre a consultar. Corresponde a uno de los tipos válidos
                    A+, A-, AB+, AB-, B+, B-, O+, O-
    Retorna:
        int: La suma de todas las bolsas disponibles en todos los bancos del
        tipo de sangre a consultar.
    """

    #TODO: completar y remplazar la siguiente linea por el resultado correcto
    return 0


def tipo_mas_escaso(b1:dict, b2:dict, b3:dict, b4:dict)->str:
    """Busca el tipo de sangre que tiene la menor cantidad de bolsas disponibles
       teniendo en cuenta todos los bancos.
    Parametros:
        b1 (dict): Diccionario con la informacion del banco 1.
        b2 (dict): Diccionario con la informacion del banco 2.
        b3 (dict): Diccionario con la informacion del banco 3.
        b4 (dict): Diccionario con la informacion del banco 4.
    Retorna:
        str: Cadena de caracteres con el tipo de sangre menos disponible.
    """

    #TODO: completar y remplazar la siguiente linea por el resultado correcto
    return ""


def hay_tipo_en_riesgo(b1:dict, b2:dict, b3:dict, b4:dict, riesgo:int)->bool:
    """Determina si existe un tipo de sangre cuya cantidad total de bolsas (teniendo
       en cuenta los 4 bancos) es inferior al numero recibido por parametro.
    Parametros:
        b1 (dict): Diccionario con la informacion del banco 1.
        b2 (dict): Diccionario con la informacion del banco 2.
        b3 (dict): Diccionario con la informacion del banco 3.
        b4 (dict): Diccionario con la informacion del banco 4.
        riesgo (int): Numero minimo para considerar un tipo de sangre como en riesgo.
    Retorna:
        bool: True si hay algun tipo en riesgo, False de lo contrario.
    """

    #TODO: completar y remplazar la siguiente linea por el resultado correcto
    return False


def promedio_donantes(b1:dict, b2:dict, b3:dict, b4:dict)->float:
    """Calcula la cantidad promedio de donantes por banco de sangre.
    Parametros:
        b1 (dict): Diccionario con la informacion del banco 1.
        b2 (dict): Diccionario con la informacion del banco 2.
        b3 (dict): Diccionario con la informacion del banco 3.
        b4 (dict): Diccionario con la informacion del banco 4.
    Retorna:
        float: Promedio de donantes entre los 4 bancos, redondeado a 2
        decimales.
    """

    #TODO: completar y remplazar la siguiente linea por el resultado correcto
    return 0.0