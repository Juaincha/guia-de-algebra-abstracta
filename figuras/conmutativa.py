"""Figuras de la sección «Álgebra Conmutativa»."""
import numpy as np

from estilo import AZUL, LINEA, NARANJA, TINTA, VERDE, guardar, lienzo


def conjuntos_algebraicos():
    fig, ax = lienzo(11.2, 4.0)
    u = 0.95
    centros = [(1.95, 2.3), (5.6, 2.3), (9.25, 2.3)]
    lim = 1.6

    def ejes(c):
        for d in [(1, 0), (0, 1)]:
            ax.annotate("", xy=(c[0] + lim * d[0], c[1] + lim * d[1]),
                        xytext=(c[0] - lim * d[0], c[1] - lim * d[1]),
                        arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=0.9))

    # Parábola
    c = centros[0]
    ejes(c)
    t = np.linspace(-1.12, 1.12, 200)
    ax.plot(c[0] + u * t, c[1] + u * t ** 2, color=AZUL, lw=2.6, zorder=3)
    ax.text(c[0], 0.22, r"$V(y-x^2)$", ha="center", fontsize=15, color=TINTA)
    # Círculo
    c = centros[1]
    ejes(c)
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(c[0] + u * np.cos(t), c[1] + u * np.sin(t), color=VERDE, lw=2.6, zorder=3)
    ax.text(c[0], 0.22, r"$V(x^2+y^2-1)$", ha="center", fontsize=15, color=TINTA)
    # Cruz
    c = centros[2]
    ejes(c)
    ax.plot([c[0] - 1.4, c[0] + 1.4], [c[1], c[1]], color=NARANJA, lw=3.0, zorder=3)
    ax.plot([c[0], c[0]], [c[1] - 1.4, c[1] + 1.4], color=NARANJA, lw=3.0, zorder=3)
    ax.text(c[0], 0.22, r"$V(xy)$", ha="center", fontsize=15, color=TINTA)
    guardar(fig, "conmutativa-conjuntos-algebraicos.svg")


def cuspide():
    from matplotlib.patches import Circle, FancyArrowPatch
    from estilo import GRIS, MORADO
    fig, ax = lienzo(10.0, 4.9)
    # recta
    y0 = 2.5
    ax.plot([0.5, 3.9], [y0, y0], color=LINEA, lw=1.6)
    ts = [-1.2, -0.6, 0.0, 0.6, 1.2]
    cols = [AZUL, VERDE, NARANJA, VERDE, AZUL]
    for t, c in zip(ts, cols):
        ax.add_patch(Circle((2.2 + 1.2 * t, y0), 0.08, fc=c, ec="none", zorder=3))
        ax.text(2.2 + 1.2 * t, y0 - 0.32, rf"${t:g}$".replace("-", "-"), ha="center", va="center",
                fontsize=11, color=TINTA)
    ax.text(2.2, 0.32, r"la recta, $t$", ha="center", va="center", fontsize=13, color=GRIS)
    # curva y^2 = x^3
    o = (6.6, 2.5)
    u = 1.0
    tt = np.linspace(-1.2, 1.2, 300)
    ax.annotate("", xy=(o[0] + 2.2, o[1]), xytext=(o[0] - 0.4, o[1]),
                arrowprops=dict(arrowstyle="-|>", color=GRIS, lw=0.9))
    ax.annotate("", xy=(o[0], o[1] + 2.0), xytext=(o[0], o[1] - 2.0),
                arrowprops=dict(arrowstyle="-|>", color=GRIS, lw=0.9))
    ax.plot(o[0] + u * tt ** 2, o[1] + u * tt ** 3, color=MORADO, lw=2.0, zorder=2)
    for t, c in zip(ts, cols):
        ax.add_patch(Circle((o[0] + u * t ** 2, o[1] + u * t ** 3), 0.08, fc=c, ec="none",
                            zorder=3))
    ax.text(o[0] + 1.0, 0.32, r"la curva $y^2=x^3$", ha="center", va="center", fontsize=13,
            color=GRIS)
    ax.add_patch(FancyArrowPatch((4.15, 3.2), (5.9, 3.2), arrowstyle="-|>", mutation_scale=16,
                                 color=LINEA, lw=1.6, connectionstyle="arc3,rad=-0.25"))
    ax.text(5.02, 3.9, r"$t \mapsto (t^2,t^3)$", ha="center", va="center", fontsize=14,
            color=TINTA)
    guardar(fig, "conmutativa-cuspide.svg")


def z_raiz_menos_3():
    from matplotlib.patches import Circle
    fig, ax = lienzo(6.0, 5.0)
    o = (3.0, 2.5)
    u = 0.75
    r3 = np.sqrt(3) / 2
    for a in range(-6, 7):
        for b in range(-4, 5):
            x = o[0] + u * (a - b / 2)
            y = o[1] + u * b * r3 * 1.0
            if not (0.35 < x < 5.65 and 0.35 < y < 4.65):
                continue
            lleno = b % 2 == 0
            ax.add_patch(Circle((x, y), 0.1, fc=AZUL if lleno else "white", ec=AZUL, lw=1.4,
                                zorder=3))
    for (a, b), t, dx, dy in [((0, 0), r"$0$", -0.1, -0.28), ((1, 0), r"$1$", 0.0, -0.28),
                              ((0, 1), r"$\omega$", -0.05, 0.3),
                              ((1, 1), r"$\omega+1$", 0.1, 0.3),
                              ((1, 2), r"$\sqrt{-3}$", 0.0, 0.3)]:
        x = o[0] + u * (a - b / 2)
        y = o[1] + u * b * r3
        ax.text(x + dx, y + dy, t, ha="center", va="center", fontsize=13, color=TINTA, zorder=4,
                bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.85))
    guardar(fig, "conmutativa-z-raiz-menos-3.svg")


if __name__ == "__main__":
    conjuntos_algebraicos()
    cuspide()
    z_raiz_menos_3()
