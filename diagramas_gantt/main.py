
from pathlib import Path
import sys
from typing import List, Dict
import pandas as pd
from .metrics import recolectar_metricas
from .gantt import show_charts
from .algorithms.fifo import sim_fifo
from .algorithms.sjf import sim_sjf_np
from .algorithms.priority_np import sim_prioridad_np
from .algorithms.srtf import sim_srtf
from .algorithms.round_robin import sim_round_robin

def cargar_procesos(path: Path) -> List[dict]:
    df = pd.read_csv(path); registros=[]
    for _,r in df.iterrows():
        d={"pid":str(r["pid"]),"llegada":float(r["llegada"]),"rafaga":float(r["rafaga"])}
        d["prioridad"]=int(r["prioridad"]) if "prioridad" in df.columns and not pd.isna(r["prioridad"]) else None
        registros.append(d)
    return registros

def procesos_ejemplo(): return [
    {"pid":"P1","llegada":0,"rafaga":4,"prioridad":2},
    {"pid":"P2","llegada":1,"rafaga":2,"prioridad":3},
    {"pid":"P3","llegada":2,"rafaga":4,"prioridad":1},
    {"pid":"P4","llegada":3,"rafaga":2,"prioridad":4},]

def to_llegadas_fines(procs): return {pid:p.llegada for pid,p in procs.items()},{pid:p.fin for pid,p in procs.items()}

def main():
    procesos=cargar_procesos(Path(sys.argv[1])) if len(sys.argv)>1 else procesos_ejemplo()
    charts=[]
    g,pr=sim_fifo(procesos); charts.append(("FIFO",g,*to_llegadas_fines(pr))); print("\nFIFO\n",recolectar_metricas(pr))
    g,pr=sim_sjf_np(procesos); charts.append(("SJF",g,*to_llegadas_fines(pr))); print("\nSJF\n",recolectar_metricas(pr))
    g,pr=sim_prioridad_np(procesos); charts.append(("Prioridad",g,*to_llegadas_fines(pr))); print("\nPrioridad\n",recolectar_metricas(pr))
    g,pr=sim_srtf(procesos); charts.append(("SRTF",g,*to_llegadas_fines(pr))); print("\nSRTF\n",recolectar_metricas(pr))
    g,pr=sim_round_robin(procesos,2.0); charts.append(("Round Robin q=2",g,*to_llegadas_fines(pr))); print("\nRound Robin\n",recolectar_metricas(pr))
    show_charts(charts)

if __name__=="__main__": main()
