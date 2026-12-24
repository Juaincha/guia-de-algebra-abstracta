"""Figuras agregadas en la revisión de «Teoría de Cuerpos»."""
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon

from estilo import (AZUL, GRIS, LINEA, NARANJA, TINTA, TURQUESA, VERDE,
                    guardar, lienzo)


def base_de_productos():
    fig, ax = lienzo(4.6, 4.0)
    celda = 1.1
    x0, y0 = 0.65, 3.6  # esquina superior izquierda de la tabla
    filas = [r"$1$", r"$\sqrt{2}$"]
    columnas = [r"$1$", r"$\sqrt{3}$"]
    productos = [[r"$1$", r"$\sqrt{3}$"], [r"$\sqrt{2}$", r"$\sqrt{6}$"]]
    ax.text(x0 + celda / 2, y0 - celda / 2, r"$\times$", ha="center", va="center",
            fontsize=20, color=TINTA)
    for j, t in enumerate(columnas):
        ax.add_patch(FancyBboxPatch((x0 + celda * (j + 1) + 0.08, y0 - celda + 0.08),
                                    celda - 0.16, celda - 0.16,
                                    boxstyle="round,pad=0,rounding_size=0.08",
                                    fc=NARANJA, alpha=0.25, ec="none"))
        ax.text(x0 + celda * (j + 1.5), y0 - celda / 2, t, ha="center", va="center",
                fontsize=20, color=TINTA)
    for i, t in enumerate(filas):
        ax.add_patch(FancyBboxPatch((x0 + 0.08, y0 - celda * (i + 2) + 0.08),
                                    celda - 0.16, celda - 0.16,
                                    boxstyle="round,pad=0,rounding_size=0.08",
                                    fc=AZUL, alpha=0.25, ec="none"))
        ax.text(x0 + celda / 2, y0 - celda * (i + 1.5), t, ha="center", va="center",
                fontsize=20, color=TINTA)
    for i in range(2):
        for j in range(2):
            ax.add_patch(FancyBboxPatch((x0 + celda * (j + 1) + 0.08,
                                         y0 - celda * (i + 2) + 0.08),
                                        celda - 0.16, celda - 0.16,
                                        boxstyle="round,pad=0,rounding_size=0.08",
                                        fc=TURQUESA, alpha=0.3, ec="none"))
            ax.text(x0 + celda * (j + 1.5), y0 - celda * (i + 1.5), productos[i][j],
                    ha="center", va="center", fontsize=20, color=TINTA)
    total = 3 * celda
    ax.plot([x0, x0 + total], [y0 - celda, y0 - celda], color=LINEA, lw=1.5)
    ax.plot([x0 + celda, x0 + celda], [y0, y0 - total], color=LINEA, lw=1.5)
    guardar(fig, "cuerpos-torre-base-de-productos.svg")


def division_con_paralelas():
    a, b = 3.0, 2.0
    fig, ax = lienzo(4.2, 4.6)
    u = 1.0
    o = (0.95, 0.8)

    def p(x, y):
        return (o[0] + u * x, o[1] + u * y)

    ax.annotate("", xy=p(2.9, 0), xytext=p(-0.4, 0),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.1))
    ax.annotate("", xy=p(0, 3.6), xytext=p(0, -0.4),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.1))
    # triángulos semejantes
    ax.add_patch(Polygon([p(0, 0), p(1, 0), p(0, b)], closed=True, fc=AZUL,
                         alpha=0.22, ec="none"))
    ax.add_patch(Polygon([p(0, 0), p(a / b, 0), p(0, a)], closed=True, fc=NARANJA,
                         alpha=0.10, ec="none"))
    # recta por (1,0) y (0,b), y su paralela por (0,a)
    ax.plot([p(1.25, 0)[0], p(-0.15, 0)[0]], [p(1.25, -0.5)[1], p(-0.15, b + 0.3)[1]],
            color=AZUL, lw=2.0)
    xs = [a / b + 0.25, -0.15]
    ax.plot([p(x, 0)[0] for x in xs], [p(0, a - b * x)[1] for x in xs], color=NARANJA,
            lw=2.0)
    for (x, y), t, col, d in [((1, 0), r"$1$", AZUL, (0.0, -0.3)),
                              ((a / b, 0), r"$a/b$", NARANJA, (0.42, 0.22)),
                              ((0, b), r"$b$", AZUL, (-0.3, 0.0)),
                              ((0, a), r"$a$", NARANJA, (-0.3, 0.0)),
                              ((0, 0), r"$0$", TINTA, (-0.25, -0.25))]:
        ax.add_patch(Circle(p(x, y), 0.06, fc=col, ec="none", zorder=5))
        ax.text(p(x, y)[0] + d[0], p(x, y)[1] + d[1], t, ha="center", va="center",
                fontsize=16, color=col)
    guardar(fig, "cuerpos-division-con-paralelas.svg")


if __name__ == "__main__":
    base_de_productos()
    division_con_paralelas()
