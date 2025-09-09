
from typing import Dict
import pandas as pd
from .models import Proceso

def recolectar_metricas(procesos: Dict[str, Proceso]):
    registros = []
    for p in sorted(procesos.values(), key=lambda x: x.pid):
        ts = (p.fin - p.llegada) if p.fin is not None else None
        te = (ts - p.rafaga) if ts is not None else None
        tr = (p.inicio_primera_vez - p.llegada) if p.inicio_primera_vez is not None else None
        registros.append({
            "Proceso": p.pid,
            "Llegada": p.llegada,
            "Ráfaga": p.rafaga,
            "Prioridad": p.prioridad,
            "Inicio (1ra vez)": p.inicio_primera_vez,
            "Fin": p.fin,
            "TE (Espera)": te,
            "TS (Sistema/Retorno)": ts,
            "TR (Respuesta)": tr
        })
    df = pd.DataFrame(registros)
    promedios = {
        "Proceso": "Promedios",
        "Llegada": "",
        "Ráfaga": df["Ráfaga"].mean(),
        "Prioridad": "",
        "Inicio (1ra vez)": "",
        "Fin": "",
        "TE (Espera)": df["TE (Espera)"].mean(),
        "TS (Sistema/Retorno)": df["TS (Sistema/Retorno)"].mean(),
        "TR (Respuesta)": df["TR (Respuesta)"].mean(),
    }
    df = pd.concat([df, pd.DataFrame([promedios])], ignore_index=True)
    return df
