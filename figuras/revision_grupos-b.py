"""Figuras de la revisión (grupo grupos-b) de la sección «Teoría de Grupos»."""
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle

from estilo import (AZUL, GRIS, GRIS_SUAVE, LINEA, MORADO, NARANJA, TINTA, TURQUESA,
                    VERDE, guardar, lienzo)


def caja(ax, x, y, texto, color, ancho=1.05, alto=0.5, tam=15):
    ax.add_patch(FancyBboxPatch((x - ancho / 2, y - alto / 2), ancho, alto,
                                boxstyle="round,pad=0,rounding_size=0.1", fc="#fdfdfd",
                                ec="none", zorder=1.9))
    ax.add_patch(FancyBboxPatch((x - ancho / 2, y - alto / 2), ancho, alto,
                                boxstyle="round,pad=0,rounding_size=0.1", fc=color, alpha=0.35,
                                ec=LINEA, lw=1.1, zorder=2))
    ax.text(x, y, texto, fontsize=tam, color=TINTA, ha="center", va="center", zorder=3)


def burnside_pares():
    """Tabla de los pares (g, x) con g fijando x, para los collares de 4 cuentas."""
    orbitas = [["BBBB"], ["NNNN"], ["NBBB", "BNBB", "BBNB", "BBBN"],
               ["BNNN", "NBNN", "NNBN", "NNNB"], ["NNBB", "BNNB", "BBNN", "NBBN"],
               ["NBNB", "BNBN"]]
    colores = [TURQUESA, TURQUESA, AZUL, VERDE, NARANJA, MORADO]
    pint = [p for o in orbitas for p in o]

    def gira(p, k):
        return p[-k:] + p[:-k] if k else p

    filas = [r"$e$", r"$r$", r"$r^2$", r"$r^3$"]
    paso = 0.62
    x0, ytop = 1.25, 3.45
    ancho = x0 + paso * 16 + 1.0
    fig, ax = lienzo(ancho, 4.35)
    # fondos de las órbitas y collares de la cabecera
    j = 0
    for o, col in zip(orbitas, colores):
        xa = x0 + paso * j
        ax.add_patch(Rectangle((xa + 0.03, 0.36), paso * len(o) - 0.06, ytop + 0.62 - 0.36,
                               fc=col, alpha=0.16, ec="none", zorder=0.5))
        j += len(o)
    for j, p in enumerate(pint):
        cx, cy = x0 + paso * (j + 0.5), ytop + 0.32
        R = 0.17
        ax.add_patch(Circle((cx, cy), R, fc="none", ec=GRIS, lw=0.9, zorder=1))
        for i, c in enumerate(p):
            ang = np.pi / 2 - i * np.pi / 2
            ax.add_patch(Circle((cx + R * np.cos(ang), cy + R * np.sin(ang)), 0.062,
                                fc=TINTA if c == "N" else "white", ec=LINEA, lw=0.8, zorder=3))
    sumas_col = []
    for i, f in enumerate(filas):
        y = ytop - 0.5 - i * 0.55
        ax.text(x0 - 0.45, y, f, ha="center", va="center", fontsize=15, color=TINTA)
        tot = 0
        for j, p in enumerate(pint):
            if gira(p, i) == p:
                tot += 1
                ax.add_patch(Circle((x0 + paso * (j + 0.5), y), 0.11, fc=TINTA, ec="none", zorder=3))
            else:
                ax.add_patch(Circle((x0 + paso * (j + 0.5), y), 0.035, fc=GRIS, ec="none", zorder=3))
        ax.text(x0 + paso * 16 + 0.5, y, rf"${tot}$", ha="center", va="center", fontsize=15,
                color=TINTA)
    for j, p in enumerate(pint):
        s = sum(1 for i in range(4) if gira(p, i) == p)
        sumas_col.append(s)
        ax.text(x0 + paso * (j + 0.5), 0.64, rf"${s}$", ha="center", va="center", fontsize=14,
                color=TINTA)
    ax.plot([x0 + paso * 16 + 0.18] * 2, [ytop - 0.25, ytop - 0.5 - 3 * 0.55 - 0.25],
            color=LINEA, lw=1.0)
    ax.plot([x0, x0 + paso * 16], [0.98, 0.98], color=LINEA, lw=1.0)
    ax.text(x0 + paso * 16 + 0.5, 0.64, r"$24$", ha="center", va="center", fontsize=15,
            color=TINTA)
    guardar(fig, "grupos-burnside-pares.svg")


def jordan_holder_diamante():
    fig, ax = lienzo(6.6, 5.0)
    G, G1, H1, K = (3.3, 4.4), (1.55, 3.05), (5.05, 3.05), (3.3, 1.7)
    E = (3.3, 0.6)
    # aristas del rombo, las paralelas del mismo color
    for (a, b, col) in [(G, G1, NARANJA), (H1, K, NARANJA), (G, H1, AZUL), (G1, K, AZUL)]:
        ax.plot([a[0], b[0]], [a[1], b[1]], color=col, lw=3.2, zorder=1, solid_capstyle="round")
    # cadenas hacia {e}
    for a in (K,):
        ax.plot([a[0], E[0]], [a[1], E[1]], color=GRIS, lw=1.3, ls=(0, (4, 3)), zorder=0.8)
    caja(ax, *G, r"$G$", AZUL, ancho=0.8)
    caja(ax, *G1, r"$G_1$", "white", ancho=0.8)
    caja(ax, *H1, r"$H_1$", "white", ancho=0.8)
    caja(ax, *K, r"$K$", "white", ancho=0.8)
    caja(ax, *E, r"$\{e\}$", AZUL, ancho=0.8)
    ax.text(1.95, 4.0, r"$G/G_1$", ha="right", va="center", fontsize=13, color=TINTA)
    ax.text(4.65, 4.0, r"$G/H_1$", ha="left", va="center", fontsize=13, color=TINTA)
    ax.text(1.55, 2.2, r"$G_1/K \cong G/H_1$", ha="center", va="center", fontsize=12,
            color=TINTA)
    ax.text(5.05, 2.2, r"$H_1/K \cong G/G_1$", ha="center", va="center", fontsize=12,
            color=TINTA)
    guardar(fig, "grupos-jordan-holder-diamante.svg")


def resoluble_s4():
    fig, ax = lienzo(6.8, 4.9)
    ys = [4.2, 3.0, 1.8, 0.65]
    nombres = [r"$S_4$", r"$A_4$", r"$V$", r"$\{e\}$"]
    ordenes = [r"$24$", r"$12$", r"$4$", r"$1$"]
    cocientes = [r"$S_4/A_4 \cong \mathbb{Z}_2$", r"$A_4/V \cong \mathbb{Z}_3$",
                 r"$V \cong \mathbb{Z}_2 \times \mathbb{Z}_2$"]
    cols = [TURQUESA, NARANJA, VERDE]
    x = 2.0
    for k in range(4):
        caja(ax, x, ys[k], nombres[k], AZUL if k in (0, 3) else "white", ancho=1.0)
        ax.text(x - 1.05, ys[k], ordenes[k], ha="right", va="center", fontsize=13,
                color=GRIS_SUAVE)
    for k in range(3):
        ax.plot([x, x], [ys[k] - 0.25, ys[k + 1] + 0.25], color=LINEA, lw=1.4, zorder=1)
        caja(ax, x + 2.35, (ys[k] + ys[k + 1]) / 2, cocientes[k], cols[k], ancho=3.0, alto=0.48,
             tam=13)
        ax.plot([x + 0.12, x + 0.85], [(ys[k] + ys[k + 1]) / 2] * 2, color=GRIS, lw=1.0,
                ls=(0, (3, 2)), zorder=1)
    guardar(fig, "grupos-resoluble-s4.svg")


def cuaterniones_ciclo():
    fig, ax = lienzo(4.4, 3.7)
    c, R = (2.2, 1.85), 1.25
    pts = {}
    for nombre, ang in [("I", 90), ("J", 90 - 120), ("K", 90 - 240)]:
        t = np.radians(ang)
        pts[nombre] = (c[0] + R * np.cos(t), c[1] + R * np.sin(t))
    orden = ["I", "J", "K", "I"]
    for a, b in zip(orden, orden[1:]):
        p, q = np.array(pts[a]), np.array(pts[b])
        ax.add_patch(FancyArrowPatch(p, q, connectionstyle="arc3,rad=-0.38", arrowstyle="-|>",
                                     mutation_scale=18, color=NARANJA, lw=2.2,
                                     shrinkA=20, shrinkB=20, zorder=2))
    for nombre, (x, y) in pts.items():
        ax.add_patch(Circle((x, y), 0.3, fc="#fdfdfd", ec="none", zorder=2.9))
        ax.add_patch(Circle((x, y), 0.3, fc=AZUL, alpha=0.35, ec=LINEA, lw=1.1, zorder=3))
        ax.text(x, y, rf"${nombre}$", ha="center", va="center", fontsize=17, color=TINTA,
                zorder=4)
    guardar(fig, "grupos-cuaterniones-ciclo.svg")


if __name__ == "__main__":
    burnside_pares()
    jordan_holder_diamante()
    resoluble_s4()
    cuaterniones_ciclo()
