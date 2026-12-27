"""Figuras agregadas en la mejora de «Álgebra Conmutativa» y «Álgebra Homológica» (grupo 4)."""
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch, Rectangle

from estilo import (AZUL, GRIS, LINEA, MORADO, NARANJA, TINTA, TURQUESA, VERDE,
                    guardar, lienzo)


def flecha(ax, p, q, color=LINEA, lw=1.6, rad=0.0, achicar=14, punteada=False, z=3):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=13, color=color, lw=lw,
                                 shrinkA=achicar, shrinkB=achicar,
                                 linestyle=(0, (4, 3)) if punteada else "-",
                                 connectionstyle=f"arc3,rad={rad}", zorder=z))


def texto(ax, p, t, tam=18, color=TINTA, **kw):
    ax.text(p[0], p[1], t, fontsize=tam, color=color, ha=kw.pop("ha", "center"),
            va=kw.pop("va", "center"), **kw)


# ---------------------------------------------------------------- Localización
def localizaciones_de_z():
    fig, ax = lienzo(6.6, 4.0)
    ax.add_patch(FancyBboxPatch((0.35, 0.35), 5.9, 3.3, boxstyle="round,pad=0,rounding_size=0.15",
                                fc="#f4f4f4", ec=LINEA, lw=1.2, zorder=1))
    texto(ax, (0.72, 3.32), r"$\mathbb{Q}$", tam=18)
    izq, der = (2.55, 2.0), (4.05, 2.0)
    ax.add_patch(Ellipse(izq, 2.75, 2.3, fc=AZUL, alpha=0.16, ec=AZUL, lw=1.4, zorder=2))
    ax.add_patch(Ellipse(der, 2.75, 2.3, fc=NARANJA, alpha=0.16, ec=NARANJA, lw=1.4, zorder=2))
    texto(ax, (1.55, 3.27), r"$\mathbb{Z}\left[\frac{1}{2}\right]$", tam=16, color=AZUL)
    texto(ax, (5.05, 3.27), r"$\mathbb{Z}_{(2)}$", tam=16, color=NARANJA)
    texto(ax, (3.3, 2.75), r"$\mathbb{Z}$", tam=15)
    # solo en Z[1/2]: denominador potencia de 2 (no 1)
    for p, t in [((1.85, 2.45), r"$\frac{3}{8}$"), ((2.15, 1.55), r"$\frac{1}{4}$"),
                 ((1.55, 1.95), r"$-\frac{5}{2}$")]:
        texto(ax, p, t, tam=15, color=TINTA)
    # en ambos: enteros
    for p, t in [((3.3, 2.15), r"$1$"), ((3.05, 1.55), r"$0$"), ((3.55, 1.55), r"$-3$")]:
        texto(ax, p, t, tam=15, color=TINTA)
    # solo en Z_(2): denominador impar (no 1)
    for p, t in [((4.75, 2.45), r"$\frac{1}{3}$"), ((4.45, 1.55), r"$\frac{5}{7}$"),
                 ((5.1, 1.95), r"$-\frac{2}{9}$")]:
        texto(ax, p, t, tam=15, color=TINTA)
    # en ninguno: denominador par que no es potencia de 2
    for p, t in [((0.75, 0.72), r"$\frac{1}{6}$"), ((3.3, 0.6), r"$\frac{5}{12}$"),
                 ((5.85, 0.72), r"$\frac{1}{10}$")]:
        texto(ax, p, t, tam=15, color=GRIS)
    guardar(fig, "conmutativa-localizaciones-de-z.svg")


# ------------------------------------------------------- Anillos noetherianos
def cadenas_de_ideales():
    fig, ax = lienzo(6.8, 4.8)
    # izquierda: ideales de Z que contienen a <12>, ordenados por inclusión (arriba = más grande)
    pos = {1: (2.0, 4.15), 2: (1.15, 3.05), 3: (2.85, 3.05), 4: (1.15, 1.95), 6: (2.85, 1.95),
           12: (2.0, 0.85)}
    aristas = [(12, 4), (12, 6), (4, 2), (6, 2), (6, 3), (2, 1), (3, 1)]
    cadena = [(12, 6), (6, 2), (2, 1)]
    for a, b in aristas:
        if (a, b) in cadena:
            flecha(ax, pos[a], pos[b], color=AZUL, lw=2.0, achicar=22)
        else:
            ax.plot([pos[a][0], pos[b][0]], [pos[a][1], pos[b][1]], color=GRIS, lw=1.2, zorder=1)
    for n, p in pos.items():
        et = r"$\mathbb{Z}$" if n == 1 else rf"$\langle {n} \rangle$"
        ax.add_patch(Circle(p, 0.3, fc=TURQUESA if (n in (12, 6, 2, 1)) else "white",
                            alpha=1.0, ec=LINEA, lw=1.1, zorder=4))
        texto(ax, p, et, tam=14, zorder=5)
    # derecha: cadena descendente infinita
    x = 5.2
    ys = [4.15, 3.2, 2.25, 1.3]
    ets = [r"$\mathbb{Z}$", r"$\langle 2 \rangle$", r"$\langle 4 \rangle$", r"$\langle 8 \rangle$"]
    for y, et in zip(ys, ets):
        ax.add_patch(Circle((x, y), 0.3, fc="white", ec=LINEA, lw=1.1, zorder=4))
        texto(ax, (x, y), et, tam=14, zorder=5)
    for y0, y1 in zip(ys, ys[1:]):
        flecha(ax, (x, y0), (x, y1), color=NARANJA, lw=2.0, achicar=22)
    texto(ax, (x, 0.55), r"$\vdots$", tam=18, color=NARANJA)
    ax.plot([3.85, 3.85], [0.45, 4.45], color="#d6d6d6", lw=1.0)
    guardar(fig, "conmutativa-cadenas-de-ideales.svg")


# --------------------------------------------- Teorema de los ceros de Hilbert
def ideales_y_ceros():
    fig, ax = lienzo(5.4, 5.1)
    filas = [4.4, 3.5, 2.6, 1.7, 0.8]
    ideales = [r"$\langle 0 \rangle$", r"$\langle xy \rangle$", r"$\langle x \rangle$",
               r"$\langle x,y \rangle$", r"$\langle 1 \rangle$"]
    xi, xd, l = 1.25, 4.05, 0.36
    for k, (y, et) in enumerate(zip(filas, ideales)):
        texto(ax, (xi, y), et, tam=17)
        flecha(ax, (2.15, y + 0.08), (3.4, y + 0.08), color=AZUL, lw=1.4, achicar=2)
        flecha(ax, (3.4, y - 0.1), (2.15, y - 0.1), color=NARANJA, lw=1.4, achicar=2)
        if k == 0:
            texto(ax, (2.78, y + 0.3), r"$V$", tam=15, color=AZUL)
            texto(ax, (2.78, y - 0.36), r"$I$", tam=15, color=NARANJA)
        if k < 4:
            # recuadro con los ejes en gris y el conjunto en turquesa
            ax.add_patch(Rectangle((xd - l, y - l), 2 * l, 2 * l, fc="white", ec="#cfcfcf", lw=1.0,
                                   zorder=1))
            ax.plot([xd - l, xd + l], [y, y], color="#d0d0d0", lw=0.9, zorder=2)
            ax.plot([xd, xd], [y - l, y + l], color="#d0d0d0", lw=0.9, zorder=2)
        if k == 0:
            ax.add_patch(Rectangle((xd - l, y - l), 2 * l, 2 * l, fc=TURQUESA, alpha=0.55,
                                   ec="none", zorder=3))
        elif k == 1:
            ax.plot([xd - l, xd + l], [y, y], color=AZUL, lw=2.4, zorder=3)
            ax.plot([xd, xd], [y - l, y + l], color=AZUL, lw=2.4, zorder=3)
        elif k == 2:
            ax.plot([xd, xd], [y - l, y + l], color=AZUL, lw=2.4, zorder=3)
        elif k == 3:
            ax.add_patch(Circle((xd, y), 0.07, fc=AZUL, zorder=4))
        else:
            texto(ax, (xd, y), r"$\emptyset$", tam=19)
    for y0, y1 in zip(filas, filas[1:]):
        ym = (y0 + y1) / 2
        texto(ax, (xi, ym), r"$\subseteq$", tam=17, color=LINEA, rotation=-90)
        texto(ax, (xd + 0.62, ym), r"$\supseteq$", tam=17, color=LINEA, rotation=-90)
    guardar(fig, "conmutativa-ideales-y-ceros.svg")


# ------------------------------------------------------------- Los funtores Ext
def ext_escalera():
    fig, ax = lienzo(8.0, 4.2)
    xs = [0.75, 2.35, 4.15, 5.95, 7.3]
    yt, yb = 3.25, 1.35
    arriba = [r"$P_2$", r"$P_1$", r"$P_0$", r"$C$", r"$0$"]
    abajo = [r"$0$", r"$A$", r"$B$", r"$C$", r"$0$"]
    for x, a, b in zip(xs, arriba, abajo):
        texto(ax, (x, yt), a, tam=19)
        texto(ax, (x, yb), b, tam=19)
    for (x0, x1), et in zip(zip(xs, xs[1:]), [r"$d_2$", r"$d_1$", r"$\varepsilon$", None]):
        flecha(ax, (x0, yt), (x1, yt), color=LINEA, lw=1.4, achicar=16)
        if et:
            texto(ax, ((x0 + x1) / 2, yt + 0.3), et, tam=15)
    for (x0, x1), et, col in zip(zip(xs, xs[1:]), [None, r"$f$", r"$g$", None],
                                 [LINEA, LINEA, LINEA, LINEA]):
        flecha(ax, (x0, yb), (x1, yb), color=col, lw=1.4, achicar=16)
        if et:
            texto(ax, ((x0 + x1) / 2, yb + 0.3), et, tam=15)
    # verticales
    flecha(ax, (xs[1], yt), (xs[1], yb), color=AZUL, lw=1.8, achicar=16)
    texto(ax, (xs[1] - 0.3, (yt + yb) / 2), r"$\beta$", tam=16, color=AZUL)
    flecha(ax, (xs[2], yt), (xs[2], yb), color=NARANJA, lw=1.8, achicar=16)
    texto(ax, (xs[2] + 0.3, (yt + yb) / 2 + 0.35), r"$\alpha$", tam=16, color=NARANJA)
    for dx in (-0.045, 0.045):
        ax.plot([xs[3] + dx, xs[3] + dx], [yt - 0.3, yb + 0.3], color=LINEA, lw=1.3)
    # h: P_0 -> A y s: C -> B, punteadas
    flecha(ax, (xs[2], yt), (xs[1], yb), color=MORADO, lw=1.6, achicar=17, punteada=True)
    texto(ax, (3.5, 2.0), r"$h$", tam=16, color=MORADO)
    flecha(ax, (xs[3], yb), (xs[2], yb), color=VERDE, lw=1.6, achicar=16, punteada=True, rad=-0.55)
    texto(ax, ((xs[2] + xs[3]) / 2, yb - 0.75), r"$s$", tam=16, color=VERDE)
    guardar(fig, "homologica-ext-escalera.svg")


# --------------------------------------------------------- Módulos inyectivos
def extension_inyectivo():
    fig, ax = lienzo(5.0, 3.6)
    Z, A, B, I = (0.75, 0.9), (1.9, 0.9), (4.1, 0.9), (1.9, 2.85)
    for p, et in [(Z, r"$0$"), (A, r"$A$"), (B, r"$B$"), (I, r"$I$")]:
        texto(ax, p, et, tam=19)
    flecha(ax, Z, A, color=LINEA, lw=1.4)
    flecha(ax, A, B, color=NARANJA, lw=1.7)
    flecha(ax, A, I, color=AZUL, lw=1.7)
    flecha(ax, B, I, color=TINTA, lw=1.5, punteada=True)
    texto(ax, (1.65, 1.9), r"$\varphi$", tam=16, color=AZUL, ha="right")
    texto(ax, (3.0, 0.62), r"$f$", tam=16, color=NARANJA)
    texto(ax, (3.15, 2.1), r"$\psi$", tam=16, ha="left")
    guardar(fig, "homologica-extension-inyectivo.svg")


# --------------------------------------------------------- Producto tensorial
def propiedad_tensorial():
    fig, ax = lienzo(5.0, 3.6)
    MN, T, P = (1.2, 2.85), (3.9, 2.85), (3.9, 0.85)
    texto(ax, MN, r"$M \times N$", tam=19)
    texto(ax, T, r"$M \otimes N$", tam=19)
    texto(ax, P, r"$P$", tam=19)
    flecha(ax, (MN[0] + 0.55, MN[1]), (T[0] - 0.6, T[1]), color=LINEA, lw=1.5, achicar=4)
    texto(ax, (2.55, 3.13), r"$\otimes$", tam=15)
    flecha(ax, (MN[0] + 0.2, MN[1] - 0.25), P, color=AZUL, lw=1.7, achicar=12)
    texto(ax, (2.3, 1.55), r"$\beta$", tam=17, color=AZUL)
    flecha(ax, (T[0], T[1] - 0.2), P, color=TINTA, lw=1.5, achicar=12, punteada=True)
    texto(ax, (4.15, 1.9), r"$\bar{\beta}$", tam=17, ha="left")
    guardar(fig, "homologica-propiedad-tensorial.svg")


def base_tensorial():
    fig, ax = lienzo(7.9, 3.6)
    # izquierda: base de la suma directa, 2 + 3 vectores
    texto(ax, (1.75, 3.15), r"$\mathbb{R}^2 \oplus \mathbb{R}^3$", tam=17)
    for k, y in enumerate([2.3, 1.55]):
        ax.add_patch(FancyBboxPatch((0.55, y - 0.25), 0.8, 0.5, boxstyle="round,pad=0,rounding_size=0.08",
                                    fc=AZUL, alpha=0.22, ec="none"))
        texto(ax, (0.95, y), rf"$e_{k + 1}$", tam=16)
    for k, y in enumerate([2.55, 1.9, 1.25]):
        ax.add_patch(FancyBboxPatch((2.15, y - 0.25), 0.8, 0.5, boxstyle="round,pad=0,rounding_size=0.08",
                                    fc=NARANJA, alpha=0.22, ec="none"))
        texto(ax, (2.55, y), rf"$e^{{\prime}}_{k + 1}$", tam=16)
    texto(ax, (1.75, 0.55), r"$2+3=5$", tam=16)
    ax.plot([3.45, 3.45], [0.4, 3.35], color="#d6d6d6", lw=1.0)
    # derecha: base del producto tensorial, tabla de 2 x 3
    texto(ax, (5.59, 3.15), r"$\mathbb{R}^2 \otimes \mathbb{R}^3$", tam=17)
    x0, y0, cx, cy = 3.75, 2.75, 0.92, 0.6
    for j in range(3):
        ax.add_patch(FancyBboxPatch((x0 + cx * (j + 1) + 0.06, y0 - cy + 0.06), cx - 0.12, cy - 0.12,
                                    boxstyle="round,pad=0,rounding_size=0.06", fc=NARANJA, alpha=0.22,
                                    ec="none"))
        texto(ax, (x0 + cx * (j + 1.5), y0 - cy / 2), rf"$e^{{\prime}}_{j + 1}$", tam=15)
    for i in range(2):
        ax.add_patch(FancyBboxPatch((x0 + 0.06, y0 - cy * (i + 2) + 0.06), cx - 0.12, cy - 0.12,
                                    boxstyle="round,pad=0,rounding_size=0.06", fc=AZUL, alpha=0.22,
                                    ec="none"))
        texto(ax, (x0 + cx / 2, y0 - cy * (i + 1.5)), rf"$e_{i + 1}$", tam=15)
        for j in range(3):
            ax.add_patch(FancyBboxPatch((x0 + cx * (j + 1) + 0.06, y0 - cy * (i + 2) + 0.06), cx - 0.12,
                                        cy - 0.12, boxstyle="round,pad=0,rounding_size=0.06",
                                        fc=TURQUESA, alpha=0.3, ec="none"))
            texto(ax, (x0 + cx * (j + 1.5), y0 - cy * (i + 1.5)), rf"$e_{i + 1} \otimes e^{{\prime}}_{j + 1}$",
                  tam=12)
    ax.plot([x0, x0 + 4 * cx], [y0 - cy, y0 - cy], color=LINEA, lw=1.3)
    ax.plot([x0 + cx, x0 + cx], [y0, y0 - 3 * cy], color=LINEA, lw=1.3)
    texto(ax, (5.59, 0.55), r"$2 \cdot 3=6$", tam=16)
    guardar(fig, "homologica-base-tensorial.svg")


# ---------------------------------------------- Sucesiones exactas que se parten
def seccion_y_retraccion():
    fig, ax = lienzo(7.0, 2.6)
    y = 1.65
    xs = [0.65, 2.15, 3.65, 5.15, 6.4]
    for x, et in zip(xs, [r"$0$", r"$A$", r"$B$", r"$C$", r"$0$"]):
        texto(ax, (x, y), et, tam=19)
    flecha(ax, (xs[0], y), (xs[1], y), color=LINEA, lw=1.4, achicar=15)
    flecha(ax, (xs[1], y), (xs[2], y), color=AZUL, lw=1.7, achicar=15)
    flecha(ax, (xs[2], y), (xs[3], y), color=NARANJA, lw=1.7, achicar=15)
    flecha(ax, (xs[3], y), (xs[4], y), color=LINEA, lw=1.4, achicar=15)
    texto(ax, ((xs[1] + xs[2]) / 2, y + 0.3), r"$f$", tam=16, color=AZUL)
    texto(ax, ((xs[2] + xs[3]) / 2, y + 0.3), r"$g$", tam=16, color=NARANJA)
    flecha(ax, (xs[2], y - 0.1), (xs[1], y - 0.1), color=MORADO, lw=1.6, achicar=15, punteada=True,
           rad=-0.6)
    flecha(ax, (xs[3], y - 0.1), (xs[2], y - 0.1), color=VERDE, lw=1.6, achicar=15, punteada=True,
           rad=-0.6)
    texto(ax, ((xs[1] + xs[2]) / 2, y - 0.85), r"$r$", tam=16, color=MORADO)
    texto(ax, ((xs[2] + xs[3]) / 2, y - 0.85), r"$s$", tam=16, color=VERDE)
    guardar(fig, "homologica-seccion-y-retraccion.svg")


if __name__ == "__main__":
    localizaciones_de_z()
    cadenas_de_ideales()
    ideales_y_ceros()
    ext_escalera()
    extension_inyectivo()
    propiedad_tensorial()
    base_tensorial()
    seccion_y_retraccion()
