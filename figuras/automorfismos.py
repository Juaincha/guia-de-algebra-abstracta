"""Figuras de «Automorfismos internos» y «Subgrupos característicos»."""
import math

from matplotlib.patches import Arc, Circle, FancyArrowPatch, Polygon

from estilo import AZUL, GRIS, LINEA, NARANJA, TINTA, TURQUESA, guardar, lienzo


def automorfismos_klein():
    fig, ax = lienzo(5.6, 5.0)
    c = (2.8, 2.35)
    R = 1.55
    ang = [90, 210, 330]
    pts = [(c[0] + R * math.cos(math.radians(t)), c[1] + R * math.sin(math.radians(t)))
           for t in ang]
    ax.add_patch(Polygon(pts, closed=True, fc="none", ec=GRIS, lw=1.2, ls=(0, (4, 4))))
    for p in pts:
        ax.plot([c[0], p[0]], [c[1], p[1]], color=GRIS, lw=1.0, zorder=1)
    for p, t in zip(pts, "abc"):
        ax.add_patch(Circle(p, 0.3, fc="white", ec=TURQUESA, lw=2, zorder=3))
        ax.text(*p, f"${t}$", ha="center", va="center", fontsize=17, color=TINTA, zorder=4)
    ax.add_patch(Circle(c, 0.3, fc="white", ec=GRIS, lw=2, zorder=3))
    ax.text(*c, "$e$", ha="center", va="center", fontsize=17, color=TINTA, zorder=4)
    # rotación: c -> a, por la derecha
    ax.add_patch(FancyArrowPatch((pts[2][0] + 0.25, pts[2][1] + 0.35),
                                 (pts[0][0] + 0.38, pts[0][1] + 0.05), arrowstyle="-|>",
                                 mutation_scale=16, color=NARANJA, lw=2,
                                 connectionstyle="arc3,rad=0.45", zorder=2))
    # intercambio a <-> b, por la izquierda
    ax.add_patch(FancyArrowPatch((pts[0][0] - 0.38, pts[0][1] + 0.05),
                                 (pts[1][0] - 0.25, pts[1][1] + 0.35), arrowstyle="<|-|>",
                                 mutation_scale=14, color=AZUL, lw=1.8,
                                 connectionstyle="arc3,rad=0.45", zorder=2))
    guardar(fig, "grupos-automorfismos-klein.svg")


def normal_de_normal():
    fig, ax = lienzo(5.6, 5.0)
    c = (2.8, 2.5)
    L = 1.4
    sq = [(c[0] - L, c[1] - L), (c[0] + L, c[1] - L), (c[0] + L, c[1] + L), (c[0] - L, c[1] + L)]
    ax.add_patch(Polygon(sq, closed=True, fc="#eeeeee", ec=TINTA, lw=2, zorder=1))
    e = 0.45
    for (x1, y1), (x2, y2) in [((c[0] - L - e, c[1] - L - e), (c[0] + L + e, c[1] + L + e)),
                               ((c[0] - L - e, c[1] + L + e), (c[0] + L + e, c[1] - L - e))]:
        ax.plot([x1, x2], [y1, y2], color=GRIS, lw=1.2, ls=(0, (4, 4)), zorder=2)
    ax.plot([c[0], c[0]], [c[1] - L - e, c[1] + L + e], color=NARANJA, lw=2.6, zorder=3)
    ax.plot([c[0] - L - e, c[0] + L + e], [c[1], c[1]], color=AZUL, lw=2.6, zorder=3)
    ax.text(c[0] - 0.25, c[1] + L + e + 0.05, "$s$", ha="center", va="center", fontsize=17,
            color=NARANJA)
    ax.text(c[0] + L + e + 0.05, c[1] - 0.3, "$s r^2$", ha="center", va="center", fontsize=16,
            color=AZUL)
    ax.add_patch(FancyArrowPatch((c[0] + 0.15, c[1] + L + e - 0.05),
                                 (c[0] + L + e - 0.1, c[1] + 0.15), arrowstyle="-|>",
                                 mutation_scale=16, color=LINEA, lw=1.8,
                                 connectionstyle="arc3,rad=-0.4", zorder=4))
    ax.text(c[0] + 1.05, c[1] + 2.05, "$r$", ha="center", va="center", fontsize=17,
            color=TINTA, zorder=5)
    guardar(fig, "grupos-normal-de-normal.svg")


if __name__ == "__main__":
    automorfismos_klein()
    normal_de_normal()
