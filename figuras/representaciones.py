"""Figuras de la sección «Teoría de Representaciones»."""
import math

from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle

from estilo import (AZUL, GRIS, LINEA, NARANJA, ROJO, TINTA, TURQUESA, VERDE,
                    guardar, lienzo)


def triangulo():
    fig, ax = lienzo(5.0, 4.4)
    c = (2.5, 2.15)
    R = 1.45
    vs = [(c[0] + R * math.cos(2 * math.pi * k / 3), c[1] + R * math.sin(2 * math.pi * k / 3))
          for k in range(3)]
    ax.add_patch(Polygon(vs, closed=True, fc=TURQUESA, alpha=0.25, ec="none", zorder=2))
    ax.add_patch(Polygon(vs, closed=True, fill=False, ec=TINTA, lw=1.8, zorder=2))
    # Ejes
    ax.annotate("", xy=(4.75, c[1]), xytext=(0.3, c[1]),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.0))
    ax.annotate("", xy=(c[0], 4.15), xytext=(c[0], 0.25),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.0))
    # Eje de la reflexión s
    ax.plot([0.45, 4.55], [c[1], c[1]], color=NARANJA, lw=2.2, ls=(0, (4, 3)), zorder=3)
    ax.text(0.55, c[1] + 0.12, r"$s$", fontsize=15, color=NARANJA, va="bottom")
    # Rotación r
    ax.add_patch(FancyArrowPatch((c[0] + 0.62, c[1] + 0.12), (c[0] - 0.36, c[1] + 0.52),
                                 connectionstyle="arc3,rad=0.55", arrowstyle="-|>",
                                 mutation_scale=16, color=AZUL, lw=2.0, zorder=4))
    ax.text(c[0] + 0.25, c[1] + 0.78, r"$r$", fontsize=15, color=AZUL, ha="center")
    nombres = ["1", "2", "3"]
    for (x, y), n, k in zip(vs, nombres, range(3)):
        dx, dy = math.cos(2 * math.pi * k / 3), math.sin(2 * math.pi * k / 3)
        desp = (0.12, 0.28) if k == 0 else (0.25 * dx, 0.25 * dy)
        ax.text(x + desp[0], y + desp[1], n, fontsize=14, color=TINTA,
                ha="center", va="center")
    guardar(fig, "representaciones-triangulo.svg")


def tabla_s3():
    filas = ["trivial", "signo", "triángulo"]
    cols = [r"$e$", r"$(1\,2)$", r"$(1\,2\,3)$"]
    valores = [[1, 1, 1], [1, -1, 1], [2, 0, -1]]
    fig, ax = lienzo(6.0, 3.0)
    x0, y0, an, al, cab = 2.1, 2.55, 1.15, 0.55, 1.6
    for j, col in enumerate(cols):
        ax.text(x0 + an * (j + 0.5), y0 - al / 2, col, ha="center", va="center",
                fontsize=14, color=TINTA)
    for i, (f, fila) in enumerate(zip(filas, valores)):
        y = y0 - al * (i + 1.5)
        ax.text(x0 - 0.15, y, f, ha="right", va="center", fontsize=14, color=TINTA)
        for j, v in enumerate(fila):
            color = VERDE if v > 0 else (ROJO if v < 0 else GRIS)
            ax.add_patch(Rectangle((x0 + an * j + 0.04, y0 - al * (i + 2) + 0.04),
                                   an - 0.08, al - 0.08, fc=color,
                                   alpha=0.18 + 0.12 * abs(v), ec="none"))
            ax.text(x0 + an * (j + 0.5), y, f"${v}$", ha="center", va="center",
                    fontsize=15, color=TINTA)
    ax.plot([x0 - cab, x0 + 3 * an], [y0 - al, y0 - al], color=LINEA, lw=1.5)
    ax.plot([x0, x0], [y0, y0 - 4 * al], color=LINEA, lw=1.5)
    guardar(fig, "representaciones-tabla-s3.svg")


if __name__ == "__main__":
    triangulo()
    tabla_s3()
