
from dataclasses import dataclass, field
from typing import Optional, Dict, List

@dataclass
class Proceso:
    pid: str
    llegada: float
    rafaga: float
    prioridad: Optional[int] = None
    restante: float = field(init=False)
    inicio_primera_vez: Optional[float] = field(default=None, init=False)
    fin: Optional[float] = field(default=None, init=False)

    def __post_init__(self):
        self.restante = self.rafaga

def preparar_procesos(base: List[dict]) -> Dict[str, "Proceso"]:
    procesos = [Proceso(**p) for p in base]
    return {p.pid: p for p in procesos}
