"""Figuras de «Biyectividad del producto y orden»."""
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

from estilo import (AZUL, GRIS, LINEA, MORADO, NARANJA, TINTA, TURQUESA,
                    VERDE, guardar, lienzo)

D3 = ["e", "r", "r^2", "s", "rs", "r^2s"]
COLORES_D3 = [GRIS, TURQUESA, AZUL, VERDE, NARANJA, MORADO]  # como la portada
# r·x para x en D3, con r^3=e, s^2=e
R_POR = [1, 2, 0, 4, 5, 3]


def caja(ax, x, y, texto, color, w=0.95, h=0.62):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.1",
                                fc=color, alpha=0.35, ec="none", zorder=2))
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.1",
                                fill=False, ec=color, lw=2, zorder=3))
    ax.text(x, y, f"${texto}$", ha="center", va="center", fontsize=18,
            color=TINTA, zorder=4)


def multiplicar_por_r():
    fig, ax = lienzo(9.4, 3.7)
    xs = [1.6 + 1.3 * k for k in range(6)]
    ya, yb = 2.85, 0.85
    ax.text(0.55, ya, "$x$", ha="center", va="center", fontsize=20, color=TINTA)
    ax.text(0.55, yb, "$r\\,x$", ha="center", va="center", fontsize=20, color=TINTA)
    for k in range(6):
        caja(ax, xs[k], ya, D3[k], COLORES_D3[k])
        caja(ax, xs[k], yb, D3[k], COLORES_D3[k])
    for k in range(6):
        j = R_POR[k]
        ax.add_patch(FancyArrowPatch((xs[k], ya - 0.36), (xs[j], yb + 0.36),
                                     arrowstyle="-|>", mutation_scale=18,
                                     color=COLORES_D3[k], lw=2.2, zorder=1,
                                     shrinkA=0, shrinkB=0))
    guardar(fig, "biyectividad-multiplicar-por-r.svg")


def orden_en_z12():
    n = 12
    fig, ax = lienzo(5.6, 5.6)
    cx, cy, R, rn = 2.8, 2.8, 2.05, 0.3

    def pos(k):
        t = np.pi / 2 - 2 * np.pi * k / n
        return cx + R * np.cos(t), cy + R * np.sin(t)

    ax.add_patch(Circle((cx, cy), R, fill=False, ec=LINEA, lw=1.2,
                        ls=(0, (4, 4)), zorder=1))
    for paso, color in ((4, NARANJA), (3, AZUL)):
        for k in range(0, n, paso):
            a, b = pos(k), pos((k + paso) % n)
            ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=18,
                                         color=color, lw=2.4, zorder=2,
                                         shrinkA=17, shrinkB=17))
    for k in range(n):
        x, y = pos(k)
        if k % 4 == 0 and k % 3 == 0:
            color = TINTA
        elif k % 4 == 0:
            color = NARANJA
        elif k % 3 == 0:
            color = AZUL
        else:
            color = GRIS
        ax.add_patch(Circle((x, y), rn, fc="white", ec="none", zorder=3))
        ax.add_patch(Circle((x, y), rn, fc=color, alpha=0.25 if color != TINTA else 0.08,
                            ec="none", zorder=4))
        ax.add_patch(Circle((x, y), rn, fill=False, ec=color, lw=2, zorder=5))
        ax.text(x, y, f"$[{k}]$", ha="center", va="center", fontsize=14,
                color=TINTA, zorder=6)
    guardar(fig, "biyectividad-orden-en-z12.svg")


if __name__ == "__main__":
    multiplicar_por_r()
    orden_en_z12()
