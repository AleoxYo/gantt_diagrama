
from typing import List, Tuple, Dict
from ..models import preparar_procesos, Proceso

def sim_fifo(base: List[dict]) -> Tuple[List[Tuple[str, float, float]], Dict[str, Proceso]]:
    procesos = preparar_procesos(base)
    tiempo = 0.0
    segmentos = []
    for p in sorted(procesos.values(), key=lambda x: (x.llegada, x.pid)):
        if tiempo < p.llegada:
            tiempo = p.llegada
        if p.inicio_primera_vez is None:
            p.inicio_primera_vez = tiempo
        start = tiempo
        end = tiempo + p.rafaga
        segmentos.append((p.pid, start, end))
        tiempo = end
        p.restante = 0.0
        p.fin = end
    return segmentos, procesos
