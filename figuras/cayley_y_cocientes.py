"""Figuras de «Teorema de Cayley», «Subgrupos normales y grupos cociente»,
«Primer teorema de isomorfía» y «Producto directo de grupos»."""
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch

from estilo import (AZUL, COLORES_CLASES, GRIS, LINEA, NARANJA, TINTA,
                    TURQUESA, VERDE, guardar, lienzo, tabla)


def cayley_z4():
    n = 4
    fig, ax = lienzo(10.0, 3.6)
    ciclos = [r"$\mathrm{id}$", r"$([0]\,[1]\,[2]\,[3])$", r"$([0]\,[2])([1]\,[3])$",
              r"$([0]\,[3]\,[2]\,[1])$"]
    for a in range(n):
        cx, cy, R, rn = 1.3 + 2.45 * a, 2.05, 0.82, 0.25

        def pos(k):
            t = np.pi / 2 - 2 * np.pi * k / n
            return cx + R * np.cos(t), cy + R * np.sin(t)

        color = COLORES_CLASES[a]
        for k in range(n):
            j = (k + a) % n
            if a == 0:
                x, y = pos(k)
                ax.add_patch(FancyArrowPatch((x + 0.18, y + 0.2), (x - 0.18, y + 0.2),
                                             connectionstyle="arc3,rad=1.6",
                                             arrowstyle="-|>", mutation_scale=11,
                                             color=color, lw=1.6, zorder=2))
            else:
                rad = 0.25 if a == 2 else 0.12
                ax.add_patch(FancyArrowPatch(pos(k), pos(j), arrowstyle="-|>",
                                             mutation_scale=14, color=color, lw=2,
                                             zorder=2, shrinkA=13, shrinkB=13,
                                             connectionstyle=f"arc3,rad={rad}"))
        for k in range(n):
            x, y = pos(k)
            ax.add_patch(Circle((x, y), rn, fc="white", ec=GRIS, lw=1.6, zorder=3))
            ax.text(x, y, f"$[{k}]$", ha="center", va="center", fontsize=12,
                    color=TINTA, zorder=4)
        ax.text(cx, 0.78, rf"$L_{{[{a}]}}$", ha="center", va="center", fontsize=17, color=TINTA)
        ax.text(cx, 0.36, ciclos[a], ha="center", va="center", fontsize=12, color=TINTA)
    guardar(fig, "cayley-permutaciones-z4.svg")


def cociente_d3():
    et = ["$e$", "$r$", "$r^2$", "$s$", "$rs$", "$r^2s$"]
    # índices: 0 e, 1 r, 2 r2, 3 s, 4 rs, 5 r2s ; producto en D3
    def mult(i, j):
        # elemento = r^a s^b
        a1, b1 = (i % 3, i // 3)
        a2, b2 = (j % 3, j // 3)
        # r^a1 s^b1 r^a2 s^b2 = r^(a1 + (-1)^b1 a2) s^(b1+b2)
        a = (a1 + (a2 if b1 == 0 else -a2)) % 3
        b = (b1 + b2) % 2
        return a + 3 * b
    # rs y r^2s: en la notación de la portada, rs = r^1 s^1
    entradas = [[mult(i, j) for j in range(6)] for i in range(6)]
    colores = [AZUL] * 3 + [NARANJA] * 3
    celda = 0.8
    lado = celda * 7
    fig, ax = lienzo(lado + 0.5, lado + 0.5)
    tabla(ax, 0.25, lado + 0.25, celda, et, entradas, colores, r"$\circ$", tam=16)
    x0, y0 = 0.25 + celda, lado + 0.25 - celda
    ax.plot([x0 + 3 * celda, x0 + 3 * celda], [y0, y0 - 6 * celda], color=LINEA, lw=1.5, ls=(0, (4, 3)))
    ax.plot([x0, x0 + 6 * celda], [y0 - 3 * celda, y0 - 3 * celda], color=LINEA, lw=1.5, ls=(0, (4, 3)))
    guardar(fig, "cociente-tabla-d3-por-bloques.svg")
    return entradas


def recta_y_circunferencia():
    fig, ax = lienzo(10.0, 4.4)
    # recta
    y0 = 2.2
    x_de = lambda t: 0.6 + 1.55 * t
    ax.plot([0.4, 5.6], [y0, y0], color=LINEA, lw=1.5)
    for t in range(4):
        ax.plot([x_de(t)] * 2, [y0 - 0.08, y0 + 0.08], color=LINEA, lw=1.2)
    puntos = [(0, TURQUESA), (1, TURQUESA), (2, TURQUESA), (3, TURQUESA),
              (0.25, NARANJA), (1.25, NARANJA), (2.25, NARANJA)]
    for t, c in puntos:
        ax.add_patch(Circle((x_de(t), y0), 0.11, fc=c, ec=TINTA, lw=1, zorder=3))
    for t in range(4):
        ax.text(x_de(t), y0 - 0.42, f"${t}$", ha="center", va="center", fontsize=15, color=TINTA)
    for t, etq in ((0.25, r"$\frac{1}{4}$"), (1.25, r"$\frac{5}{4}$"), (2.25, r"$\frac{9}{4}$")):
        ax.text(x_de(t), y0 + 0.45, etq, ha="center", va="center", fontsize=14, color=TINTA)
    ax.text(3.0, 0.55, r"$\mathbb{R}$", ha="center", va="center", fontsize=19, color=TINTA)
    # circunferencia
    cx, cy, R = 8.1, 2.3, 1.35
    ax.add_patch(Circle((cx, cy), R, fill=False, ec=LINEA, lw=1.6))
    ax.plot([cx - R - 0.3, cx + R + 0.3], [cy, cy], color=GRIS, lw=0.8)
    ax.plot([cx, cx], [cy - R - 0.3, cy + R + 0.3], color=GRIS, lw=0.8)
    ax.add_patch(Circle((cx + R, cy), 0.13, fc=TURQUESA, ec=TINTA, lw=1, zorder=3))
    ax.add_patch(Circle((cx, cy + R), 0.13, fc=NARANJA, ec=TINTA, lw=1, zorder=3))
    ax.text(cx + R + 0.35, cy - 0.3, "$1$", ha="center", va="center", fontsize=15, color=TINTA)
    ax.text(cx + 0.3, cy + R + 0.3, "$i$", ha="center", va="center", fontsize=15, color=TINTA)
    ax.text(cx, 0.55, r"$S^1$", ha="center", va="center", fontsize=19, color=TINTA)
    ax.add_patch(FancyArrowPatch((5.8, 2.75), (6.45, 2.75), arrowstyle="-|>",
                                 mutation_scale=18, color=LINEA, lw=1.8))
    ax.text(6.12, 3.2, r"$\varphi$", ha="center", va="center", fontsize=18, color=TINTA)
    guardar(fig, "primer-teorema-recta-y-circunferencia.svg")


def z2_por_z3():
    fig, ax = lienzo(6.2, 5.6)
    cx, cy, R, rn = 3.1, 2.95, 1.95, 0.55
    recorrido = [((k % 2), (k % 3)) for k in range(6)]

    def pos(k):
        t = np.pi / 2 - 2 * np.pi * k / 6
        return cx + R * np.cos(t), cy + R * np.sin(t)

    for k in range(6):
        ax.add_patch(FancyArrowPatch(pos(k), pos((k + 1) % 6), arrowstyle="-|>",
                                     mutation_scale=16, color=NARANJA, lw=2.2, zorder=1,
                                     shrinkA=44, shrinkB=44,
                                     connectionstyle="arc3,rad=-0.2"))
    for k, (a, b) in enumerate(recorrido):
        x, y = pos(k)
        ax.add_patch(Circle((x, y), rn, fc="white", ec="none", zorder=2))
        ax.add_patch(Circle((x, y), rn, fc=COLORES_CLASES[k], alpha=0.3, ec="none", zorder=3))
        ax.add_patch(Circle((x, y), rn, fill=False, ec=COLORES_CLASES[k], lw=2, zorder=4))
        ax.text(x, y, f"$([{a}],[{b}])$", ha="center", va="center", fontsize=13,
                color=TINTA, zorder=5)
    ax.text(cx, cy, r"$+([1],[1])$", ha="center", va="center", fontsize=16, color=NARANJA)
    guardar(fig, "producto-directo-z2-por-z3.svg")


if __name__ == "__main__":
    cayley_z4()
    print(cociente_d3())
    recta_y_circunferencia()
    z2_por_z3()
