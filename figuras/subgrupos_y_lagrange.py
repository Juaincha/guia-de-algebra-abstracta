"""Figuras de «Subgrupos», «Grupos cíclicos», «Clases laterales y teorema de
Lagrange» y «Homomorfismos e isomorfismos»."""
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch

from estilo import (AZUL, COLORES_CLASES, GRIS, LINEA, MORADO, NARANJA, TINTA,
                    TURQUESA, VERDE, guardar, lienzo)
from relaciones_de_orden import NIVELES, diagrama

COLORES_D3 = {"e": GRIS, "r": TURQUESA, "r^2": AZUL, "s": VERDE, "rs": NARANJA,
              "r^2s": MORADO}


def caja(ax, x, y, texto, color, w=0.95, h=0.6, tam=18):
    for kw in ({"fc": "white", "ec": "none", "zorder": 2},
               {"fc": color, "alpha": 0.35, "ec": "none", "zorder": 3},
               {"fill": False, "ec": color, "lw": 2, "zorder": 4}):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                    boxstyle="round,pad=0,rounding_size=0.1", **kw))
    ax.text(x, y, texto, ha="center", va="center", fontsize=tam, color=TINTA, zorder=5)


def reticulos():
    fig, ax = lienzo(10.2, 5.4)
    y = [1.35, 2.45, 3.55, 4.65]
    cx = 2.5
    z12 = {
        "0": (cx, y[0], r"$\langle [0] \rangle$", 0),
        "6": (cx - 0.95, y[1], r"$\langle [6] \rangle$", 1),
        "4": (cx + 0.95, y[1], r"$\langle [4] \rangle$", 1),
        "3": (cx - 0.95, y[2], r"$\langle [3] \rangle$", 2),
        "2": (cx + 0.95, y[2], r"$\langle [2] \rangle$", 2),
        "1": (cx, y[3], r"$\langle [1] \rangle$", 3),
    }
    diagrama(ax, z12, [("0", "6"), ("0", "4"), ("6", "3"), ("6", "2"), ("4", "2"),
                       ("3", "1"), ("2", "1")], 1.15)
    ax.text(cx, 0.5, r"$\mathbb{Z}_{12}$", ha="center", va="center", fontsize=19, color=TINTA)
    cx = 7.4
    yd = [1.35, 2.75, 4.65]
    d3 = {
        "e": (cx, yd[0], r"$\{e\}$", 0),
        "s": (cx - 2.1, yd[1], r"$\langle s \rangle$", 1),
        "rs": (cx - 0.7, yd[1], r"$\langle rs \rangle$", 1),
        "r2s": (cx + 0.7, yd[1], r"$\langle r^2s \rangle$", 1),
        "r": (cx + 2.1, yd[1], r"$\langle r \rangle$", 2),
        "D": (cx, yd[2], r"$D_3$", 3),
    }
    diagrama(ax, d3, [("e", k) for k in ("s", "rs", "r2s", "r")] +
             [(k, "D") for k in ("s", "rs", "r2s", "r")], 1.15)
    ax.text(cx, 0.5, r"$D_3$", ha="center", va="center", fontsize=19, color=TINTA)
    guardar(fig, "subgrupos-reticulos-z12-y-d3.svg")


def generadores_z8():
    n = 8
    fig, ax = lienzo(9.4, 5.0)

    def reloj(cx, cy, paso, color):
        R, rn = 1.75, 0.3

        def pos(k):
            t = np.pi / 2 - 2 * np.pi * k / n
            return cx + R * np.cos(t), cy + R * np.sin(t)

        ax.add_patch(Circle((cx, cy), R, fill=False, ec=LINEA, lw=1.2,
                            ls=(0, (4, 4)), zorder=1))
        visitados, k = [], 0
        while True:
            visitados.append(k)
            sig = (k + paso) % n
            ax.add_patch(FancyArrowPatch(pos(k), pos(sig), arrowstyle="-|>",
                                         mutation_scale=16, color=color, lw=2.2,
                                         zorder=2, shrinkA=16, shrinkB=16))
            k = sig
            if k == 0:
                break
        for j in range(n):
            x, yy = pos(j)
            c = color if j in visitados else GRIS
            ax.add_patch(Circle((x, yy), rn, fc="white", ec="none", zorder=3))
            ax.add_patch(Circle((x, yy), rn, fc=c, alpha=0.25, ec="none", zorder=4))
            ax.add_patch(Circle((x, yy), rn, fill=False, ec=c, lw=2, zorder=5))
            ax.text(x, yy, f"$[{j}]$", ha="center", va="center", fontsize=14,
                    color=TINTA, zorder=6)
        ax.text(cx, 0.45, rf"$\langle [{paso}] \rangle$", ha="center", va="center",
                fontsize=19, color=TINTA)

    reloj(2.45, 2.75, 3, AZUL)
    reloj(6.95, 2.75, 2, NARANJA)
    guardar(fig, "grupos-ciclicos-generadores-z8.svg")


def clases_laterales_d3():
    fig, ax = lienzo(9.6, 4.6)

    def panel(cx, grupos, titulo):
        ys = [3.5, 2.35, 1.2]
        for (a, b), yy, col in zip(grupos, ys, (GRIS, TURQUESA, AZUL)):
            ax.add_patch(Ellipse((cx, yy), 3.1, 0.95, fc=col, alpha=0.18, ec=col,
                                 lw=2, zorder=1))
            caja(ax, cx - 0.65, yy, f"${a}$", COLORES_D3[a])
            caja(ax, cx + 0.65, yy, f"${b}$", COLORES_D3[b])
        ax.text(cx, 0.45, titulo, ha="center", va="center", fontsize=18, color=TINTA)

    panel(2.6, [("e", "s"), ("r", "rs"), ("r^2", "r^2s")],
          r"$eH,\ rH,\ r^2H$")
    panel(7.0, [("e", "s"), ("r", "r^2s"), ("r^2", "rs")],
          r"$He,\ Hr,\ Hr^2$")
    guardar(fig, "lagrange-clases-laterales-d3.svg")


def z_a_z4():
    fig, ax = lienzo(10.2, 3.9)
    enteros = list(range(-3, 9))
    xs = [1.2 + 0.76 * i for i in range(len(enteros))]
    yt, yb = 3.05, 0.95
    xb = [2.6 + 1.9 * k for k in range(4)]
    for x, m in zip(xs, enteros):
        c = COLORES_CLASES[m % 4]
        ax.add_patch(FancyArrowPatch((x, yt - 0.3), (xb[m % 4], yb + 0.33),
                                     arrowstyle="-|>", mutation_scale=13, color=c,
                                     lw=1.6, alpha=0.9, zorder=1, shrinkA=0, shrinkB=0))
        nucleo = m % 4 == 0
        ax.add_patch(Circle((x, yt), 0.27, fc="white", ec="none", zorder=2))
        ax.add_patch(Circle((x, yt), 0.27, fc=c, alpha=0.3, ec="none", zorder=3))
        ax.add_patch(Circle((x, yt), 0.27, fill=False, ec=c, lw=3 if nucleo else 1.8,
                            zorder=4))
        ax.text(x, yt, f"${m}$", ha="center", va="center", fontsize=15, color=TINTA, zorder=5)
    for k in range(4):
        caja(ax, xb[k], yb, f"$[{k}]$", COLORES_CLASES[k])
    ax.text(0.35, yt, r"$\mathbb{Z}$", ha="left", va="center", fontsize=18, color=TINTA)
    ax.text(0.35, yb, r"$\mathbb{Z}_4$", ha="left", va="center", fontsize=18, color=TINTA)
    guardar(fig, "homomorfismos-z-a-z4.svg")


if __name__ == "__main__":
    reticulos()
    generadores_z8()
    clases_laterales_d3()
    z_a_z4()
