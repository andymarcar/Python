"""
Ejercicio nivel 2: Agenda de peliculas.
Módulo de cálculos.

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

NOTA IMPORTANTE PARA TENER EN CUENTA EN TODAS LAS FUNCIONES DE ESTE MODULO:
        Los diccionarios de pelicula tienen las siguientes parejas de clave-valor:
            - nombre (str): Nombre de la pelicula agendada.
            - genero (str): Generos de la pelicula separados por comas.
            - duracion (int): Duracion en minutos de la pelicula
            - anio (int): Anio de estreno de la pelicula
            - clasificacion (str): Clasificacion de restriccion por edad
            - hora (int): Hora de inicio de la pelicula
            - dia (str): Indica que día de la semana se planea ver la película
"""

def crear_pelicula(nombre: str, genero: str, duracion: int, anio: int, 
                  clasificacion: str, hora: int, dia: str) -> dict: 
    dic_peliculas = {"nombre":nombre ,
                     "Genero":genero,
                     "Duracion":duracion ,
                     "anio":anio ,
                     "Clasificacion":clasificacion ,
                     "Hora":hora ,
                     "Dia":dia}
    return dic_peliculas

def encontrar_pelicula(nombre_pelicula: str, p1: dict, p2: dict, p3: dict, p4: dict,  p5: dict) -> dict:
    res = None
    n1=str(p1["nombre"])
    n2=str(p2["nombre"])
    n3=str(p3["nombre"])
    n4=str(p4["nombre"])
    n5=str(p5["nombre"])    
    if nombre_pelicula in n1:
        res = p1
    elif nombre_pelicula in n2:
        res = p2
    elif nombre_pelicula in n3:
        res = p3
    elif nombre_pelicula in n4:
        res = p4
    elif nombre_pelicula in n5:
        res = p5
    return res

def encontrar_pelicula_mas_larga(p1: dict, p2: dict, p3: dict, p4: dict, p5: dict) -> dict:
    mayor = p1
    if mayor["Duracion"] < p2["Duracion"]:
        mayor = p2
    if mayor["Duracion"] < p3["Duracion"]:
        mayor = p3
    if mayor["Duracion"] < p4["Duracion"]:
        mayor = p4
    if mayor["Duracion"] < p5["Duracion"]:
        mayor = p5
    return mayor

def duracion_promedio_peliculas(p1: dict, p2: dict, p3: dict, p4: dict, p5: dict) -> str:
    prom = ((p1["Duracion"] + p2["Duracion"] + p3["Duracion"] + p4["Duracion"] + p5["Duracion"])/5)
    HH = int(prom //60)
    MM = int(prom % 60)
    return str(HH)+ ":" +str(MM)

def encontrar_estrenos(p1: dict, p2: dict, p3: dict, p4: dict, p5: dict, anio: int) -> str:
    """Busca entre las peliculas cuales tienen como anio de estreno una fecha estrictamente
       posterior a la recibida por parametro.
    Parametros:
        p1 (dict): Diccionario que contiene la informacion de la pelicula 1.
        p2 (dict): Diccionario que contiene la informacion de la pelicula 2.
        p3 (dict): Diccionario que contiene la informacion de la pelicula 3.
        p4 (dict): Diccionario que contiene la informacion de la pelicula 4.
        p5 (dict): Diccionario que contiene la informacion de la pelicula 5.
        anio (int): Anio limite para considerar la pelicula como estreno.
    Retorna:
        str: Una cadena con el nombre de la pelicula estrenada posteriormente a la fecha recibida. 
        Si hay mas de una pelicula, entonces se retornan los nombres de todas las peliculas 
        encontradas separadas por comas. Si ninguna pelicula coincide, retorna "Ninguna".
    """
    #TODO: completar y remplazar la siguiente línea por el resultado correcto
    estrenos = ""
    if p1["anio"] >= anio:
        estrenos = estrenos+"\n"+p1["nombre"]
    if p2["anio"] >= anio:
        estrenos = estrenos+"\n"+p2["nombre"]
    if p3["anio"] >= anio:
        estrenos = estrenos+"\n"+p3["nombre"]
    if p4["anio"] >= anio:
        estrenos = estrenos+"\n"+p4["nombre"]
    if p5["anio"] >= anio:
        estrenos = estrenos+"\n"+p5["nombre"]
    if estrenos == "":
        estrenos = None
    return estrenos

p1 = crear_pelicula("Shrek",  "Familiar, Comedia", 92, 2001, 'Todos', 1700, "Viernes")
p2 = crear_pelicula("Get Out",  "Suspenso, Terror", 104, 2017, '18+', 2330, "Sábado")  
p3 = crear_pelicula("Icarus",  "Documental, Suspenso", 122, 2017, '18+', 800, "Domingo")
p4 = crear_pelicula("Inception",  "Acción, Drama", 148, 2010, '13+', 1300, "Lunes")
p5 = crear_pelicula("The Empire Strikes Back",  "Familiar, Ciencia-Ficción", 124, 1980, '7+', 1415, "Miércoles")   
    
def cuantas_peliculas_18_mas(p1: dict, p2: dict, p3: dict, p4: dict, p5: dict) -> int:
    """Indica cuantas peliculas de clasificación '18+' hay entre los diccionarios recibidos.
    Parametros:
        p1 (dict): Diccionario que contiene la informacion de la pelicula 1.
        p2 (dict): Diccionario que contiene la informacion de la pelicula 2.
        p3 (dict): Diccionario que contiene la informacion de la pelicula 3.
        p4 (dict): Diccionario que contiene la informacion de la pelicula 4.
        p5 (dict): Diccionario que contiene la informacion de la pelicula 5.
    Retorna:
        int: Numero de peliculas con clasificacion '18+'
    """
    #TODO: completar y remplazar la siguiente línea por el resultado correcto 
    total = 0
    if p1["Clasificacion"]=="18+":
        total+=1
    if p2["Clasificacion"]=="18+":
        total+=1
    if p3["Clasificacion"]=="18+":
        total+=1
    if p4["Clasificacion"]=="18+":
        total+=1
    if p5["Clasificacion"]=="18+":
        total+=1
    return total
def verificarsuper(peli:dict, peli2:dict, nuevah: int, nuevodia: str)->bool:
    superpos=True
    if peli2["Dia"]==nuevodia:
        dp2=peli2["Duracion"]
        horap2=(peli2["Hora"]//100)*60+peli2["Hora"]%60
        nuevah=(nuevah//100)*60+nuevah%100
        if nuevah+dp2>nuevah or horap2<nuevah+dp2:
            superpos=False
    return superpos
def reagendar_pelicula(peli:dict, nueva_hora: int, nuevo_dia: str, 
                       control_horario: bool, p1: dict, p2: dict, p3: dict, p4: dict, p5: dict)->bool: 
    respuesta=False
    if not "Documental" in peli["Genero"] or "Documental" in peli["Genero"] and nueva_hora<2200:
        if not "Drama" in peli["Genero"] or "Drama" in peli["Genero"] and nuevo_dia!="Viernes":
            if nuevo_dia!="Sábado"or"Domingo"and 600<nueva_hora<2300:
                if (verificarsuper(peli,p1,nueva_hora,nuevo_dia)==True) and (verificarsuper(peli,p2,nueva_hora,nuevo_dia)==True) and (verificarsuper(peli,p3,nueva_hora,nuevo_dia)==True) and (verificarsuper(peli,p4,nueva_hora,nuevo_dia)==True) and (verificarsuper(peli,p5,nueva_hora,nuevo_dia)==True):
                    respuesta=True
    return respuesta
    
def decidir_invitar(peli: dict, edad_invitado: int, autorizacion_padres: bool)->bool:
    respuesta = False
    if edad_invitado>=17:
        if "Terror" in peli["Genero"] and edad_invitado>15 or not "Terror" in peli["Genero"]:
            if edad_invitado<11 and "Familiar" in peli["Genero"] or edad_invitado>10 and not "Familiar" in peli["Genero"]:
                if peli["Clasificacion"]=="18+" and edad_invitado>18 and autorizacion_padres==False or autorizacion_padres==True:
                    respuesta=True
                elif peli["Clasificacion"]=="16+" and edad_invitado>15 and autorizacion_padres==False or autorizacion_padres==True:
                    respuesta=True
                elif peli["Clasificacion"]=="13+" and edad_invitado>12 and autorizacion_padres==False or autorizacion_padres==True:
                    respuesta=True
                elif peli["Clasificacion"]=="7+" and edad_invitado>6 and autorizacion_padres==False or autorizacion_padres==True:
                    respuesta=True
                elif peli["Clasificacion"]=="Todos" and autorizacion_padres==False or autorizacion_padres==True:
                    respuesta=True
    return respuesta







