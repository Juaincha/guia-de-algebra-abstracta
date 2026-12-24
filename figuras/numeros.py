"""Figuras de la sección «Teoría Algebraica de Números»."""
import math

from matplotlib.patches import Circle, Rectangle

from estilo import AZUL, LINEA, NARANJA, TINTA, TURQUESA, VERDE, guardar, lienzo


def redes_cuadraticas():
    fig, ax = lienzo(11.0, 5.2)
    u = 0.62
    centros = [(2.75, 2.75), (8.25, 2.75)]
    r = 2.2

    def ejes(c):
        for dx, dy in [(1, 0), (0, 1)]:
            ax.annotate("", xy=(c[0] + r * dx + 0.1 * dx, c[1] + r * dy + 0.1 * dy),
                        xytext=(c[0] - r * dx - 0.1 * dx, c[1] - r * dy - 0.1 * dy),
                        arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=0.9), zorder=1)

    # Enteros de Gauss
    c = centros[0]
    ejes(c)
    for a in range(-3, 4):
        for b in range(-3, 4):
            x, y = c[0] + u * a, c[1] + u * b
            if abs(x - c[0]) <= r and abs(y - c[1]) <= r:
                ax.add_patch(Circle((x, y), 0.09, fc=AZUL, ec="none", zorder=3))
    ax.text(c[0] + u + 0.08, c[1] - 0.12, r"$1$", fontsize=13, color=TINTA, va="top")
    ax.text(c[0] + 0.1, c[1] + u + 0.04, r"$i$", fontsize=13, color=TINTA, va="bottom")
    ax.text(c[0], 0.22, r"$\mathbb{Z}[i]$", ha="center", fontsize=16, color=TINTA)

    # Z[omega], con Z[sqrt(-3)] destacado
    c = centros[1]
    ejes(c)
    h = math.sqrt(3) / 2
    for a in range(-6, 7):
        for b in range(-4, 5):
            # elemento a/2 + b*sqrt(3)/2 * i con a = b mod 2
            if (a - b) % 2:
                continue
            x, y = c[0] + u * a / 2, c[1] + u * b * h
            if abs(x - c[0]) > r or abs(y - c[1]) > r:
                continue
            grande = b % 2 == 0
            ax.add_patch(Circle((x, y), 0.12 if grande else 0.08,
                                fc=NARANJA if grande else VERDE, ec="none", zorder=3))
    ax.text(c[0] + u + 0.08, c[1] - 0.12, r"$1$", fontsize=13, color=TINTA, va="top")
    ax.text(c[0] - u / 2 - 0.05, c[1] + u * h + 0.08, r"$\omega$", fontsize=14,
            color=TINTA, ha="right", va="bottom")
    ax.text(c[0], 0.22, r"$\mathbb{Z}[\omega] \supset \mathbb{Z}[\sqrt{-3}]$", ha="center",
            fontsize=16, color=TINTA)
    guardar(fig, "numeros-redes-cuadraticas.svg")


if __name__ == "__main__":
    redes_cuadraticas()
