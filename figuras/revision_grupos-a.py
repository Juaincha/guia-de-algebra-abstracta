"""Figuras de la revisión de la primera parte de «Teoría de Grupos»."""
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon, Circle

from estilo import (AZUL, GRIS, LINEA, MORADO, NARANJA, ROJO, TINTA, TURQUESA,
                    VERDE, guardar, lienzo)

LETRAS = ["A", "B", "C", "D", "E"]
COLORES_V = [TURQUESA, AZUL, VERDE, NARANJA, MORADO]


def pentagono(ax, cx, cy, R, etiqueta_en, sentido):
    """etiqueta_en[j] = índice de la letra que queda en la posición j.

    Las posiciones van en sentido antihorario empezando arriba.
    sentido = +1 dibuja la flecha antihoraria, -1 la horaria, que indica en
    qué sentido se leen A, B, C, D, E.
    """
    pts = []
    for j in range(5):
        t = np.pi / 2 + 2 * np.pi * j / 5
        pts.append((cx + R * np.cos(t), cy + R * np.sin(t)))
    ax.add_patch(Polygon(pts, closed=True, fc="#f3f3f3", ec=LINEA, lw=1.8, zorder=1))
    for j, (x, y) in enumerate(pts):
        k = etiqueta_en[j]
        ax.add_patch(Circle((x, y), 0.25, fc="white", ec="none", zorder=2))
        ax.add_patch(Circle((x, y), 0.25, fc=COLORES_V[k], alpha=0.35, ec="none", zorder=3))
        ax.add_patch(Circle((x, y), 0.25, fill=False, ec=COLORES_V[k], lw=2, zorder=4))
        ax.text(x, y, f"${LETRAS[k]}$", ha="center", va="center", fontsize=16,
                color=TINTA, zorder=5)
    # flecha de orientación en el centro
    r = 0.42
    t0, t1 = (np.radians(200), np.radians(-20)) if sentido < 0 else (np.radians(-20), np.radians(200))
    a = (cx + r * np.cos(t0), cy + r * np.sin(t0))
    b = (cx + r * np.cos(t1), cy + r * np.sin(t1))
    ax.add_patch(FancyArrowPatch(a, b, connectionstyle=f"arc3,rad={0.9 * sentido}",
                                 arrowstyle="-|>", mutation_scale=16,
                                 color=GRIS, lw=1.8, zorder=2))


def contar_simetrias():
    fig, ax = lienzo(9.6, 3.6)
    R = 1.15
    cxs = [1.75, 4.95, 8.0]
    cy = 1.75
    # original, después de r^2 (k -> k+2), reflexión k -> 2-k
    pentagono(ax, cxs[0], cy, R, [0, 1, 2, 3, 4], +1)
    pentagono(ax, cxs[1], cy, R, [(j - 2) % 5 for j in range(5)], +1)
    pentagono(ax, cxs[2], cy, R, [(2 - j) % 5 for j in range(5)], -1)
    ax.plot([3.35, 3.35], [0.35, 3.25], color="#d6d6d6", lw=1.2)
    ax.text(cxs[1] - 1.15, cy + 1.2, "$r^2$", ha="center", va="center", fontsize=18, color=TINTA)
    ax.text(cxs[2] - 1.15, cy + 1.2, "$s_B$", ha="center", va="center", fontsize=18, color=TINTA)
    guardar(fig, "grupo-diedral-contar-simetrias.svg")


def caja(ax, x, y, texto, color, w=0.95, h=0.62):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.1",
                                fc=color, alpha=0.35, ec="none", zorder=2))
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.1",
                                fill=False, ec=color, lw=2, zorder=3))
    ax.text(x, y, f"${texto}$", ha="center", va="center", fontsize=18,
            color=TINTA, zorder=4)


def multiplicar_por_3_mod_7():
    colores = [TURQUESA, AZUL, VERDE, NARANJA, MORADO, ROJO]
    fig, ax = lienzo(9.4, 3.7)
    xs = [1.6 + 1.3 * k for k in range(6)]
    ya, yb = 2.85, 0.85
    ax.text(0.55, ya, "$x$", ha="center", va="center", fontsize=20, color=TINTA)
    ax.text(0.55, yb, "$[3]\\,x$", ha="center", va="center", fontsize=20, color=TINTA)
    for k in range(6):
        caja(ax, xs[k], ya, f"[{k + 1}]", colores[k])
        caja(ax, xs[k], yb, f"[{k + 1}]", colores[k])
    for k in range(6):
        j = (3 * (k + 1)) % 7 - 1
        ax.add_patch(FancyArrowPatch((xs[k], ya - 0.36), (xs[j], yb + 0.36),
                                     arrowstyle="-|>", mutation_scale=18,
                                     color=colores[k], lw=2.2, zorder=1,
                                     shrinkA=0, shrinkB=0))
    guardar(fig, "teoremas-fermat-multiplicar-por-3-mod-7.svg")


if __name__ == "__main__":
    contar_simetrias()
    multiplicar_por_3_mod_7()
