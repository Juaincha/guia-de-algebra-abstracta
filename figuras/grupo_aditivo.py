"""Figuras de «Grupo aditivo de enteros mod n»."""
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch

from estilo import (AZUL, COLORES_CLASES, LINEA, NARANJA, TINTA, guardar,
                    lienzo, tabla)


def angulo(k, n):
    # [0] arriba y avanzando en el sentido de las agujas del reloj
    return np.pi / 2 - 2 * np.pi * k / n


def reloj_z5():
    n = 5
    fig, ax = lienzo(6.3, 6.1)
    cx, cy, R, rn = 3.15, 3.3, 1.85, 0.36
    ax.add_patch(Circle((cx, cy), R, fill=False, ec=LINEA, lw=1.4, ls=(0, (4, 4)), zorder=1))
    for k in range(n):
        t = angulo(k, n)
        x, y = cx + R * np.cos(t), cy + R * np.sin(t)
        destacado = k in (3, 2)
        ax.add_patch(Circle((x, y), rn, fc="white", ec="none", zorder=2))
        ax.add_patch(Circle((x, y), rn, fc=COLORES_CLASES[k], alpha=0.35, ec="none", zorder=3))
        ax.add_patch(Circle((x, y), rn, fill=False, ec=COLORES_CLASES[k], lw=3.2 if destacado else 2, zorder=4))
        ax.text(x, y, f"$[{k}]$", ha="center", va="center", fontsize=18, color=TINTA, zorder=5)
    # cuatro pasos de [1] desde [3]
    Rf = R + 0.55
    paso = 2 * np.pi / n
    margen = 0.2
    for i in range(4):
        k = 3 + i
        t0 = angulo(k, n) - margen
        t1 = angulo(k + 1, n) + margen
        ts = np.linspace(t0, t1, 40)
        xs, ys = cx + Rf * np.cos(ts), cy + Rf * np.sin(ts)
        ax.plot(xs[:-2], ys[:-2], color=NARANJA, lw=2.4, zorder=3, solid_capstyle="round")
        ax.add_patch(FancyArrowPatch((xs[-4], ys[-4]), (xs[-1], ys[-1]), arrowstyle="-|>",
                                     mutation_scale=18, color=NARANJA, lw=2.4, zorder=3))
        tm = (t0 + t1) / 2
        ax.text(cx + (Rf + 0.3) * np.cos(tm), cy + (Rf + 0.3) * np.sin(tm), f"${i + 1}$",
                ha="center", va="center", fontsize=16, color=NARANJA)
    ax.text(cx, 0.42, r"$[3]+[4]=[2]$", ha="center", va="center", fontsize=20, color=TINTA)
    guardar(fig, "grupo-aditivo-reloj-z5.svg")


def tabla_z5():
    n = 5
    celda = 0.95
    lado = celda * (n + 1)
    fig, ax = lienzo(lado + 0.5, lado + 0.5)
    etiquetas = [f"$[{k}]$" for k in range(n)]
    entradas = [[(i + j) % n for j in range(n)] for i in range(n)]
    tabla(ax, 0.25, lado + 0.25, celda, etiquetas, entradas, COLORES_CLASES, "$+$")
    guardar(fig, "grupo-aditivo-tabla-z5.svg")


if __name__ == "__main__":
    reloj_z5()
    tabla_z5()
