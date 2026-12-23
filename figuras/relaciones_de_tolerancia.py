"""Figura de «Relaciones de tolerancia»."""
import numpy as np
from matplotlib.patches import Circle, Ellipse

from estilo import AZUL, LINEA, NARANJA, TINTA, VERDE, guardar, lienzo


def bloques():
    fig, ax = lienzo(8.4, 4.2)
    pos = {"a": (1.4, 2.9), "b": (1.4, 1.3), "c": (2.95, 2.1), "d": (4.85, 2.1),
           "e": (6.75, 2.1)}
    # bloques, dibujados primero para que queden detrás
    ax.add_patch(Circle((1.95, 2.1), 1.3, fc=AZUL, alpha=0.18, ec=AZUL, lw=1.8, zorder=1))
    for (u, v), color in [(("c", "d"), VERDE), (("d", "e"), NARANJA)]:
        (x1, y1), (x2, y2) = pos[u], pos[v]
        ax.add_patch(Ellipse(((x1 + x2) / 2, (y1 + y2) / 2), abs(x2 - x1) + 1.05, 1.05,
                             fc=color, alpha=0.18, ec=color, lw=1.8, zorder=1))
    for u, v in [("a", "b"), ("a", "c"), ("b", "c"), ("c", "d"), ("d", "e")]:
        (x1, y1), (x2, y2) = pos[u], pos[v]
        ax.plot([x1, x2], [y1, y2], color=LINEA, lw=1.8, zorder=2)
    for k, (x, y) in pos.items():
        ax.add_patch(Circle((x, y), 0.27, fc="white", ec=TINTA, lw=1.5, zorder=3))
        ax.text(x, y, f"${k}$", ha="center", va="center", fontsize=17, color=TINTA,
                zorder=4)
    guardar(fig, "relaciones-de-tolerancia-bloques.svg")


if __name__ == "__main__":
    bloques()
