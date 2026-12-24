"""Figuras de la sección «Teoría de Cuerpos»."""
import math

from matplotlib.patches import Arc, Circle, FancyArrowPatch, FancyBboxPatch, Polygon

from estilo import (AZUL, GRIS, LINEA, MORADO, NARANJA, TINTA, TURQUESA, VERDE,
                    guardar, lienzo)
from relaciones_de_orden import diagrama


def flecha(ax, a, b, color, lw=2.0):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=16,
                                 color=color, lw=lw, shrinkA=0, shrinkB=0, zorder=4))


def ejes(ax, o, xmin, xmax, ymin, ymax, u, etiquetas=True):
    ax.annotate("", xy=(o[0] + u * xmax, o[1]), xytext=(o[0] + u * xmin, o[1]),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.1))
    ax.annotate("", xy=(o[0], o[1] + u * ymax), xytext=(o[0], o[1] + u * ymin),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.1))


def c_como_plano():
    fig, ax = lienzo(5.6, 4.4)
    u = 1.05
    o = (0.9, 0.8)

    def p(x, y):
        return (o[0] + u * x, o[1] + u * y)

    ejes(ax, o, -0.4, 4.2, -0.4, 3.0, u)
    ax.text(*p(4.15, -0.25), r"$\mathrm{Re}$", ha="center", va="center", fontsize=13,
            color=TINTA)
    ax.text(*p(-0.3, 2.95), r"$\mathrm{Im}$", ha="center", va="center", fontsize=13,
            color=TINTA)
    # cuadrícula tenue
    for k in range(1, 4):
        ax.plot([p(k, 0)[0], p(k, 2.6)[0]], [p(k, 0)[1], p(k, 2.6)[1]], color="#ececec",
                lw=0.8, zorder=1)
    for k in range(1, 3):
        ax.plot([p(0, k)[0], p(3.8, k)[0]], [p(0, k)[1], p(3.8, k)[1]], color="#ececec",
                lw=0.8, zorder=1)
    # 3·1 y luego 2·i, en línea punteada
    ax.plot([p(0, 0)[0], p(3, 0)[0]], [p(0, 0)[1], p(3, 0)[1]], color=NARANJA, lw=1.4,
            ls=(0, (4, 3)), zorder=2)
    ax.plot([p(3, 0)[0], p(3, 2)[0]], [p(3, 0)[1], p(3, 2)[1]], color=NARANJA, lw=1.4,
            ls=(0, (4, 3)), zorder=2)
    ax.text(*p(1.5, -0.25), r"$3\cdot 1$", ha="center", va="center", fontsize=13,
            color=NARANJA)
    ax.text(*p(3.3, 1.0), r"$2\cdot i$", ha="left", va="center", fontsize=13,
            color=NARANJA)
    # base
    flecha(ax, p(0, 0), p(1, 0), AZUL, 2.4)
    flecha(ax, p(0, 0), p(0, 1), AZUL, 2.4)
    ax.text(*p(0.55, 0.22), r"$1$", ha="center", va="center", fontsize=14, color=AZUL)
    ax.text(*p(-0.22, 0.55), r"$i$", ha="center", va="center", fontsize=14, color=AZUL)
    # el vector 3+2i
    flecha(ax, p(0, 0), p(3, 2), NARANJA, 2.2)
    ax.add_patch(Circle(p(3, 2), 0.06, fc=NARANJA, ec="none", zorder=5))
    ax.text(*p(3.1, 2.25), r"$3+2i$", ha="left", va="center", fontsize=14, color=NARANJA)
    guardar(fig, "cuerpos-c-como-plano.svg")


def torre():
    fig, ax = lienzo(6.6, 4.4)
    y = [0.75, 2.2, 3.65]
    nodos = {
        "Q": (3.3, y[0], r"$\mathbb{Q}$", 0),
        "2": (1.35, y[1], r"$\mathbb{Q}(\sqrt{2})$", 1),
        "6": (3.3, y[1], r"$\mathbb{Q}(\sqrt{6})$", 1),
        "3": (5.25, y[1], r"$\mathbb{Q}(\sqrt{3})$", 1),
        "L": (3.3, y[2], r"$\mathbb{Q}(\sqrt{2},\sqrt{3})$", 3),
    }
    aristas = [("Q", "2"), ("Q", "6"), ("Q", "3"), ("2", "L"), ("6", "L"), ("3", "L")]
    diagrama(ax, nodos, aristas, 1.45)
    for a, b in aristas:
        xa, ya = nodos[a][0], nodos[a][1]
        xb, yb = nodos[b][0], nodos[b][1]
        xm, ym = (xa + xb) / 2, (ya + yb) / 2
        dx = -0.16 if xb < xa or (xb == xa and False) else 0.16
        if xa == xb:
            dx = 0.16
        ax.text(xm + dx, ym, r"$2$", ha="center", va="center", fontsize=13, color=GRIS)
    guardar(fig, "cuerpos-torre-raiz-2-raiz-3.svg")


def raiz_con_compas():
    a = 3.0
    fig, ax = lienzo(6.2, 3.6)
    u = 1.15
    o = (1.85, 0.75)

    def p(x, y):
        return (o[0] + u * x, o[1] + u * y)

    ax.plot([p(-1.4, 0)[0], p(a + 0.4, 0)[0]], [o[1], o[1]], color=LINEA, lw=1.1)
    c = (a - 1) / 2
    r = (a + 1) / 2
    ax.add_patch(Arc(p(c, 0), 2 * r * u, 2 * r * u, theta1=0, theta2=180, color=AZUL,
                     lw=1.6))
    h = math.sqrt(a)
    tri = [p(-1, 0), p(a, 0), p(0, h)]
    ax.add_patch(Polygon(tri, closed=True, fc=TURQUESA, alpha=0.15, ec=GRIS, lw=1.2))
    ax.plot([p(0, 0)[0], p(0, h)[0]], [p(0, 0)[1], p(0, h)[1]], color=NARANJA, lw=2.4)
    for x, t in [(-1, r"$-1$"), (0, r"$0$"), (a, r"$a$")]:
        ax.add_patch(Circle(p(x, 0), 0.05, fc=TINTA, ec="none", zorder=5))
        ax.text(*p(x, -0.25), t, ha="center", va="center", fontsize=13, color=TINTA)
    ax.add_patch(Circle(p(c, 0), 0.04, fc=AZUL, ec="none", zorder=5))
    ax.add_patch(Circle(p(0, h), 0.06, fc=NARANJA, ec="none", zorder=5))
    ax.text(p(0, h / 2)[0] + 0.12, p(0, h / 2)[1], r"$\sqrt{a}$", ha="left", va="center",
            fontsize=15, color=NARANJA)
    ax.text(*p(-0.5, 0.18), r"$1$", ha="center", va="center", fontsize=12, color=GRIS)
    ax.text(*p(a / 2, 0.18), r"$a$", ha="center", va="center", fontsize=12, color=GRIS)
    # ángulo recto en el vértice superior
    guardar(fig, "cuerpos-raiz-con-compas.svg")


def trisecar():
    fig, ax = lienzo(5.0, 4.0)
    u = 2.7
    o = (0.75, 0.7)

    def p(x, y):
        return (o[0] + u * x, o[1] + u * y)

    ax.plot([o[0] - 0.1, o[0] + u * 1.25], [o[1], o[1]], color=LINEA, lw=1.1)
    ax.add_patch(Arc(o, 2 * u, 2 * u, theta1=-3, theta2=93, color=GRIS, lw=1.2))
    for ang, col in [(60, AZUL), (20, NARANJA)]:
        t = math.radians(ang)
        ax.plot([o[0], p(math.cos(t), math.sin(t))[0]],
                [o[1], p(math.cos(t), math.sin(t))[1]], color=col, lw=2.0)
        ax.add_patch(Circle(p(math.cos(t), math.sin(t)), 0.05, fc=col, ec="none",
                            zorder=5))
    ax.add_patch(Arc(o, 1.5, 1.5, theta1=0, theta2=60, color=AZUL, lw=1.4))
    ax.add_patch(Arc(o, 1.05, 1.05, theta1=0, theta2=20, color=NARANJA, lw=1.6))
    ax.text(o[0] + 0.95, o[1] + 0.62, r"$60^\circ$", ha="center", va="center", fontsize=13,
            color=AZUL)
    ax.text(o[0] + 0.92, o[1] + 0.17, r"$20^\circ$", ha="center", va="center", fontsize=12,
            color=NARANJA)
    t = math.radians(20)
    q = p(math.cos(t), math.sin(t))
    ax.plot([q[0], q[0]], [q[1], o[1]], color=NARANJA, lw=1.2, ls=(0, (4, 3)))
    ax.plot([o[0], q[0]], [o[1], o[1]], color=NARANJA, lw=3.0, alpha=0.7)
    ax.text((o[0] + q[0]) / 2, o[1] - 0.22, r"$\cos 20^\circ$", ha="center", va="center",
            fontsize=13, color=NARANJA)
    t6 = math.radians(60)
    q6 = p(math.cos(t6), math.sin(t6))
    ax.text(q6[0] + 0.12, q6[1] + 0.1, r"$\left(\frac{1}{2},\frac{\sqrt{3}}{2}\right)$",
            ha="left", va="center", fontsize=12, color=AZUL)
    ax.text(*p(1.0, -0.08), r"$1$", ha="center", va="center", fontsize=12, color=GRIS)
    guardar(fig, "cuerpos-trisecar-60.svg")


def f9_ciclico():
    etiquetas = [r"$1$", r"$1+i$", r"$2i$", r"$1+2i$", r"$2$", r"$2+2i$", r"$i$",
                 r"$2+i$"]
    fig, ax = lienzo(5.2, 5.2)
    cx, cy, R = 2.6, 2.6, 1.85
    pos = []
    for k in range(8):
        t = math.pi / 2 - 2 * math.pi * k / 8
        pos.append((cx + R * math.cos(t), cy + R * math.sin(t)))
    for k in range(8):
        a, b = pos[k], pos[(k + 1) % 8]
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=13,
                                     color=NARANJA, lw=1.4, shrinkA=24, shrinkB=24,
                                     connectionstyle="arc3,rad=-0.18", zorder=2))
    colores = [TURQUESA, AZUL, AZUL, AZUL, VERDE, AZUL, AZUL, AZUL]
    for (x, y), et, col in zip(pos, etiquetas, colores):
        ax.add_patch(Circle((x, y), 0.4, fc=col, alpha=0.3, ec="none", zorder=3))
        ax.text(x, y, et, ha="center", va="center", fontsize=13, color=TINTA, zorder=4)
    ax.text(cx, cy, r"$\cdot(1+i)$", ha="center", va="center", fontsize=14,
            color=NARANJA)
    guardar(fig, "cuerpos-f9-ciclico.svg")


def f16_por_polinomio():
    """Los 16 elementos de F_16, agrupados por su polinomio mínimo sobre Z_2.

    gamma es raíz de x^4+x+1. Las flechas son a -> a^2 (Frobenius).
    """
    fig, ax = lienzo(10.4, 6.4)

    def caja(x0, y0, w, h, col, texto):
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=0.15",
                                    fc=col, alpha=0.12, ec=col, lw=1.2, zorder=1))
        ax.text(x0 + w / 2, y0 - 0.28, texto, ha="center", va="center", fontsize=13,
                color=TINTA)

    def nodo(x, y, et, col):
        ax.add_patch(Circle((x, y), 0.34, fc=col, alpha=0.3, ec="none", zorder=3))
        ax.text(x, y, et, ha="center", va="center", fontsize=14, color=TINTA, zorder=4)

    def ciclo(pos, col):
        n = len(pos)
        for k in range(n):
            a, b = pos[k], pos[(k + 1) % n]
            rad = -0.25 if n > 2 else -0.5
            ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=12,
                                         color=col, lw=1.3, shrinkA=19, shrinkB=19,
                                         connectionstyle=f"arc3,rad={rad}", zorder=2))

    # fila de arriba: grados 1, 1 y 2
    yt = 4.75
    caja(0.55, yt - 0.7, 1.4, 1.4, TURQUESA, r"$x$")
    nodo(1.25, yt, r"$0$", TURQUESA)
    caja(2.45, yt - 0.7, 1.4, 1.4, TURQUESA, r"$x+1$")
    nodo(3.15, yt, r"$1$", TURQUESA)
    caja(4.35, yt - 0.7, 2.6, 1.4, VERDE, r"$x^2+x+1$")
    p2 = [(4.95, yt), (6.35, yt)]
    for (x, y), et in zip(p2, [r"$\gamma^5$", r"$\gamma^{10}$"]):
        nodo(x, y, et, VERDE)
    ciclo(p2, VERDE)

    # fila de abajo: tres polinomios de grado 4
    yb = 1.75
    grupos = [
        (0.55, AZUL, r"$x^4+x+1$", [1, 2, 4, 8]),
        (3.85, NARANJA, r"$x^4+x^3+x^2+x+1$", [3, 6, 12, 9]),
        (7.15, MORADO, r"$x^4+x^3+1$", [7, 14, 13, 11]),
    ]
    for x0, col, texto, exps in grupos:
        caja(x0, yb - 1.1, 2.7, 2.2, col, texto)
        cx = x0 + 1.35
        d = 0.68
        pos = [(cx - d, yb + 0.55), (cx + d, yb + 0.55), (cx + d, yb - 0.55),
               (cx - d, yb - 0.55)]
        for (x, y), e in zip(pos, exps):
            nodo(x, y, r"$\gamma$" if e == 1 else r"$\gamma^{%d}$" % e, col)
        ciclo(pos, col)

    ax.text(8.6, 4.75, r"$a \mapsto a^2$", ha="center", va="center", fontsize=16,
            color=GRIS)
    guardar(fig, "cuerpos-f16-polinomios.svg")


def numeros_algebraicos():
    fig, ax = lienzo(5.6, 5.0)
    y = [0.75, 1.95, 3.15, 4.35]
    nodos = {
        "Q": (2.8, y[0], r"$\mathbb{Q}$", 0),
        "r2": (1.6, y[1], r"$\mathbb{Q}(\sqrt{2})$", 1),
        "i": (4.0, y[1], r"$\mathbb{Q}(i)$", 1),
        "AR": (1.6, y[2], r"$\overline{\mathbb{Q}} \cap \mathbb{R}$", 2),
        "A": (4.0, y[2], r"$\overline{\mathbb{Q}}$", 2),
        "R": (1.6, y[3], r"$\mathbb{R}$", 3),
        "C": (4.0, y[3], r"$\mathbb{C}$", 3),
    }
    aristas = [("Q", "r2"), ("Q", "i"), ("r2", "AR"), ("i", "A"), ("AR", "A"), ("AR", "R"),
               ("A", "C"), ("R", "C")]
    diagrama(ax, nodos, aristas, 1.45)
    guardar(fig, "cuerpos-numeros-algebraicos.svg")


def liouville():
    from math import factorial
    from matplotlib.patches import Rectangle
    fig, ax = lienzo(10.4, 2.3)
    n = 40
    unos = {factorial(k) for k in range(1, 5)}
    w = 0.235
    x0, y0 = 0.5, 0.95
    ax.text(x0 - 0.08, y0 + w / 2, r"$0{,}$", ha="right", va="center", fontsize=14, color=TINTA)
    for i in range(1, n + 1):
        x = x0 + (i - 1) * w
        es = i in unos
        ax.add_patch(Rectangle((x, y0), w, w, fc=NARANJA if es else "white", alpha=0.85 if es else 1,
                               ec=GRIS, lw=0.8))
        ax.text(x + w / 2, y0 + w / 2, "1" if es else "0", ha="center", va="center",
                fontsize=10, color=TINTA)
        if es:
            ax.text(x + w / 2, y0 - 0.25, rf"${i}$", ha="center", va="center", fontsize=11,
                    color=TINTA)
    ax.text(x0 + n * w + 0.12, y0 + w / 2, r"$\ldots$", ha="left", va="center", fontsize=14,
            color=TINTA)
    ax.text(x0 + n * w / 2, 1.75, r"$L=10^{-1!}+10^{-2!}+10^{-3!}+10^{-4!}+\cdots$",
            ha="center", va="center", fontsize=14, color=TINTA)
    guardar(fig, "cuerpos-liouville.svg")


def dalembert():
    import numpy as np
    fig, ax = lienzo(8.0, 4.4)
    o = (1.2, 2.2)
    u = 2.2
    ejes(ax, o, -0.3, 2.85, -0.85, 0.9, u)
    ax.text(o[0] + u * 2.85, o[1] - 0.3, r"$\mathrm{Re}$", ha="center", va="center", fontsize=13,
            color=GRIS)
    ax.text(o[0] - 0.35, o[1] + u * 0.9, r"$\mathrm{Im}$", ha="center", va="center",
            fontsize=13, color=GRIS)
    ph = np.linspace(0, 2 * np.pi, 400)
    w = 0.3 * np.exp(1j * ph)
    f = 2 - 2 * w + w ** 3
    ax.plot(o[0] + u * f.real, o[1] + u * f.imag, color=NARANJA, lw=2.2)
    def P(z):
        return (o[0] + u * z.real, o[1] + u * z.imag)
    ax.add_patch(Circle(P(0j), 0.07, fc=TINTA, ec="none", zorder=5))
    ax.text(o[0] - 0.2, o[1] - 0.3, "$0$", ha="center", va="center", fontsize=14, color=TINTA)
    ax.add_patch(Circle(P(2 + 0j), 0.07, fc=AZUL, ec="none", zorder=5))
    ax.text(*P(2.06 + 0.16j), r"$f(0)=2$", ha="left", va="center", fontsize=14, color=AZUL)
    z1 = 2 - 0.6 + 0.027
    ax.add_patch(Circle(P(z1 + 0j), 0.07, fc=NARANJA, ec="none", zorder=5))
    flecha(ax, P(1.96 + 0j), P(z1 + 0.05 + 0j), AZUL, lw=1.8)
    ax.text(*P(z1 - 0.05 - 0.22j), r"$f(0.3)$", ha="right", va="center", fontsize=14,
            color=NARANJA)
    guardar(fig, "cuerpos-dalembert.svg")


def raices_conjugadas():
    import numpy as np
    fig, ax = lienzo(6.0, 5.0)
    o = (3.0, 2.5)
    u = 1.55
    ejes(ax, o, -1.45, 1.6, -1.45, 1.45, u)
    raices = np.roots([1, 0, 0, 0, -1, -1])
    for r in raices:
        x, y = o[0] + u * r.real, o[1] + u * r.imag
        if abs(r.imag) < 1e-9:
            ax.add_patch(Circle((x, y), 0.09, fc=AZUL, ec="none", zorder=5))
        else:
            ax.add_patch(Circle((x, y), 0.09, fc=NARANJA, ec="none", zorder=5))
            if r.imag > 0:
                ax.plot([x, x], [y, o[1] - u * r.imag], color=NARANJA, lw=1.2, ls=(0, (3, 3)),
                        zorder=2)
    ax.text(o[0] + u * 1.17, o[1] - 0.3, r"$1.17$", ha="center", va="center", fontsize=13,
            color=AZUL)
    ax.text(o[0] + u * 1.6, o[1] - 0.25, r"$\mathbb{R}$", ha="center", va="center",
            fontsize=13, color=GRIS)
    guardar(fig, "cuerpos-raices-conjugadas.svg")


if __name__ == "__main__":
    c_como_plano()
    torre()
    raiz_con_compas()
    trisecar()
    f9_ciclico()
    f16_por_polinomio()
    numeros_algebraicos()
    liouville()
    dalembert()
    raices_conjugadas()
