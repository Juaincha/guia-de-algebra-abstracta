"""Figuras de la sección «Teoría de Categorías»."""
from matplotlib.patches import FancyArrowPatch

from estilo import AZUL, LINEA, NARANJA, TINTA, VERDE, guardar, lienzo


def flecha(ax, a, b, color, texto, pos, lado="left", punteada=False, enc=0.42):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=16, color=color,
                                 lw=1.8, shrinkA=enc * 45, shrinkB=enc * 45,
                                 ls=(0, (4, 3)) if punteada else "-", zorder=3))
    ax.text(pos[0], pos[1], texto, fontsize=15, color=color, ha=lado, va="center")


def nodo(ax, p, texto):
    ax.text(p[0], p[1], texto, fontsize=17, color=TINTA, ha="center", va="center")


def cuadrado_natural():
    fig, ax = lienzo(5.0, 3.6)
    fa, fb, ga, gb = (1.1, 2.8), (3.9, 2.8), (1.1, 0.8), (3.9, 0.8)
    for p, t in [(fa, r"$F(A)$"), (fb, r"$F(B)$"), (ga, r"$G(A)$"), (gb, r"$G(B)$")]:
        nodo(ax, p, t)
    flecha(ax, fa, fb, AZUL, r"$F(f)$", (2.5, 3.12), "center", enc=0.75)
    flecha(ax, ga, gb, AZUL, r"$G(f)$", (2.5, 0.48), "center", enc=0.75)
    flecha(ax, fa, ga, NARANJA, r"$\eta_A$", (0.62, 1.8), "right")
    flecha(ax, fb, gb, NARANJA, r"$\eta_B$", (4.38, 1.8), "left")
    guardar(fig, "categorias-cuadrado-natural.svg")


def producto():
    fig, ax = lienzo(5.2, 4.2)
    x, p, a, b = (2.6, 3.6), (2.6, 2.0), (0.9, 0.6), (4.3, 0.6)
    for q, t in [(x, r"$X$"), (p, r"$P$"), (a, r"$A$"), (b, r"$B$")]:
        nodo(ax, q, t)
    flecha(ax, x, a, AZUL, r"$f$", (1.45, 2.4), "right", enc=0.42)
    flecha(ax, x, b, AZUL, r"$g$", (3.75, 2.4), "left", enc=0.42)
    flecha(ax, x, p, NARANJA, r"$h$", (2.75, 2.8), "left", punteada=True, enc=0.3)
    flecha(ax, p, a, VERDE, r"$p_A$", (1.75, 1.05), "right", enc=0.42)
    flecha(ax, p, b, VERDE, r"$p_B$", (3.45, 1.05), "left", enc=0.42)
    guardar(fig, "categorias-producto.svg")


def composicion():
    fig, ax = lienzo(5.6, 2.6)
    a, b, c = (0.8, 1.7), (2.8, 1.7), (4.8, 1.7)
    for p, t in [(a, r"$A$"), (b, r"$B$"), (c, r"$C$")]:
        nodo(ax, p, t)
    flecha(ax, a, b, AZUL, r"$f$", (1.8, 2.0), "center", enc=0.35)
    flecha(ax, b, c, AZUL, r"$g$", (3.8, 2.0), "center", enc=0.35)
    ax.add_patch(FancyArrowPatch(a, c, arrowstyle="-|>", mutation_scale=16, color=NARANJA,
                                 lw=1.8, shrinkA=16, shrinkB=16,
                                 connectionstyle="arc3,rad=0.45", zorder=3))
    ax.text(2.8, 0.66, r"$g \circ f$", fontsize=15, color=NARANJA, ha="center",
            va="center")
    guardar(fig, "categorias-composicion.svg")


def pullback():
    fig, ax = lienzo(5.4, 4.6)
    x, p, a, b, c = (0.75, 3.95), (2.0, 2.65), (4.35, 2.65), (2.0, 0.65), (4.35, 0.65)
    for q, t in [(x, r"$X$"), (p, r"$P$"), (a, r"$A$"), (b, r"$B$"), (c, r"$C$")]:
        nodo(ax, q, t)
    flecha(ax, a, c, AZUL, r"$f$", (4.5, 1.65), "left", enc=0.3)
    flecha(ax, b, c, AZUL, r"$g$", (3.2, 0.42), "center", enc=0.3)
    flecha(ax, p, a, VERDE, r"$p_A$", (3.2, 2.9), "center", enc=0.3)
    flecha(ax, p, b, VERDE, r"$p_B$", (1.72, 1.65), "right", enc=0.3)
    flecha(ax, x, a, NARANJA, r"$u$", (2.8, 3.75), "center", enc=0.3)
    flecha(ax, x, b, NARANJA, r"$v$", (0.95, 2.1), "right", enc=0.3)
    flecha(ax, x, p, TINTA, r"$h$", (1.55, 3.45), "left", punteada=True, enc=0.25)
    guardar(fig, "categorias-pullback.svg")


if __name__ == "__main__":
    pullback()
    cuadrado_natural()
    producto()
    composicion()
