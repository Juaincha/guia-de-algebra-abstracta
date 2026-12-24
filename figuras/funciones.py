"""Figuras de «Funciones» y «Conjuntos numerables»."""
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch

from estilo import AZUL, GRIS, LINEA, NARANJA, ROJO, TINTA, VERDE, guardar, lienzo


def _diagrama(ax, cx, flechas, n_izq, n_der, titulo, color_titulo):
    xl, xr = cx - 0.75, cx + 0.75
    ys_l = [2.9 - i * 0.75 for i in range(n_izq)]
    ys_r = [2.9 - i * 0.75 for i in range(n_der)]
    for x, ys in [(xl, ys_l), (xr, ys_r)]:
        h = 0.75 * (len(ys) - 1) + 1.0
        ax.add_patch(Ellipse((x, (ys[0] + ys[-1]) / 2), 0.9, h, fc="none", ec=GRIS, lw=1.3))
        for y in ys:
            ax.add_patch(Circle((x, y), 0.08, fc=TINTA, ec="none", zorder=4))
    for i, j, col in flechas:
        ax.add_patch(FancyArrowPatch((xl, ys_l[i]), (xr, ys_r[j]), arrowstyle="-|>",
                                     mutation_scale=11, color=col, lw=1.4, shrinkA=6,
                                     shrinkB=6, zorder=3))
    ax.text(cx, 0.35, titulo, ha="center", va="center", fontsize=13, color=color_titulo)


def funciones():
    fig, ax = lienzo(11.0, 3.8)
    _diagrama(ax, 1.4, [(0, 1, AZUL), (1, 0, AZUL), (2, 2, AZUL)], 3, 3, "función", VERDE)
    _diagrama(ax, 4.1, [(0, 0, AZUL), (1, 1, ROJO), (1, 2, ROJO), (2, 2, AZUL)], 3, 3,
              "no: dos flechas", ROJO)
    _diagrama(ax, 6.8, [(0, 0, AZUL), (2, 1, AZUL)], 3, 3, "no: ninguna flecha", ROJO)
    ax.add_patch(Circle((6.05, 2.15), 0.2, fc="none", ec=ROJO, lw=1.4, zorder=5))
    _diagrama(ax, 9.5, [(0, 0, AZUL), (1, 0, AZUL), (2, 2, AZUL)], 3, 3, "función", VERDE)
    guardar(fig, "relaciones-funciones.svg")


def diagonales():
    fig, ax = lienzo(5.2, 5.0)
    o = (0.9, 0.9)
    u = 0.8
    N = 5
    ax.annotate("", xy=(o[0] + u * (N - 0.2), o[1]), xytext=(o[0] - 0.3, o[1]),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.0))
    ax.annotate("", xy=(o[0], o[1] + u * (N - 0.2)), xytext=(o[0], o[1] - 0.3),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.0))
    orden = []
    for s in range(N):
        for a in range(s + 1):
            orden.append((a, s - a))
    P = [(o[0] + u * a, o[1] + u * b) for a, b in orden]
    for k in range(len(orden) - 1):
        (a1, b1), (a2, b2) = orden[k], orden[k + 1]
        if a1 + b1 == a2 + b2:
            ax.plot([P[k][0], P[k + 1][0]], [P[k][1], P[k + 1][1]], color=NARANJA, lw=2.2,
                    zorder=2)
        else:
            ax.add_patch(FancyArrowPatch(P[k], P[k + 1], arrowstyle="-|>", mutation_scale=10,
                                         color=GRIS, lw=1.0, ls=(0, (3, 3)), shrinkA=5,
                                         shrinkB=5, connectionstyle="arc3,rad=0.25",
                                         zorder=1))
    for k, (a, b) in enumerate(orden):
        ax.add_patch(Circle((o[0] + u * a, o[1] + u * b), 0.08, fc=AZUL, ec="none", zorder=4))
        if k < 10:
            ax.text(o[0] + u * a + 0.17, o[1] + u * b + 0.17, f"${k}$", ha="center",
                    va="center", fontsize=10, color=TINTA, zorder=5)
    for i in range(N):
        ax.text(o[0] + u * i, o[1] - 0.32, f"${i}$", ha="center", va="center", fontsize=11,
                color=GRIS)
        ax.text(o[0] - 0.32, o[1] + u * i, f"${i}$", ha="center", va="center", fontsize=11,
                color=GRIS)
    guardar(fig, "relaciones-diagonales.svg")


def venn():
    import numpy as np
    from matplotlib.patches import Rectangle
    fig, ax = lienzo(11.0, 3.4)
    xs = np.linspace(0, 1, 1)
    titulos = [r"$A \cup B$", r"$A \cap B$", r"$A \setminus B$", r"$A^c$"]
    for k, t in enumerate(titulos):
        x0 = 0.3 + 2.7 * k
        caja = (x0, 0.75, 2.3, 2.3)
        ca, cb, r = (x0 + 0.85, 1.9), (x0 + 1.45, 1.9), 0.62
        # pintar con una grilla de puntos finos
        gx, gy = np.meshgrid(np.linspace(caja[0], caja[0] + caja[2], 400),
                             np.linspace(caja[1], caja[1] + caja[3], 400))
        enA = (gx - ca[0]) ** 2 + (gy - ca[1]) ** 2 <= r * r
        enB = (gx - cb[0]) ** 2 + (gy - cb[1]) ** 2 <= r * r
        mask = [enA | enB, enA & enB, enA & ~enB, ~enA][k]
        ax.imshow(np.where(mask, 1.0, np.nan), extent=(caja[0], caja[0] + caja[2], caja[1],
                  caja[1] + caja[3]), origin="lower", cmap="Oranges", vmin=0, vmax=2.2,
                  alpha=0.9, zorder=1, interpolation="nearest")
        ax.add_patch(Rectangle(caja[:2], caja[2], caja[3], fc="none", ec=GRIS, lw=1.2,
                               zorder=2))
        for cc, et, dx in [(ca, "$A$", -0.35), (cb, "$B$", 0.35)]:
            ax.add_patch(Circle(cc, r, fc="none", ec=TINTA, lw=1.4, zorder=3))
            ax.text(cc[0] + dx, cc[1] + 0.85, et, ha="center", va="center", fontsize=13,
                    color=TINTA)
        ax.text(x0 + 0.18, 0.95, "$X$", ha="center", va="center", fontsize=12, color=GRIS)
        ax.text(x0 + 1.15, 0.3, t, ha="center", va="center", fontsize=15, color=TINTA)
    ax.set_xlim(0, 11.0)
    ax.set_ylim(0, 3.4)
    guardar(fig, "relaciones-conjuntos-venn.svg")


if __name__ == "__main__":
    funciones()
    diagonales()
    venn()
