"""Figuras de la sección «Teoría de Módulos»."""
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle

from estilo import (AZUL, GRIS, LINEA, MORADO, NARANJA, ROJO, TINTA, TURQUESA, VERDE,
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


def red_cociente_z2_z3():
    fig, ax = lienzo(6.0, 5.4)
    u = 0.58
    o = (1.6, 1.45)

    def p(a, b):
        return (o[0] + u * a, o[1] + u * b)

    ax.plot([p(-2.5, 0)[0], p(6.6, 0)[0]], [o[1], o[1]], color=LINEA, lw=0.9, zorder=1)
    ax.plot([o[0], o[0]], [p(0, -2.3)[1], p(0, 6.4)[1]], color=LINEA, lw=0.9, zorder=1)
    for i in range(-1, 3):
        for j in range(-1, 2):
            esq = p(2 * i, 3 * j)
            dentro = (i, j) == (0, 0)
            ax.add_patch(Rectangle(esq, 2 * u, 3 * u, fill=dentro, fc=NARANJA,
                                   alpha=0.12 if dentro else 0.45, ec=NARANJA,
                                   lw=2.0 if dentro else 0.8, zorder=2))
    colores = [NARANJA, TURQUESA, AZUL, VERDE, MORADO, ROJO]
    for a in range(-2, 7):
        for b in range(-2, 7):
            k = (a % 2) * 3 + (b % 3)
            r = 0.12 if k == 0 else 0.095
            ax.add_patch(Circle(p(a, b), r, fc=colores[k], ec="none", zorder=4))
    ax.text(*p(2, -0.35), r"$(2,0)$", ha="center", va="top", fontsize=12, color=TINTA)
    ax.text(*p(-0.2, 3.3), r"$(0,3)$", ha="right", va="bottom", fontsize=12, color=TINTA,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"), zorder=6)
    ax.text(*p(-0.2, -0.3), r"$0$", ha="right", va="top", fontsize=12, color=TINTA)
    guardar(fig, "modulos-cociente-z2-z3.svg")


def cadenas_jordan():
    fig, ax = lienzo(8.0, 5.2)
    tam = [3, 2, 2, 1]
    x0, dx = 2.95, 1.15
    y0, dy = 1.75, 1.05
    colores = [AZUL, VERDE, VERDE, NARANJA]
    for j, (e, col) in enumerate(zip(tam, colores)):
        x = x0 + j * dx
        ax.text(x, 0.65, r"$0$", ha="center", va="center", fontsize=14, color=GRIS)
        for k in range(e):
            y = y0 + k * dy
            ax.add_patch(Circle((x, y), 0.17, fc=col, ec="none", alpha=0.9, zorder=3))
            destino = (x, y - dy) if k > 0 else (x, 0.65)
            ax.add_patch(FancyArrowPatch((x, y), destino, arrowstyle="-|>", mutation_scale=12,
                                         color=LINEA, lw=1.1, shrinkA=9,
                                         shrinkB=9 if k > 0 else 7, zorder=2))
        ax.text(x, y0 + 3 * dy + 0.05, rf"$J_{e}(\lambda)$", ha="center", va="center",
                fontsize=13, color=TINTA)
    filas = [r"$r_1=4$", r"$r_2-r_1=3$", r"$r_3-r_2=1$"]
    for k, t in enumerate(filas):
        ax.text(x0 - 0.75, y0 + k * dy, t, ha="right", va="center", fontsize=14, color=TINTA)
    ax.text(x0 + 3 * dx + 0.4, y0 + 0.5 * dy, r"$A-\lambda I$", ha="left", va="center",
            fontsize=13, color=LINEA)
    guardar(fig, "modulos-cadenas-jordan.svg")


if __name__ == "__main__":
    red_cociente_z5()
    red_cociente_z2_z3()
    cadenas_jordan()
