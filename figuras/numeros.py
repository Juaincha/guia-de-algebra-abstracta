"""Figuras de la sección «Teoría Algebraica de Números»."""
import math

from matplotlib.patches import Circle, Rectangle

from estilo import AZUL, GRIS, LINEA, NARANJA, TINTA, TURQUESA, VERDE, guardar, lienzo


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


def residuos_mod_11():
    fig, ax = lienzo(4.4, 4.4)
    c = (2.2, 2.2)
    R = 1.5
    residuos = {(k * k) % 11 for k in range(1, 11)}
    ax.add_patch(Circle(c, R, fc="none", ec=GRIS, lw=1.0, zorder=1))
    for k in range(11):
        t = math.pi / 2 - 2 * math.pi * k / 11
        p = (c[0] + R * math.cos(t), c[1] + R * math.sin(t))
        if k == 0:
            color = "white"
        elif k in residuos:
            color = TURQUESA
        else:
            color = NARANJA
        ax.add_patch(Circle(p, 0.25, fc=color, ec=LINEA, lw=1.1, zorder=3, alpha=0.9))
        ax.text(p[0], p[1], rf"${k}$", fontsize=13, color=TINTA, ha="center", va="center", zorder=4)
    ax.text(c[0], c[1], r"$\mathbb{Z}_{11}$", fontsize=16, color=TINTA, ha="center", va="center")
    guardar(fig, "numeros-residuos-mod-11.svg")


def red_eisenstein():
    p, q = 11, 7
    a, b = (p - 1) // 2, (q - 1) // 2
    u = 0.7
    fig, ax = lienzo(5.6, 3.9)
    o = (0.75, 0.6)

    def pt(x, y):
        return (o[0] + u * x, o[1] + u * y)

    ax.plot([pt(0, 0)[0], pt(a + 0.6, 0)[0]], [pt(0, 0)[1]] * 2, color=LINEA, lw=1.1)
    ax.plot([pt(0, 0)[0]] * 2, [pt(0, 0)[1], pt(0, b + 0.6)[1]], color=LINEA, lw=1.1)
    ax.add_patch(Rectangle(pt(0, 0), u * p / 2, u * q / 2, fc="none", ec=GRIS, lw=1.0, ls="--"))
    ax.plot([pt(0, 0)[0], pt(p / 2, q / 2)[0]], [pt(0, 0)[1], pt(p / 2, q / 2)[1]], color=TINTA, lw=1.4)
    for x in range(1, a + 1):
        for y in range(1, b + 1):
            abajo = y < x * q / p
            ax.add_patch(Circle(pt(x, y), 0.11, fc=AZUL if abajo else NARANJA, ec="none", zorder=3))
    for x in range(1, a + 1):
        ax.text(pt(x, 0)[0], pt(x, 0)[1] - 0.22, rf"${x}$", fontsize=12, color=TINTA, ha="center", va="top")
    for y in range(1, b + 1):
        ax.text(pt(0, y)[0] - 0.18, pt(0, y)[1], rf"${y}$", fontsize=12, color=TINTA, ha="right", va="center")
    ax.text(pt(p / 2, q / 2)[0] + 0.1, pt(p / 2, q / 2)[1] + 0.05, r"$y=\frac{7}{11}x$", fontsize=13,
            color=TINTA, ha="left", va="bottom")
    guardar(fig, "numeros-red-eisenstein.svg")


if __name__ == "__main__":
    residuos_mod_11()
    red_eisenstein()
    redes_cuadraticas()
