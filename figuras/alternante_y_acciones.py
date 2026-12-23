"""Figuras de «Signo de una permutación y grupo alternante», «Acciones de
grupo y teorema órbita-estabilizador» y «Segundo y tercer teoremas de
isomorfía»."""
from itertools import permutations

import numpy as np
from matplotlib.patches import Circle, Polygon

from estilo import (AZUL, NARANJA, TINTA, TURQUESA,
                    guardar, lienzo)
from relaciones_de_orden import diagrama


def ciclos(p):
    """Notación de ciclos de una permutación de {1,2,3} dada como tupla."""
    n, vistos, partes = len(p), set(), []
    for i in range(1, n + 1):
        if i in vistos or p[i - 1] == i:
            vistos.add(i)
            continue
        c, j = [], i
        while j not in vistos:
            vistos.add(j)
            c.append(str(j))
            j = p[j - 1]
        partes.append("(" + "".join(c) + ")")
    return "".join(partes) or r"\mathrm{id}"


def cruces_s3():
    perms = sorted(permutations((1, 2, 3)),
                   key=lambda p: (sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3)) % 2,
                                  ciclos(p)))
    fig, ax = lienzo(10.4, 3.9)
    for k, p in enumerate(perms):
        inv = sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
        color = AZUL if inv % 2 == 0 else NARANJA
        x0 = 0.55 + 1.62 * k
        xs = [x0 + 0.45 * i for i in range(3)]
        ya, yb = 3.1, 1.55
        for i in range(3):
            ax.plot([xs[i], xs[p[i] - 1]], [ya - 0.2, yb + 0.2], color=color, lw=2.4,
                    solid_capstyle="round")
            ax.text(xs[i], ya + 0.05, f"${i + 1}$", ha="center", va="center", fontsize=14, color=TINTA)
            ax.text(xs[i], yb - 0.25, f"${i + 1}$", ha="center", va="center", fontsize=14, color=TINTA)
        cx = xs[1]
        ax.text(cx, 0.95, f"${ciclos(p)}$", ha="center", va="center", fontsize=15, color=TINTA)
        ax.text(cx, 0.5, f"${inv}$ cruce" + ("s" if inv != 1 else ""), ha="center",
                va="center", fontsize=12, color=color)
    guardar(fig, "signo-cruces-s3.svg")


def cuadrado():
    fig, ax = lienzo(5.0, 5.0)
    c, L = 2.5, 1.5
    v = [(c, c + L), (c - L, c), (c, c - L), (c + L, c)]  # A arriba, antihorario
    ax.add_patch(Polygon(v, closed=True, fc="#eeeeee", ec=TINTA, lw=2, zorder=1))
    ax.plot([c, c], [c - L - 0.6, c + L + 0.6], color=GRIS_EJE, lw=1.6, ls=(0, (5, 4)), zorder=2)
    for i, (x, y) in enumerate(v):
        ax.add_patch(Circle((x, y), 0.13, fc=TURQUESA, ec=TINTA, lw=1, zorder=4))
        etq = "ABCD"[i]
        dx, dy = (x - c) * 0.27, (y - c) * 0.27
        if etq in "AC":
            dx, dy = 0.38, (y - c) * 0.16
        ax.text(x + dx, y + dy, f"${etq}$", ha="center", va="center", fontsize=19, color=TINTA)
    for i in range(4):
        (x1, y1), (x2, y2) = v[i], v[(i + 1) % 4]
        ax.add_patch(Circle(((x1 + x2) / 2, (y1 + y2) / 2), 0.11, fc=NARANJA, ec=TINTA,
                            lw=1, zorder=4))
    ax.text(c - 0.38, c - L - 0.45, "$s_A$", ha="center", va="center", fontsize=16, color=TINTA)
    guardar(fig, "acciones-orbitas-cuadrado.svg")


GRIS_EJE = "#6b6b6b"


def diamante():
    fig, ax = lienzo(8.6, 5.3)
    y = [1.6, 2.85, 4.1]
    casos = [
        (2.3, (r"$HN$", r"$H$", r"$N$", r"$H \cap N$"),
         r"$HN/N \;\cong\; H/(H \cap N)$"),
        (6.3, (r"$2\mathbb{Z}$", r"$4\mathbb{Z}$", r"$6\mathbb{Z}$", r"$12\mathbb{Z}$"),
         r"$2\mathbb{Z}/6\mathbb{Z} \;\cong\; 4\mathbb{Z}/12\mathbb{Z}$"),
    ]
    for cx, (arriba, izq, der, abajo), pie in casos:
        nodos = {
            "a": (cx, y[2], arriba, 3),
            "i": (cx - 1.2, y[1], izq, 1),
            "d": (cx + 1.2, y[1], der, 2),
            "b": (cx, y[0], abajo, 0),
        }
        for u, v in (("d", "a"), ("b", "i")):
            (x1, y1, _, _), (x2, y2, _, _) = nodos[u], nodos[v]
            ax.plot([x1, x2], [y1, y2], color=NARANJA, lw=4.2, solid_capstyle="round",
                    zorder=0.5)
        diagrama(ax, nodos, [("b", "d"), ("i", "a")], 1.15)
        ax.text(cx, 0.72, pie, ha="center", va="center", fontsize=15, color=TINTA)
    guardar(fig, "isomorfia-diamante.svg")


if __name__ == "__main__":
    cruces_s3()
    cuadrado()
    diamante()
