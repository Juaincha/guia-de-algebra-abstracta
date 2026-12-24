"""Figuras agregadas en la revisión de «Teoría de Anillos»."""
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch

from estilo import (AZUL, GRIS, LINEA, MORADO, NARANJA, ROJO, TINTA, TURQUESA, VERDE,
                    guardar, lienzo)


def fracciones_como_rectas():
    fig, ax = lienzo(6.0, 6.0)
    u, cx, cy, N = 0.6, 3.0, 3.0, 4
    lim = N * u + 0.35

    def P(b, a):
        return cx + b * u, cy + a * u

    # eje vertical b = 0: no hay fracciones
    ax.plot([cx, cx], [cy - lim, cy + lim], color=GRIS, lw=1.2, ls=(0, (4, 4)), zorder=1)
    ax.plot([cx - lim, cx + lim], [cy, cy], color=LINEA, lw=0.8, zorder=1)
    ax.text(cx + lim + 0.05, cy - 0.25, r"$b$", fontsize=15, color=TINTA, ha="center")
    ax.text(cx - 0.25, cy + lim + 0.02, r"$a$", fontsize=15, color=TINTA, ha="center")
    rectas = [((2, 1), AZUL), ((1, 1), VERDE), ((1, 0), NARANJA), ((1, -2), MORADO)]
    color_de = {}
    for (b0, a0), c in rectas:
        t = lim / u / max(abs(b0), abs(a0))
        x1, y1 = P(-b0 * t, -a0 * t)
        x2, y2 = P(b0 * t, a0 * t)
        ax.plot([x1, x2], [y1, y2], color=c, lw=2.0, alpha=0.55, zorder=2)
        for k in range(-N, N + 1):
            if k != 0 and abs(k * b0) <= N and abs(k * a0) <= N:
                color_de[(k * b0, k * a0)] = c
    for b in range(-N, N + 1):
        for a in range(-N, N + 1):
            x, y = P(b, a)
            if b == 0:
                ax.plot([x], [y], "o", ms=4, mfc="white", mec=GRIS, zorder=3)
            elif (b, a) in color_de:
                ax.plot([x], [y], "o", ms=8, color=color_de[(b, a)], zorder=4)
            else:
                ax.plot([x], [y], "o", ms=4, color=GRIS, alpha=0.6, zorder=3)
    for (b, a), txt, dx, dy in [((4, 2), r"$\frac{1}{2}$", 0.32, -0.05),
                                ((3, 3), r"$1$", -0.3, 0.25),
                                ((4, 0), r"$0$", 0.0, 0.32),
                                ((2, -4), r"$-2$", 0.38, 0.05)]:
        x, y = P(b, a)
        ax.text(x + dx, y + dy, txt, fontsize=15, color=TINTA, ha="center", va="center")
    guardar(fig, "anillos-fracciones-como-rectas.svg")


def wedderburn_distancias():
    fig, ax = lienzo(6.5, 4.4)
    r, cx, cy = 1.55, 2.0, 2.2
    q = 2
    qx = cx + q * r
    th = np.linspace(0, 2 * np.pi, 300)
    ax.plot(cx + r * np.cos(th), cy + r * np.sin(th), color=LINEA, lw=1.2, zorder=1)
    ax.plot([cx - r - 0.3, qx + 0.5], [cy, cy], color=LINEA, lw=0.8, zorder=1)
    ax.plot([cx, cx], [cy - r - 0.3, cy + r + 0.3], color=LINEA, lw=0.8, zorder=1)
    n = 6
    for k in range(n):
        x, y = cx + r * np.cos(2 * np.pi * k / n), cy + r * np.sin(2 * np.pi * k / n)
        primitiva = k in (1, 5)
        if primitiva:
            ax.plot([x, qx], [y, cy], color=AZUL, lw=2.0, zorder=2)
            ax.plot([x], [y], "o", ms=10, color=AZUL, zorder=4)
        elif k == 0:
            ax.plot([x], [y], "o", ms=10, color=NARANJA, zorder=4)
        else:
            ax.plot([x], [y], "o", ms=6, color=GRIS, zorder=3)
    ax.plot([cx + r, qx], [cy - 0.04, cy - 0.04], color=NARANJA, lw=3.0, zorder=3)
    ax.plot([qx], [cy], "o", ms=10, color=TINTA, zorder=5)
    ax.text(qx + 0.05, cy - 0.35, r"$q$", fontsize=16, color=TINTA, ha="center")
    ax.text(cx + r + 0.12, cy - 0.35, r"$1$", fontsize=15, color=TINTA, ha="center")
    ax.text((cx + r + qx) / 2, cy - 0.35, r"$q-1$", fontsize=14, color=NARANJA, ha="center")
    z = (cx + r * np.cos(np.pi / 3), cy + r * np.sin(np.pi / 3))
    ax.text(z[0] - 0.1, z[1] + 0.32, r"$\zeta$", fontsize=16, color=TINTA, ha="center")
    zb = (cx + r * np.cos(-np.pi / 3), cy + r * np.sin(-np.pi / 3))
    ax.text(zb[0] - 0.1, zb[1] - 0.35, r"$\overline{\zeta}$", fontsize=16, color=TINTA,
            ha="center")
    ax.text((z[0] + qx) / 2 + 0.3, (z[1] + cy) / 2 + 0.2, r"$|q-\zeta|$", fontsize=14,
            color=AZUL, ha="center")
    guardar(fig, "anillos-wedderburn-distancias.svg")


if __name__ == "__main__":
    fracciones_como_rectas()
    wedderburn_distancias()
