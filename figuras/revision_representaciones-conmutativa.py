"""Figuras agregadas en la revisión de «Teoría de Representaciones» y «Álgebra Conmutativa»."""
import numpy as np
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle

from estilo import (AZUL, GRIS, GRIS_SUAVE, LINEA, MORADO, NARANJA, TINTA, TURQUESA, VERDE,
                    guardar, lienzo)


def maschke_promedio():
    fig, ax = lienzo(5.0, 5.0)
    o = (2.5, 2.5)
    L = 2.0
    # ejes como complementos malos
    ax.plot([o[0], o[0]], [o[1] - L, o[1] + L], color=GRIS, lw=2.4, ls=(0, (5, 4)), zorder=2)
    ax.plot([o[0] - L, o[0] + L], [o[1], o[1]], color=GRIS, lw=2.4, ls=(0, (5, 4)), zorder=2)
    # W = recta de (1,1)
    d = 1.15
    ax.plot([o[0] - d, o[0] + d], [o[1] - d, o[1] + d], color=TURQUESA, lw=3.2, zorder=3)
    ax.text(o[0] + d + 0.12, o[1] + d, r"$W$", fontsize=16, color=TINTA, ha="left", va="center")
    # complemento bueno = recta de (1,-1)
    ax.plot([o[0] - d, o[0] + d], [o[1] + d, o[1] - d], color=NARANJA, lw=3.2, zorder=3)
    ax.text(o[0] + d + 0.12, o[1] - d, r"$W'$", fontsize=16, color=TINTA, ha="left", va="center")
    # vectores (1,1) y (1,-1)
    u = 0.9
    for (dx, dy), c in [((u, u), TURQUESA), ((u, -u), NARANJA)]:
        ax.add_patch(FancyArrowPatch(o, (o[0] + dx, o[1] + dy), arrowstyle="-|>",
                                     mutation_scale=16, color=TINTA, lw=1.6, zorder=5))
    ax.text(o[0] + u - 0.32, o[1] + u + 0.3, r"$(1,1)$", fontsize=12, color=TINTA,
            ha="center", va="center")
    ax.text(o[0] + u + 0.42, o[1] - u + 0.3, r"$(1,{-1})$", fontsize=12, color=TINTA,
            ha="center", va="center")
    # flecha del intercambio: eje vertical -> eje horizontal
    ax.add_patch(FancyArrowPatch((o[0] - 0.1, o[1] + 1.85), (o[0] - 1.85, o[1] + 0.1),
                                 connectionstyle="arc3,rad=0.41", arrowstyle="<|-|>",
                                 mutation_scale=15, color=MORADO, lw=1.8, zorder=4))
    ax.text(o[0] - 1.62, o[1] + 1.62, r"$\rho(1)$", fontsize=14, color=MORADO,
            ha="center", va="center")
    guardar(fig, "representaciones-maschke-promedio.svg")


def ganchos_s4():
    particiones = [[4], [3, 1], [2, 2], [2, 1, 1], [1, 1, 1, 1]]
    colores = [TURQUESA, AZUL, NARANJA, AZUL, TURQUESA]
    l = 0.46
    fig, ax = lienzo(10.4, 3.3)
    top = 2.75
    x = 0.45
    for part, color in zip(particiones, colores):
        filas = len(part)

        def gancho(i, j):
            brazo = part[i] - j - 1
            pierna = sum(1 for k in range(i + 1, filas) if part[k] > j)
            return brazo + pierna + 1

        prod = 1
        for i, fila in enumerate(part):
            for j in range(fila):
                h = gancho(i, j)
                prod *= h
                ax.add_patch(Rectangle((x + j * l, top - (i + 1) * l), l, l, fc=color,
                                       alpha=0.35, ec=LINEA, lw=1.2))
                ax.text(x + (j + 0.5) * l, top - (i + 0.5) * l, f"${h}$", ha="center",
                        va="center", fontsize=14, color=TINTA)
        ancho = part[0] * l
        ax.text(x + ancho / 2, 0.42, rf"$\frac{{24}}{{{prod}}}={24 // prod}$", ha="center",
                va="center", fontsize=19, color=TINTA)
        x += max(ancho, 1.3) + 0.75
    guardar(fig, "representaciones-ganchos-s4.svg")


def plano_y_recta():
    fig, ax = lienzo(5.8, 4.8)
    o = np.array([3.0, 2.45])
    ex = np.array([-0.78, -0.5])  # eje x, hacia el lector
    ey = np.array([1.0, 0.32])
    ez = np.array([0.0, 1.0])

    def p(x, y, z):
        return o + x * ex + y * ey + z * ez

    a, b = 1.35, 1.25
    esquinas = [p(0, -a, -b), p(0, a, -b), p(0, a, b), p(0, -a, b)]
    ax.add_patch(Polygon(esquinas, closed=True, fc=AZUL, alpha=0.2, ec=AZUL, lw=1.6, zorder=2))
    for q1, q2 in [(p(0, -a, 0), p(0, a, 0)), (p(0, 0, -b), p(0, 0, b))]:
        ax.plot([q1[0], q2[0]], [q1[1], q2[1]], color=GRIS, lw=0.9, zorder=3)
    ax.text(*(p(0, a, 0) + np.array([0.14, 0.0])), r"$y$", fontsize=13, color=GRIS_SUAVE,
            va="center")
    ax.text(*(p(0, 0, b) + np.array([0.0, 0.16])), r"$z$", fontsize=13,
            color=GRIS_SUAVE, ha="center")
    # eje x: detrás del plano, punteado; delante, lleno
    q1 = p(-1.7, 0, 0)
    ax.plot([q1[0], o[0]], [q1[1], o[1]], color=NARANJA, lw=2.6, ls=(0, (2, 2)), zorder=1)
    q2 = p(2.35, 0, 0)
    ax.plot([o[0], q2[0]], [o[1], q2[1]], color=NARANJA, lw=3.2, zorder=4)
    ax.text(*(q2 + np.array([-0.05, -0.25])), r"$x$", fontsize=13, color=GRIS_SUAVE,
            ha="center")
    ax.plot([o[0]], [o[1]], "o", ms=6, color=TINTA, zorder=5)
    ax.text(*(p(0, a, b) + np.array([0.08, 0.08])), r"$V(x)$", fontsize=15, color=TINTA,
            ha="left")
    ax.text(*(p(2.0, 0, 0) + np.array([-0.15, 0.32])), r"$V(y,z)$", fontsize=15,
            color=TINTA, ha="right")
    guardar(fig, "conmutativa-plano-y-recta.svg")


if __name__ == "__main__":
    plano_y_recta()
    maschke_promedio()
    ganchos_s4()
