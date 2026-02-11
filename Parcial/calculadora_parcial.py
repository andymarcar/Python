def tiempo_a_segundos(horas:int, minutos:int, segundos: int)->int:
    h_s=horas*3600
    m_s=minutos*60
    
    r=h_s+m_s+segundos
    return r

def hora_llegada_segundos(hora_partida: int, min_partida: int, seg_partida: int, hora_vuelo: int, min_vuelo: int, seg_vuelo:int)->int:
    hv_s=hora_vuelo*3600
    mv_s=min_vuelo*60
    r1=hv_s+mv_s+seg_vuelo
    r2= (tiempo_a_segundos(hora_partida, min_partida, seg_partida))+r1
    return r2