# -*- coding: utf-8 -*-
import inter

def iniciar()->None:
    texto = inter.preguntarTexto()
    nuevo = ""
    for t in texto:
        nuevo += inter.transformar(t)
        
    inter.mostrarTexto(nuevo)
    
iniciar();