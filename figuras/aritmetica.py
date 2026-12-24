"""Figuras de la sección «Aritmética de los enteros» y de «Teoremas de Fermat y Euler»."""
from matplotlib.patches import FancyArrowPatch, Rectangle

from estilo import (AZUL, GRIS, LINEA, MORADO, NARANJA, TINTA, TURQUESA, VERDE, guardar,
                    lienzo, tabla)


def division_con_resto():
    fig, ax = lienzo(11.0, 2.6)
    x0, u, y = 0.7, 0.24, 1.25
    a, b = -20, 20
    ax.plot([x0 + 0 * u - 0.2, x0 + (b - a) * u + 0.2], [y, y], color=LINEA, lw=1.2, zorder=1)
    for n in range(a, b + 1):
        x = x0 + (n - a) * u
        if n % 5 == 0:
            ax.plot([x, x], [y - 0.13, y + 0.13], color=AZUL, lw=2.0, zorder=2)
            ax.text(x, y - 0.42, rf"${n}$", ha="center", va="center", fontsize=12, color=TINTA)
        else:
            ax.plot([x, x], [y - 0.06, y + 0.06], color=GRIS, lw=0.9, zorder=2)
    for n, m, r in [(17, 15, 2), (-17, -20, 3)]:
        x, xm = x0 + (n - a) * u, x0 + (m - a) * u
        ax.plot([x], [y], "o", ms=9, color=NARANJA, zorder=4)
        ax.text(x, y - 0.42, rf"${n}$", ha="center", va="center", fontsize=12, color=NARANJA)
        ax.add_patch(FancyArrowPatch((xm, y + 0.38), (x, y + 0.38), arrowstyle="-|>",
                                     mutation_scale=12, color=NARANJA, lw=1.5))
        ax.text((x + xm) / 2, y + 0.7, rf"$r={r}$", ha="center", va="center", fontsize=13,
                color=TINTA)
    guardar(fig, "aritmetica-division-con-resto.svg")


def euclides_rectangulo():
    fig, ax = lienzo(7.6, 5.8)
    s = 0.15
    x0, y0 = 0.7, 0.7
    cuadros = [(0, 0, 30, AZUL), (30, 0, 12, VERDE), (30, 12, 12, VERDE),
               (30, 24, 6, NARANJA), (36, 24, 6, NARANJA)]
    for x, y, l, c in cuadros:
        ax.add_patch(Rectangle((x0 + x * s, y0 + y * s), l * s, l * s, fc=c, ec="white", lw=2.5,
                               alpha=0.75, zorder=2))
        ax.text(x0 + (x + l / 2) * s, y0 + (y + l / 2) * s, rf"${l}$", ha="center", va="center",
                fontsize=16 if l > 6 else 13, color=TINTA, zorder=3)
    ax.add_patch(Rectangle((x0, y0), 42 * s, 30 * s, fc="none", ec=TINTA, lw=1.5, zorder=4))
    ax.text(x0 + 21 * s, y0 - 0.32, r"$42$", ha="center", va="center", fontsize=14, color=TINTA)
    ax.text(x0 - 0.3, y0 + 15 * s, r"$30$", ha="center", va="center", fontsize=14, color=TINTA)
    guardar(fig, "aritmetica-euclides-rectangulo.svg")


def criba():
    fig, ax = lienzo(6.4, 6.4)
    c = 0.58
    x0, y0 = 0.3, 6.1
    colores = {2: AZUL, 3: VERDE, 5: NARANJA, 7: MORADO}
    for n in range(1, 101):
        f, k = divmod(n - 1, 10)
        x, y = x0 + k * c, y0 - (f + 1) * c
        menor = next((p for p in (2, 3, 5, 7) if n % p == 0 and n != p), None)
        if n == 1:
            fc, alpha, peso = "#eeeeee", 1, "normal"
        elif menor is None:
            fc, alpha, peso = TURQUESA, 0.9, "bold"
        else:
            fc, alpha, peso = colores[menor], 0.28, "normal"
        ax.add_patch(Rectangle((x + 0.02, y + 0.02), c - 0.04, c - 0.04, fc=fc, ec="none",
                               alpha=alpha))
        texto = rf"$\mathbf{{{n}}}$" if peso == "bold" else rf"${n}$"
        ax.text(x + c / 2, y + c / 2, texto, ha="center", va="center", fontsize=12,
                color=TINTA)
    guardar(fig, "aritmetica-criba.svg")


def unidades_8_y_10():
    fig, ax = lienzo(9.6, 4.6)
    colores = [TURQUESA, AZUL, VERDE, NARANJA]
    for x0, n, elems in [(0.55, 8, [1, 3, 5, 7]), (5.35, 10, [1, 3, 9, 7])]:
        et = [rf"${e}$" for e in elems]
        entradas = [[elems.index(a * b % n) for b in elems] for a in elems]
        tabla(ax, x0, 4.35, 0.72, et, entradas, colores, r"$\cdot$", tam=16)
        ax.text(x0 + 0.72 * 3, 0.38, rf"$\mathbb{{Z}}_{{{n}}}^\times$", ha="center",
                va="center", fontsize=15, color=TINTA)
    guardar(fig, "grupos-unidades-8-y-10.svg")


if __name__ == "__main__":
    division_con_resto()
    euclides_rectangulo()
    criba()
    unidades_8_y_10()
