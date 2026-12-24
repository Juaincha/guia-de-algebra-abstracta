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


if __name__ == "__main__":
    conjuntos_algebraicos()
