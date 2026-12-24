"""Figuras de la sección «Teoría de Módulos»."""
from matplotlib.patches import Circle, Polygon, Rectangle

from estilo import (AZUL, GRIS, LINEA, MORADO, NARANJA, TINTA, TURQUESA, VERDE,
                    guardar, lienzo)


def red_cociente_z5():
    fig, ax = lienzo(6.4, 6.4)
    u = 0.62
    o = (2.37, 2.37)
    xs, ys = range(-3, 6), range(-3, 6)

    def p(a, b):
        return (o[0] + u * a, o[1] + u * b)

    # Ejes
    ax.plot([p(-3.4, 0)[0], p(5.4, 0)[0]], [o[1], o[1]], color=LINEA, lw=0.9, zorder=1)
    ax.plot([o[0], o[0]], [p(0, -3.4)[1], p(0, 5.4)[1]], color=LINEA, lw=0.9, zorder=1)

    marco = Rectangle(p(-3.5, -3.5), 9 * u, 9 * u, transform=ax.transData)
    # Cuadrados de la red N, uno destacado
    for i in range(-2, 3):
        for j in range(-2, 3):
            base = (2 * i + j, -i + 2 * j)
            vs = [base, (base[0] + 2, base[1] - 1), (base[0] + 3, base[1] + 1),
                  (base[0] + 1, base[1] + 2)]
            pol = ax.add_patch(Polygon([p(*v) for v in vs], closed=True, fill=False,
                                       ec=NARANJA, lw=0.8, alpha=0.45, zorder=2))
            pol.set_clip_path(marco)
    vs = [(0, 0), (2, -1), (3, 1), (1, 2)]
    ax.add_patch(Polygon([p(*v) for v in vs], closed=True, fc=NARANJA, alpha=0.12,
                         ec=NARANJA, lw=2.0, zorder=2))

    colores = [NARANJA, TURQUESA, AZUL, VERDE, MORADO]
    for a in xs:
        for b in ys:
            if abs(a - 1) > 4 or abs(b - 1) > 4 or min(a, b) < -3 or max(a, b) > 5:
                continue
            k = (a + 2 * b) % 5
            r = 0.13 if k == 0 else 0.10
            ax.add_patch(Circle(p(a, b), r, fc=colores[k], ec="none", zorder=4))

    ax.text(*p(2, -1.55), r"$(2,-1)$", ha="center", va="top", fontsize=12, color=TINTA)
    ax.text(*p(0.75, 2.35), r"$(1,2)$", ha="center", va="bottom", fontsize=12, color=TINTA)
    ax.text(*p(-0.25, -0.3), r"$0$", ha="right", va="top", fontsize=12, color=TINTA)
    guardar(fig, "modulos-red-cociente-z5.svg")


if __name__ == "__main__":
    red_cociente_z5()
