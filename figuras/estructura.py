"""Figuras de la sección «Estructura de Grupos»."""
from matplotlib.patches import FancyBboxPatch

from estilo import AZUL, GRIS_SUAVE, LINEA, NARANJA, TINTA, TURQUESA, VERDE, guardar, lienzo


def caja(ax, x, y, texto, color, ancho=1.05, alto=0.5, tam=15):
    ax.add_patch(FancyBboxPatch((x - ancho / 2, y - alto / 2), ancho, alto,
                                boxstyle="round,pad=0,rounding_size=0.1", fc=color, alpha=0.35,
                                ec=LINEA, lw=1.1, zorder=2))
    ax.text(x, y, texto, fontsize=tam, color=TINTA, ha="center", va="center", zorder=3)


def jordan_holder():
    fig, ax = lienzo(6.4, 4.6)
    ys = [3.95, 2.85, 1.75, 0.65]
    izq = [r"$\mathbb{Z}_{12}$", r"$\langle 2 \rangle$", r"$\langle 4 \rangle$", r"$\{0\}$"]
    der = [r"$\mathbb{Z}_{12}$", r"$\langle 3 \rangle$", r"$\langle 6 \rangle$", r"$\{0\}$"]
    fi = [r"$\mathbb{Z}_2$", r"$\mathbb{Z}_2$", r"$\mathbb{Z}_3$"]
    fd = [r"$\mathbb{Z}_3$", r"$\mathbb{Z}_2$", r"$\mathbb{Z}_2$"]
    col = {r"$\mathbb{Z}_2$": TURQUESA, r"$\mathbb{Z}_3$": NARANJA}
    xi, xd = 1.55, 4.85
    for k in range(4):
        caja(ax, xi, ys[k], izq[k], AZUL if k in (0, 3) else "white")
        caja(ax, xd, ys[k], der[k], AZUL if k in (0, 3) else "white")
    for k in range(3):
        for x, f, lado in [(xi, fi[k], -1), (xd, fd[k], 1)]:
            ax.plot([x, x], [ys[k] - 0.25, ys[k + 1] + 0.25], color=LINEA, lw=1.4, zorder=1)
            caja(ax, x + lado * 0.95, (ys[k] + ys[k + 1]) / 2, f, col[f], ancho=0.7, alto=0.42, tam=13)
    ax.text(3.2, 2.3, "mismos factores,\notro orden", fontsize=12, color=GRIS_SUAVE, ha="center",
            va="center", linespacing=1.4)
    guardar(fig, "estructura-jordan-holder-z12.svg")


def serie_central_d4():
    fig, ax = lienzo(5.6, 3.6)
    ys = [2.95, 1.8, 0.65]
    nombres = [r"$D_4$", r"$Z(D_4)=\{e,r^2\}$", r"$\{e\}$"]
    anchos = [1.0, 2.4, 1.0]
    for y, n, a in zip(ys, nombres, anchos):
        caja(ax, 2.8, y, n, AZUL if n != r"$Z(D_4)=\{e,r^2\}$" else VERDE, ancho=a)
    for k in range(2):
        ax.plot([2.8, 2.8], [ys[k] - 0.25, ys[k + 1] + 0.25], color=LINEA, lw=1.4, zorder=1)
    ax.text(3.0, (ys[0] + ys[1]) / 2, r"cociente $\mathbb{Z}_2 \times \mathbb{Z}_2$, abeliano",
            fontsize=12, color=TINTA, ha="left", va="center")
    ax.text(3.0, (ys[1] + ys[2]) / 2, r"cociente $\mathbb{Z}_2$", fontsize=12, color=TINTA, ha="left",
            va="center")
    guardar(fig, "estructura-serie-central-d4.svg")


if __name__ == "__main__":
    jordan_holder()
    serie_central_d4()
