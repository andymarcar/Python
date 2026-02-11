

def tiempo_transferencia (tamano: float, ancho_banda:int)->str:
    Tg= tamano*1024
    Am= ancho_banda/8
    
    pest=Tg/Am
    seg= pest % 60
    minu1= pest//60
    minu2= minu1 % 60
    hora= minu1//60
    r_f= "El archivo tardara " + str(hora) + " horas, " + str(minu2) + " minutos y " + str(seg) + " segundos en transferirse"
    return r_f

def costo_procesamiento_compromiso (dedicados:int, compartidas:int, costo:float)->float:
    cost= round(costo*0.10,3)
    cos= costo-cost
    num1=costo*dedicados
    num2=cos*compartidas
    
    r1=num1**(9/10)
    r2=num2**(17/20)
    rt= r1+r2
    rp= rt*24
    rs= rp*30
    return round (rs,2)

def costo_procesamiento_libre(dedicados:int, compartidas:int, cost:float)->float:
    num1=round(cost*dedicados,2)
    num2=round(cost*compartidas,2)

    
    rt= round(num1+num2,2)
    rp= rt*24
    rs= rp*30
    return round (rs,2)

def costo_almacenamiento (lectura:int, escritura:int, almacenamiento:float)->float:
    l=lectura/1000
    l2= l*0.0004
    e=escritura/1000
    e2=e*0.005
    a=almacenamiento * 0.023
    
    rt=l2+e2+a
    return round(rt,2)

def costo_transferencia (datos: float, porcentaje_aws:float)->float:
    d=0.09*datos
    d1=d-0.09
    h=d1*0.02
    p= h*porcentaje_aws
    rt=p+d1
    
    return round(rt,2)



    
    