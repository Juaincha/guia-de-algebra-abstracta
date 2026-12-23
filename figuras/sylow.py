"""Figuras de «Ecuación de clases y centro de un grupo», «Teorema de Cauchy»
y «Teoremas de Sylow»."""
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch

from estilo import (AZUL, GRIS, LINEA, MORADO, NARANJA, TINTA, TURQUESA,
                    VERDE, guardar, lienzo)
from relaciones_de_orden import diagrama, nodo


def clases_d4():
    fig, ax = lienzo(10.2, 3.3)
    clases = [
        ([r"$e$"], TURQUESA), ([r"$r^2$"], TURQUESA),
        ([r"$r$", r"$r^3$"], AZUL), ([r"$s$", r"$r^2s$"], VERDE),
        ([r"$rs$", r"$r^3s$"], NARANJA),
    ]
    x = 0.55
    y = 2.1
    bordes = []
    for elems, color in clases:
        w = 0.75 * len(elems) + 0.25
        nodo(ax, x + w / 2, y, r"$\ \ $".join(elems).replace("$$", ""), color, w)
        ax.text(x + w / 2, y - 0.62, f"${len(elems)}$", ha="center", va="center",
                fontsize=15, color=color if color != TURQUESA else "#2a9e9c")
        bordes.append((x, x + w))
        x += w + 0.35
    ax.text(5.1, 0.7, r"$8=1+1+2+2+2$", ha="center", va="center", fontsize=17,
            color=TINTA)
    x0, x1 = bordes[0][0], bordes[1][1]
    ax.plot([x0, x1], [2.75, 2.75], color="#2a9e9c", lw=2.2, solid_capstyle="round")
    ax.text((x0 + x1) / 2, 3.0, r"$Z(D_4)$", ha="center", va="center",
            fontsize=14, color="#2a9e9c")
    guardar(fig, "ecuacion-de-clases-d4.svg")


COLOR_Z3 = {0: TURQUESA, 1: AZUL, 2: NARANJA}


def collar(ax, cx, cy, tupla, R=0.42):
    ax.add_patch(Circle((cx, cy), R, fill=False, ec=GRIS, lw=1.6, zorder=1))
    for k, a in enumerate(tupla):
        ang = np.pi / 2 - 2 * np.pi * k / 3
        bx, by = cx + R * np.cos(ang), cy + R * np.sin(ang)
        ax.add_patch(Circle((bx, by), 0.17, fc=COLOR_Z3[a], ec=TINTA, lw=1, zorder=3))
        ax.text(bx, by, f"${a}$", ha="center", va="center", fontsize=11, color=TINTA,
                zorder=4)


def cauchy():
    fig, ax = lienzo(10.0, 4.4)
    for i, a in enumerate((0, 1, 2)):
        collar(ax, 1.0, 3.45 - 1.35 * i, (a, a, a))
    ax.plot([2.0, 2.0], [0.35, 4.1], color="#d6d6d6", lw=1.4)
    filas = [((0, 1, 2), 3.0), ((0, 2, 1), 1.25)]
    for t, y in filas:
        tt = t
        for j in range(3):
            x = 3.3 + 2.25 * j
            collar(ax, x, y, tt)
            ax.text(x, y - 0.78, "$(" + ",".join(f"[{v}]" for v in tt) + ")$",
                    ha="center", va="center", fontsize=11, color=TINTA)
            if j < 2:
                ax.add_patch(FancyArrowPatch((x + 0.68, y), (x + 1.57, y),
                                             arrowstyle="-|>", mutation_scale=14,
                                             color=LINEA, lw=1.5))
            tt = tt[1:] + tt[:1]
    guardar(fig, "cauchy-collares-z3.svg")


def subgrupos_a4():
    fig, ax = lienzo(11.2, 5.0)
    y = [0.75, 2.15, 3.25, 4.35]
    nodos = {"e": (5.6, y[0], r"$\{\mathrm{id}\}$", 0)}
    dobles = [r"$\langle(12)(34)\rangle$", r"$\langle(13)(24)\rangle$",
              r"$\langle(14)(23)\rangle$"]
    for i, t in enumerate(dobles):
        nodos[f"d{i}"] = (1.15 + 1.75 * i, y[1], t, 1)
    tres = [r"$\langle(123)\rangle$", r"$\langle(124)\rangle$", r"$\langle(134)\rangle$",
            r"$\langle(234)\rangle$"]
    for i, t in enumerate(tres):
        nodos[f"t{i}"] = (6.0 + 1.42 * i, y[2] - 0.55, t, 2)
    nodos["V"] = (2.9, y[2], r"$V$", 3)
    nodos["A"] = (5.6, y[3], r"$A_4$", 0)
    aristas = [("e", f"d{i}") for i in range(3)] + [(f"d{i}", "V") for i in range(3)]
    aristas += [("e", f"t{i}") for i in range(4)] + [(f"t{i}", "A") for i in range(4)]
    aristas += [("V", "A")]
    # anchos distintos: se dibujan a mano con nodo()
    for u, v in aristas:
        (x1, y1, _, _), (x2, y2, _, _) = nodos[u], nodos[v]
        ax.plot([x1, x2], [y1, y2], color=LINEA, lw=1.4, zorder=1)
    colores = [TURQUESA, AZUL, VERDE, NARANJA]
    for k, (x, yy, t, nivel) in nodos.items():
        w = 1.55 if k.startswith("d") else 1.25 if k.startswith("t") else 0.95
        nodo(ax, x, yy, t, colores[nivel], w)
    guardar(fig, "sylow-subgrupos-a4.svg")


if __name__ == "__main__":
    clases_d4()
    cauchy()
    subgrupos_a4()
