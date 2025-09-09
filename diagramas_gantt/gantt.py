
import matplotlib.pyplot as plt
from matplotlib import colors as mcolors
from matplotlib.widgets import Button
from typing import List, Tuple, Dict

# Colores fijos
COLOR_TS = "#7f7f7f"   # gris
COLOR_TE = "#8B4513"   # café

def build_process_palette(pids: List[str]) -> Dict[str, str]:
    tab10 = plt.get_cmap("tab10").colors
    return {pid: mcolors.to_hex(tab10[i % len(tab10)]) for i, pid in enumerate(sorted(pids))}

def compute_wait_intervals(pid, segmentos, llegada, fin):
    segs = [(s, e) for p, s, e in segmentos if p == pid]
    if not segs:
        return []
    segs.sort()
    waits = []
    if llegada < segs[0][0]:
        waits.append((llegada, segs[0][0]))
    for (s1, e1), (s2, e2) in zip(segs, segs[1:]):
        if e1 < s2:
            waits.append((e1, s2))
    return waits

class MultiChartViewer:
    """
    Ventana única con botones GUI "Prev" y "Next" en la figura (no teclado).
    """
    def __init__(self, charts):
        # charts: list of (titulo, segmentos, llegadas, fines)
        self.charts = charts
        self.index = 0
        self.fig, self.ax = plt.subplots()
        # Crear ejes para botones (posición normalizada)
        self.axprev = self.fig.add_axes([0.72, 0.02, 0.1, 0.06])
        self.axnext = self.fig.add_axes([0.84, 0.02, 0.1, 0.06])
        self.bprev = Button(self.axprev, '⟵ Prev')
        self.bnext = Button(self.axnext, 'Next ⟶')
        self.bprev.on_clicked(self.prev)
        self.bnext.on_clicked(self.next)
        self.redraw()

    def prev(self, event):
        self.index = (self.index - 1) % len(self.charts)
        self.redraw()

    def next(self, event):
        self.index = (self.index + 1) % len(self.charts)
        self.redraw()

    def redraw(self):
        self.ax.clear()
        titulo, segmentos, llegadas, fines = self.charts[self.index]
        procesos = sorted({pid for pid, _, _ in segmentos})
        ymap = {pid: i for i, pid in enumerate(procesos)}
        palette = build_process_palette(procesos)

        # 1) TS como banda ancha gris con borde y hatch suave para que se note
        for pid in procesos:
            y = ymap[pid]
            st = llegadas.get(pid); en = fines.get(pid)
            if st is not None and en is not None:
                self.ax.barh(
                    y, en - st, left=st, height=0.85,  # más alto para sobresalir
                    color=COLOR_TS, alpha=0.18, edgecolor="#5a5a5a", linewidth=1.0,
                    hatch='///', zorder=1
                )

        # 2) TE en café sobre TS (intervalos de espera)
        for pid in procesos:
            y = ymap[pid]
            for s, e in compute_wait_intervals(pid, segmentos, llegadas.get(pid, 0.0), fines.get(pid, 0.0)):
                self.ax.barh(
                    y, e - s, left=s, height=0.85,
                    color=COLOR_TE, alpha=0.35, edgecolor="#6b3410", linewidth=0.8,
                    zorder=2
                )

        # 3) CPU (segmentos) encima con color por proceso y borde
        for pid, s, e in segmentos:
            y = ymap[pid]
            self.ax.barh(
                y, e - s, left=s, height=0.55,
                color=palette[pid], edgecolor="black", linewidth=1.0,
                zorder=3
            )
            self.ax.text((s + e) / 2, y, pid, va="center", ha="center", fontsize=9, zorder=4)

        self.ax.set_yticks(list(ymap.values()))
        self.ax.set_yticklabels(procesos)
        self.ax.set_xlabel("Tiempo")
        self.ax.set_ylabel("Procesos")
        self.ax.set_title(titulo)

        from matplotlib.patches import Patch
        legend_elems = [
            Patch(facecolor=COLOR_TS, edgecolor="#5a5a5a", alpha=0.18, hatch='///', label='TS (Sistema/Retorno)'),
            Patch(facecolor=COLOR_TE, edgecolor="#6b3410", alpha=0.35, label='TE (Espera)'),
            # Patch(facecolor="#cccccc", edgecolor="black", label='CPU (color por proceso)')
        ]
        self.ax.legend(handles=legend_elems, loc="upper right")

        # Límites
        all_times = []
        for _, s, e in segmentos:
            all_times += [s, e]
        for pid in procesos:
            if pid in llegadas and pid in fines:
                all_times += [llegadas[pid], fines[pid]]
        if all_times:
            self.ax.set_xlim(min(all_times) - 0.5, max(all_times) + 0.5)

        self.fig.canvas.draw_idle()

def show_charts(charts):
    MultiChartViewer(charts)
    plt.show()
