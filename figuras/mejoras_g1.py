"""Figuras agregadas en la revisión final (grupo g1): lógica, grupos y anillos."""
import math

from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

from estilo import (AZUL, COLORES_CLASES, GRIS, LINEA, NARANJA, TINTA, TURQUESA, VERDE,
                    guardar, lienzo)


def caja(ax, x, y, texto, color, ancho=1.1, alto=0.52, tam=15):
    ax.add_patch(FancyBboxPatch((x - ancho / 2, y - alto / 2), ancho, alto,
                                boxstyle="round,pad=0,rounding_size=0.1", fc=color,
                                alpha=0.3, ec=LINEA, lw=1.1, zorder=2))
    ax.text(x, y, texto, fontsize=tam, color=TINTA, ha="center", va="center", zorder=3)


def flecha(ax, a, b, color, encoge=18, rad=0.0, punteada=False, lw=1.7):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=15, color=color,
                                 lw=lw, shrinkA=encoge, shrinkB=encoge,
                                 connectionstyle=f"arc3,rad={rad}",
                                 ls=(0, (4, 3)) if punteada else "-", zorder=3))


def induccion_caballos():
    """El paso inductivo falso: de k a k+1 caballos, primeros k y últimos k."""
    fig, ax = lienzo(6.8, 4.2)

    def fila(n, y):
        x0, d = 2.0, 0.95
        xs = [x0 + d * i for i in range(n)]
        k = n - 1
        for i, x in enumerate(xs):
            compartido = 1 <= i <= k - 1
            ax.add_patch(Circle((x, y), 0.3, fc=VERDE if compartido else GRIS,
                                alpha=0.45 if compartido else 0.25, ec=LINEA, lw=1.0,
                                zorder=2))
            ax.text(x, y, rf"${i + 1}$", ha="center", va="center", fontsize=14,
                    color=TINTA, zorder=3)
        # primeros k (abajo, azul) y últimos k (arriba, naranja)
        for (a, b), yy, col, s in [((0, k - 1), y - 0.48, AZUL, 1),
                                   ((1, k), y + 0.48, NARANJA, -1)]:
            xa, xb = xs[a] - 0.3, xs[b] + 0.3
            ax.plot([xa, xa, xb, xb], [yy + s * 0.12, yy, yy, yy + s * 0.12], color=col,
                    lw=2.0, zorder=1)
        ax.text(0.95, y, rf"$k+1={n}$", ha="center", va="center", fontsize=14,
                color=TINTA)

    fila(5, 2.95)
    fila(2, 1.1)
    guardar(fig, "logica-induccion-caballos.svg")


def von_dyck():
    fig, ax = lienzo(6.2, 3.9)
    s, f, p, g = (0.8, 3.0), (2.5, 3.0), (5.0, 3.0), (3.75, 0.85)
    for q, t in [(s, r"$S$"), (f, r"$F(S)$"), (p, r"$\langle S \mid R \rangle$"),
                 (g, r"$G$")]:
        ax.text(q[0], q[1], t, fontsize=17, color=TINTA, ha="center", va="center")
    flecha(ax, s, f, LINEA, encoge=20)
    flecha(ax, f, p, VERDE, encoge=30)
    ax.text(3.72, 3.3, r"$\pi$", fontsize=15, color=VERDE, ha="center", va="center")
    flecha(ax, s, g, AZUL, encoge=16, rad=0.25)
    ax.text(1.75, 1.45, r"$f$", fontsize=15, color=AZUL, ha="center", va="center")
    flecha(ax, f, g, AZUL, encoge=18)
    ax.text(3.35, 2.05, r"$\bar{f}$", fontsize=15, color=AZUL, ha="center", va="center")
    flecha(ax, p, g, NARANJA, encoge=22, punteada=True)
    ax.text(4.65, 1.95, r"$\exists !$", fontsize=15, color=NARANJA, ha="center",
            va="center")
    guardar(fig, "presentaciones-von-dyck.svg")


def orden_12_arbol():
    fig, ax = lienzo(9.4, 5.2)
    raiz = (4.6, 4.5)
    n4, n1 = (1.5, 3.3), (5.9, 3.3)
    q4, qk = (4.2, 2.1), (7.6, 2.1)
    hojas = {
        "a4": ((1.5, 0.75), r"$A_4$", NARANJA),
        "z12": ((3.3, 0.75), r"$\mathbb{Z}_{12}$", VERDE),
        "sd": ((5.1, 0.75), r"$\mathbb{Z}_3 \rtimes \mathbb{Z}_4$", NARANJA),
        "z62": ((6.75, 0.75), r"$\mathbb{Z}_6 \times \mathbb{Z}_2$", VERDE),
        "d6": ((8.45, 0.75), r"$D_6$", NARANJA),
    }

    def arista(a, b, texto=None, lado=1):
        ax.plot([a[0], b[0]], [a[1] - 0.27, b[1] + 0.27], color=LINEA, lw=1.3, zorder=1)
        if texto:
            xm, ym = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            ax.text(xm + lado * 0.12, ym, texto, fontsize=12, color=TINTA,
                    ha="left" if lado > 0 else "right", va="center")

    arista(raiz, n4)
    arista(raiz, n1)
    arista(n4, hojas["a4"][0])
    arista(n1, q4)
    arista(n1, qk)
    arista(q4, hojas["z12"][0], r"$\varphi=1$", -1)
    arista(q4, hojas["sd"][0], r"$\varphi \neq 1$", 1)
    arista(qk, hojas["z62"][0], r"$\varphi=1$", -1)
    arista(qk, hojas["d6"][0], r"$\varphi \neq 1$", 1)
    caja(ax, *raiz, r"$|G|=12$", AZUL, ancho=1.3)
    caja(ax, *n4, r"$n_3=4$", TURQUESA, ancho=1.15)
    caja(ax, *n1, r"$n_3=1$", TURQUESA, ancho=1.15)
    caja(ax, *q4, r"$Q \cong \mathbb{Z}_4$", GRIS, ancho=1.4)
    caja(ax, *qk, r"$Q \cong \mathbb{Z}_2 \times \mathbb{Z}_2$", GRIS, ancho=1.95)
    for (x, y), t, col in hojas.values():
        caja(ax, x, y, t, col, ancho=1.45 if len(t) > 12 else 0.95, tam=14)
    guardar(fig, "grupos-orden-12-arbol.svg")


def semidirecto_z7_z3():
    """Las órbitas de multiplicar por 2 en Z_7: el 0 fijo y dos ciclos de largo 3."""
    fig, ax = lienzo(6.0, 4.4)
    cero = (3.0, 3.55)
    tri = {}
    for (cx, ciclo) in [(1.55, (1, 2, 4)), (4.45, (3, 6, 5))]:
        cy, R = 1.75, 0.95
        for i, k in enumerate(ciclo):
            t = math.pi / 2 - 2 * math.pi * i / 3
            tri[k] = (cx + R * math.cos(t), cy + R * math.sin(t))
    for ciclo, col in [((1, 2, 4), AZUL), ((3, 6, 5), NARANJA)]:
        for i in range(3):
            a, b = ciclo[i], ciclo[(i + 1) % 3]
            assert (2 * a) % 7 == b
            flecha(ax, tri[a], tri[b], col, encoge=17, rad=-0.25, lw=1.6)
    ax.add_patch(FancyArrowPatch((cero[0] - 0.2, cero[1] + 0.22), (cero[0] + 0.2, cero[1] + 0.22),
                                 arrowstyle="-|>", mutation_scale=12, color=TURQUESA, lw=1.5,
                                 connectionstyle="arc3,rad=-1.6", zorder=3))
    puntos = dict(tri)
    puntos[0] = cero
    for k, (x, y) in puntos.items():
        col = TURQUESA if k == 0 else (AZUL if k in (1, 2, 4) else NARANJA)
        ax.add_patch(Circle((x, y), 0.3, fc=col, alpha=0.3, ec="none", zorder=4))
        ax.text(x, y, rf"${k}$", ha="center", va="center", fontsize=15, color=TINTA,
                zorder=5)
    ax.text(0.4, 3.85, r"$k \mapsto 2k \ \mathrm{mod}\ 7$", fontsize=14, color=TINTA,
            ha="left", va="center")
    guardar(fig, "grupos-semidirecto-z7-z3.svg")


def cociente_z12_por_4():
    fig, ax = lienzo(8.6, 4.3)
    cx, cy, R = 2.25, 2.15, 1.6
    for k in range(12):
        t = math.pi / 2 - 2 * math.pi * k / 12
        x, y = cx + R * math.cos(t), cy + R * math.sin(t)
        ax.add_patch(Circle((x, y), 0.27, fc=COLORES_CLASES[k % 4], alpha=0.45,
                            ec="none", zorder=3))
        ax.text(x, y, rf"${k}$", ha="center", va="center", fontsize=13, color=TINTA,
                zorder=4)
    ax.text(cx, cy, r"$\mathbb{Z}_{12}$", ha="center", va="center", fontsize=17,
            color=TINTA)
    flecha(ax, (4.3, 2.15), (5.3, 2.15), LINEA, encoge=2)
    ax.text(4.8, 2.45, r"$\pi$", ha="center", va="center", fontsize=15, color=TINTA)
    cx2, R2 = 6.95, 1.1
    for k in range(4):
        t = math.pi / 2 - 2 * math.pi * k / 4
        x, y = cx2 + R2 * math.cos(t), cy + R2 * math.sin(t)
        ax.add_patch(Circle((x, y), 0.32, fc=COLORES_CLASES[k], alpha=0.45, ec="none",
                            zorder=3))
        ax.text(x, y, rf"$\overline{{{k}}}$", ha="center", va="center", fontsize=14,
                color=TINTA, zorder=4)
    ax.text(cx2, cy, r"$\mathbb{Z}_{12}/\langle 4 \rangle$", ha="center", va="center",
            fontsize=13, color=TINTA)
    guardar(fig, "anillos-cociente-z12-por-4.svg")


def ideal_izquierda_columnas():
    """Matrices con segunda columna nula: estables al multiplicar por la izquierda."""
    fig, ax = lienzo(7.4, 4.0)
    c = 0.46

    def matriz(x0, yc, patron, col):
        # patron[i][j] es "*" (entrada cualquiera) o "0"
        for i in range(2):
            for j in range(2):
                x, y = x0 + j * c, yc + (0.5 - i) * c - c / 2
                lleno = patron[i][j] == "*"
                ax.add_patch(FancyBboxPatch((x + 0.03, y + 0.03), c - 0.06, c - 0.06,
                                            boxstyle="round,pad=0,rounding_size=0.05",
                                            fc=col if lleno else "white",
                                            alpha=0.35 if lleno else 1.0,
                                            ec=LINEA if not lleno else "none", lw=0.8,
                                            zorder=2))
                ax.text(x + c / 2, y + c / 2, rf"${patron[i][j]}$", ha="center",
                        va="center", fontsize=14, color=TINTA, zorder=3)

    lleno = [["*", "*"], ["*", "*"]]
    col0 = [["*", "0"], ["*", "0"]]
    for yc, (izq, ci), (der, cd), (res, cr), marca in [
            (2.85, (lleno, GRIS), (col0, AZUL), (col0, AZUL), r"$\in L$"),
            (1.15, (col0, AZUL), (lleno, GRIS), (lleno, NARANJA), r"$\notin L$")]:
        matriz(0.6, yc, izq, ci)
        ax.text(1.75, yc, r"$\cdot$", ha="center", va="center", fontsize=34, color=TINTA)
        matriz(2.1, yc, der, cd)
        ax.text(3.4, yc, r"$=$", ha="center", va="center", fontsize=18, color=TINTA)
        matriz(3.85, yc, res, cr)
        ax.text(5.2, yc, marca, ha="left", va="center", fontsize=17, color=TINTA)
    guardar(fig, "anillos-ideal-izquierda-columnas.svg")


def cadena_60():
    fig, ax = lienzo(7.6, 4.8)
    seguidos = [(60, (1.5, 4.0)), (30, (2.7, 3.0)), (15, (3.9, 2.0)), (5, (5.1, 1.0))]
    hojas = [(2, (0.9, 3.0)), (2, (2.1, 2.0)), (3, (3.3, 1.0))]
    for i in range(3):
        a = seguidos[i][1]
        for b in (hojas[i][1], seguidos[i + 1][1]):
            dx, dy = b[0] - a[0], b[1] - a[1]
            d = math.hypot(dx, dy)
            ux, uy = dx / d * 0.33, dy / d * 0.33
            ax.plot([a[0] + ux, b[0] - ux], [a[1] + uy, b[1] - uy], color=LINEA, lw=1.3,
                    zorder=1)
    assert 60 == 2 * 30 and 30 == 2 * 15 and 15 == 3 * 5
    for n, (x, y) in seguidos:
        col = NARANJA if n == 5 else AZUL
        ax.add_patch(Circle((x, y), 0.3, fc=col, alpha=0.3, ec="none", zorder=2))
        ax.text(x, y, rf"${n}$", ha="center", va="center", fontsize=15, color=TINTA,
                zorder=3)
    for n, (x, y) in hojas:
        ax.add_patch(Circle((x, y), 0.3, fc=NARANJA, alpha=0.3, ec="none", zorder=2))
        ax.text(x, y, rf"${n}$", ha="center", va="center", fontsize=15, color=TINTA,
                zorder=3)
    xi = 6.55
    for k, (n, (x, y)) in enumerate(seguidos):
        ax.plot([x + 0.4, xi - 0.55], [y, y], color=GRIS, lw=1.0, ls=(0, (2, 3)),
                zorder=1)
        ax.text(xi, y, rf"$\langle {n} \rangle$", ha="center", va="center", fontsize=16,
                color=TINTA)
        if k < 3:
            ax.text(xi, y - 0.5, r"$\subsetneq$", ha="center", va="center", fontsize=16,
                    color=TINTA, rotation=-90)
    guardar(fig, "anillos-cadena-60.svg")


if __name__ == "__main__":
    induccion_caballos()
    von_dyck()
    orden_12_arbol()
    semidirecto_z7_z3()
    cociente_z12_por_4()
    ideal_izquierda_columnas()
    cadena_60()
