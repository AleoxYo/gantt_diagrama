
from typing import List, Tuple, Dict
from collections import deque
from ..models import preparar_procesos, Proceso

def sim_round_robin(base: List[dict], quantum: float = 2.0) -> Tuple[List[Tuple[str, float, float]], Dict[str, Proceso]]:
    procesos = preparar_procesos(base)
    tiempo = 0.0
    segmentos = []
    arrivals = sorted(procesos.values(), key=lambda x: (x.llegada, x.pid))
    ready = deque(); i = 0
    def encolar_hasta(t):
        nonlocal i
        while i < len(arrivals) and arrivals[i].llegada <= t:
            ready.append(arrivals[i]); i += 1
    encolar_hasta(tiempo)
    while ready or i < len(arrivals):
        if not ready:
            tiempo = max(tiempo, arrivals[i].llegada); encolar_hasta(tiempo)
        p = ready.popleft()
        if p.inicio_primera_vez is None: p.inicio_primera_vez = max(tiempo, p.llegada)
        start = max(tiempo, p.llegada)
        if tiempo < start: tiempo = start
        exec_time = min(quantum, p.restante)
        end = tiempo + exec_time
        segmentos.append((p.pid, tiempo, end))
        p.restante -= exec_time; tiempo = end
        encolar_hasta(tiempo)
        if p.restante > 1e-9: ready.append(p)
        else: p.fin = tiempo
    fusion = []
    for pid, s, e in segmentos:
        if fusion and fusion[-1][0] == pid and abs(fusion[-1][2]-s) < 1e-9:
            prev = fusion[-1]; fusion[-1] = (prev[0], prev[1], e)
        else: fusion.append((pid, s, e))
    return fusion, procesos
