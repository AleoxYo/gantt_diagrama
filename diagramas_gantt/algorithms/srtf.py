
from typing import List, Tuple, Dict
from ..models import preparar_procesos, Proceso

def sim_srtf(base: List[dict]) -> Tuple[List[Tuple[str, float, float]], Dict[str, Proceso]]:
    procesos = preparar_procesos(base)
    tiempo = 0.0
    segmentos = []
    pendientes = set(procesos.keys())
    while pendientes:
        disponibles = [procesos[pid] for pid in pendientes if procesos[pid].llegada <= tiempo]
        if not disponibles:
            tiempo = min(procesos[pid].llegada for pid in pendientes)
            continue
        candidato = min(disponibles, key=lambda x: (x.restante, x.llegada, x.pid))
        next_arrivals = [procesos[pid].llegada for pid in pendientes if procesos[pid].llegada > tiempo]
        next_arrival = min(next_arrivals) if next_arrivals else None
        if candidato.inicio_primera_vez is None:
            candidato.inicio_primera_vez = tiempo
        start = tiempo
        if next_arrival is None:
            run_until = tiempo + candidato.restante
        else:
            finish_time = tiempo + candidato.restante
            run_until = min(finish_time, next_arrival)
        candidato.restante -= (run_until - tiempo)
        tiempo = run_until
        segmentos.append((candidato.pid, start, tiempo))
        if candidato.restante <= 1e-9:
            candidato.fin = tiempo
            pendientes.remove(candidato.pid)
    fusion = []
    for pid, s, e in segmentos:
        if fusion and fusion[-1][0] == pid and abs(fusion[-1][2]-s) < 1e-9:
            prev = fusion[-1]; fusion[-1] = (prev[0], prev[1], e)
        else:
            fusion.append((pid, s, e))
    return fusion, procesos
