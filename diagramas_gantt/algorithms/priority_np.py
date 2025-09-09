
from typing import List, Tuple, Dict
from ..models import preparar_procesos, Proceso

def sim_prioridad_np(base: List[dict]) -> Tuple[List[Tuple[str, float, float]], Dict[str, Proceso]]:
    procesos = preparar_procesos(base)
    tiempo = 0.0
    segmentos = []
    pendientes = set(procesos.keys())
    while pendientes:
        disponibles = [procesos[pid] for pid in pendientes if procesos[pid].llegada <= tiempo]
        if not disponibles:
            tiempo = min(procesos[pid].llegada for pid in pendientes)
            continue
        p = min(disponibles, key=lambda x: (x.prioridad if x.prioridad is not None else float('inf'),
                                            x.llegada, x.pid))
        if p.inicio_primera_vez is None:
            p.inicio_primera_vez = tiempo
        start = tiempo
        end = tiempo + p.rafaga
        segmentos.append((p.pid, start, end))
        tiempo = end
        p.restante = 0.0
        p.fin = end
        pendientes.remove(p.pid)
    return segmentos, procesos
