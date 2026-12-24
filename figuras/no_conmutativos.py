"""Figuras de la sección «Anillos no Conmutativos»."""
import math

from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

from estilo import AZUL, GRIS, LINEA, NARANJA, TINTA, TURQUESA, guardar, lienzo


def ciclo_cuaterniones():
    fig, ax = lienzo(4.6, 4.4)
    c = (2.3, 2.15)
    R = 1.25
    angs = [90, 330, 210]
    nombres = [r"$i$", r"$j$", r"$k$"]
    pts = [(c[0] + R * math.cos(math.radians(a)), c[1] + R * math.sin(math.radians(a))) for a in angs]
    for t in range(3):
        a0 = angs[t] - 22
        a1 = angs[(t + 1) % 3] + 22 - (360 if angs[(t + 1) % 3] + 22 > a0 else 0)
        p = (c[0] + R * math.cos(math.radians(a0)), c[1] + R * math.sin(math.radians(a0)))
        q = (c[0] + R * math.cos(math.radians(a1)), c[1] + R * math.sin(math.radians(a1)))
        ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=16, color=AZUL, lw=2.0,
                                     connectionstyle="arc3,rad=-0.55", zorder=2))
    for p, n in zip(pts, nombres):
        ax.add_patch(Circle(p, 0.3, fc="white", ec=LINEA, lw=1.3, zorder=4))
        ax.text(p[0], p[1], n, fontsize=20, color=TINTA, ha="center", va="center", zorder=5)
    guardar(fig, "no-conmutativos-ciclo-cuaterniones.svg")


def unidades_matriciales():
    fig, ax = lienzo(6.85, 2.9)
    l = 0.52

    def grilla(x0, y0, fila, col, color):
        for f in range(3):
            for k in range(3):
                marcada = (f, k) == (fila, col)
                ax.add_patch(Rectangle((x0 + k * l, y0 + (2 - f) * l), l, l,
                                       fc=color if marcada else "white", ec=GRIS, lw=1.1, zorder=2))
                ax.text(x0 + k * l + l / 2, y0 + (2 - f) * l + l / 2, "1" if marcada else "0",
                        fontsize=14, color=TINTA if marcada else GRIS, ha="center", va="center", zorder=3)

    y0 = 0.6
    grilla(0.45, y0, 0, 1, TURQUESA)
    ax.text(1.23, y0 - 0.25, r"$E_{12}$", fontsize=15, color=TINTA, ha="center", va="top")
    ax.text(2.25, y0 + 1.5 * l, r"$\cdot$", fontsize=26, color=TINTA, ha="center", va="center")
    grilla(2.6, y0, 1, 2, NARANJA)
    ax.text(3.38, y0 - 0.25, r"$E_{23}$", fontsize=15, color=TINTA, ha="center", va="top")
    ax.text(4.5, y0 + 1.5 * l, r"$=$", fontsize=22, color=TINTA, ha="center", va="center")
    grilla(4.85, y0, 0, 2, AZUL)
    ax.text(5.63, y0 - 0.25, r"$E_{13}$", fontsize=15, color=TINTA, ha="center", va="top")
    guardar(fig, "no-conmutativos-unidades-matriciales.svg")


if __name__ == "__main__":
    ciclo_cuaterniones()
    unidades_matriciales()
