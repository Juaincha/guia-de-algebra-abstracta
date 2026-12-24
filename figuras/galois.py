"""Figuras de la sección «Teoría de Galois»."""
import math

import numpy as np
from matplotlib.patches import Circle

from estilo import AZUL, GRIS, LINEA, NARANJA, TINTA, TURQUESA, guardar, lienzo
from relaciones_de_orden import diagrama


def raices_x3_menos_2():
    fig, ax = lienzo(5.0, 4.6)
    o = (2.5, 2.3)
    u = 1.35
    r = 2 ** (1 / 3)
    ax.annotate("", xy=(o[0] + 2.1, o[1]), xytext=(o[0] - 2.1, o[1]),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.1))
    ax.annotate("", xy=(o[0], o[1] + 2.0), xytext=(o[0], o[1] - 2.0),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.1))
    ax.add_patch(Circle(o, r * u, fc="none", ec=GRIS, lw=1.2, ls=(0, (4, 3))))
    puntos = []
    for k in range(3):
        t = 2 * math.pi * k / 3
        puntos.append((o[0] + r * u * math.cos(t), o[1] + r * u * math.sin(t)))
    for k in range(3):
        a, b = puntos[k], puntos[(k + 1) % 3]
        ax.plot([a[0], b[0]], [a[1], b[1]], color=AZUL, lw=1.2, alpha=0.6)
    etiquetas = [r"$\sqrt[3]{2}$", r"$\sqrt[3]{2}\,\omega$", r"$\sqrt[3]{2}\,\omega^2$"]
    desp = [(0.12, 0.25), (0.15, 0.2), (0.15, -0.22)]
    for (x, y), et, (dx, dy) in zip(puntos, etiquetas, desp):
        ax.add_patch(Circle((x, y), 0.08, fc=NARANJA, ec="none", zorder=5))
        ax.text(x + dx, y + dy, et, ha="left", va="center", fontsize=15, color=TINTA)
    ax.text(o[0] + 2.05, o[1] - 0.22, r"$\mathrm{Re}$", ha="center", va="center",
            fontsize=12, color=TINTA)
    ax.text(o[0] - 0.3, o[1] + 1.95, r"$\mathrm{Im}$", ha="center", va="center",
            fontsize=12, color=TINTA)
    guardar(fig, "galois-raices-x3-menos-2.svg")


def titulo(ax, x, y, texto):
    ax.text(x, y, texto, ha="center", va="center", fontsize=13, color=GRIS)


def correspondencia_klein():
    fig, ax = lienzo(10.2, 4.6)
    y = [0.8, 2.15, 3.5]
    cx1, cx2, s = 2.6, 7.6, 1.6
    campos = {
        "Q": (cx1, y[0], r"$\mathbb{Q}$", 0),
        "2": (cx1 - s, y[1], r"$\mathbb{Q}(\sqrt{2})$", 1),
        "6": (cx1, y[1], r"$\mathbb{Q}(\sqrt{6})$", 1),
        "3": (cx1 + s, y[1], r"$\mathbb{Q}(\sqrt{3})$", 1),
        "L": (cx1, y[2], r"$\mathbb{Q}(\sqrt{2},\sqrt{3})$", 3),
    }
    diagrama(ax, campos, [("Q", "2"), ("Q", "6"), ("Q", "3"), ("2", "L"), ("6", "L"),
                          ("3", "L")], 1.45)
    grupos = {
        "G": (cx2, y[0], r"$V$", 0),
        "t": (cx2 - s, y[1], r"$\langle\tau\rangle$", 1),
        "st": (cx2, y[1], r"$\langle\sigma\tau\rangle$", 1),
        "s": (cx2 + s, y[1], r"$\langle\sigma\rangle$", 1),
        "e": (cx2, y[2], r"$\{\mathrm{id}\}$", 3),
    }
    diagrama(ax, grupos, [("G", "t"), ("G", "st"), ("G", "s"), ("t", "e"), ("st", "e"),
                          ("s", "e")], 1.2)
    titulo(ax, cx1, 4.2, "cuerpos")
    titulo(ax, cx2, 4.2, "subgrupos")
    guardar(fig, "galois-correspondencia-klein.svg")


def correspondencia_s3():
    fig, ax = lienzo(14.6, 5.4)
    y = [0.75, 1.9, 3.05, 4.2]
    ym = (y[1] + y[2]) / 2

    def lado(dx, etiquetas, ancho):
        c = 2.75 + dx
        nodos = {
            "abajo": (c, y[0], etiquetas[0], 0),
            "medio": (6.3 + dx, y[2], etiquetas[1], 1),
            "a": (1.05 + dx, y[2], etiquetas[2], 2),
            "b": (c, y[2], etiquetas[3], 2),
            "c": (4.45 + dx, y[2], etiquetas[4], 2),
            "arriba": (c, y[3], etiquetas[5], 3),
        }
        aristas = [("abajo", "medio"), ("abajo", "a"), ("abajo", "b"), ("abajo", "c"),
                   ("medio", "arriba"), ("a", "arriba"), ("b", "arriba"), ("c", "arriba")]
        diagrama(ax, nodos, aristas, ancho)
        return c

    c1 = lado(0, [r"$\mathbb{Q}$", r"$\mathbb{Q}(\omega)$", r"$\mathbb{Q}(\sqrt[3]{2})$",
                  r"$\mathbb{Q}(\sqrt[3]{2}\,\omega)$", r"$\mathbb{Q}(\sqrt[3]{2}\,\omega^2)$",
                  r"$\mathbb{Q}(\sqrt[3]{2},\omega)$"], 1.6)
    c2 = lado(7.45, [r"$S_3$", r"$\langle\sigma\rangle$", r"$\langle\tau\rangle$",
                    r"$\langle\sigma^2\tau\rangle$", r"$\langle\sigma\tau\rangle$",
                    r"$\{\mathrm{id}\}$"], 1.35)
    titulo(ax, c1, 4.95, "cuerpos")
    titulo(ax, c2, 4.95, "subgrupos")
    guardar(fig, "galois-correspondencia-s3.svg")


def quintica():
    fig, ax = lienzo(5.6, 4.2)
    x = np.linspace(-2.05, 2.05, 400)
    f = x ** 5 - 6 * x + 3
    o = (2.8, 2.05)
    sx, sy = 1.15, 0.055

    def p(a, b):
        return (o[0] + sx * a, o[1] + sy * b)

    ax.plot([p(-2.3, 0)[0], p(2.3, 0)[0]], [o[1], o[1]], color=LINEA, lw=1.1)
    ax.plot([o[0], o[0]], [p(0, -30)[1], p(0, 30)[1]], color=LINEA, lw=1.1)
    mask = np.abs(f) <= 32
    ax.plot(o[0] + sx * x[mask], o[1] + sy * f[mask], color=AZUL, lw=2.0)
    raices = [r.real for r in np.roots([1, 0, 0, 0, -6, 3]) if abs(r.imag) < 1e-9]
    for r in raices:
        ax.add_patch(Circle(p(r, 0), 0.07, fc=NARANJA, ec="none", zorder=5))
    for k in (-2, -1, 1, 2):
        ax.text(p(k, 0)[0], o[1] - 0.25, f"${k}$", ha="center", va="center", fontsize=11,
                color=GRIS)
    ax.text(p(1.05, 24)[0], p(1.05, 24)[1], r"$x^5-6x+3$", ha="right", va="center",
            fontsize=13, color=AZUL)
    guardar(fig, "galois-quintica.svg")


def arbol_homomorfismos():
    fig, ax = lienzo(8.2, 4.8)
    caja = dict(boxstyle="round,pad=0.35", fc="white", ec=LINEA, lw=1.1)
    x0, x1, x2 = 0.75, 3.35, 6.55
    raiz = (x0, 2.4)
    ax.text(*raiz, r"$\mathbb{Q}$", ha="center", va="center", fontsize=15, color=TINTA,
            bbox=caja)
    imagenes = [r"$\sqrt[3]{2}$", r"$\sqrt[3]{2}\,\omega$", r"$\sqrt[3]{2}\,\omega^2$"]
    ys1 = [3.95, 2.4, 0.85]
    hojas = 0
    for img, y1 in zip(imagenes, ys1):
        ax.plot([raiz[0] + 0.3, x1 - 0.72], [raiz[1], y1], color=AZUL, lw=1.3)
        ax.text(x1, y1, r"$\sqrt[3]{2}\mapsto$" + img, ha="center", va="center",
                fontsize=12, color=AZUL, bbox=caja)
        for k, w in enumerate([r"$\omega$", r"$\omega^2$"]):
            y2 = y1 + (0.38 if k == 0 else -0.38)
            ax.plot([x1 + 0.72, x2 - 0.55], [y1, y2], color=NARANJA, lw=1.3)
            ax.text(x2, y2, r"$\omega\mapsto$" + w, ha="center", va="center",
                    fontsize=12, color=NARANJA)
            hojas += 1
    ax.text(x1, 4.6, "3 opciones", ha="center", va="center", fontsize=11, color=GRIS)
    ax.text(x2, 4.6, "2 opciones para cada una", ha="center", va="center", fontsize=11,
            color=GRIS)
    guardar(fig, "galois-arbol-homomorfismos.svg")


def ciclotomico_5():
    fig, ax = lienzo(7.4, 3.9)
    c = (2.0, 1.95)
    R = 1.35
    ax.plot([c[0] - R - 0.3, c[0] + R + 0.1], [c[1], c[1]], color=GRIS, lw=0.9, zorder=0)
    ax.plot([c[0], c[0]], [c[1] - R - 0.3, c[1] + R + 0.3], color=GRIS, lw=0.9, zorder=0)
    ax.add_patch(Circle(c, R, fc="none", ec=LINEA, lw=1.2, zorder=1))
    colores = {0: TINTA, 1: AZUL, 4: AZUL, 2: NARANJA, 3: NARANJA}
    for k in range(5):
        t = 2 * math.pi * k / 5
        p = (c[0] + R * math.cos(t), c[1] + R * math.sin(t))
        ax.add_patch(Circle(p, 0.09, fc=colores[k], ec="none", zorder=3))
        et = "1" if k == 0 else (r"\zeta" if k == 1 else rf"\zeta^{k}")
        dx, dy = 0.28 * math.cos(t), 0.28 * math.sin(t)
        ax.text(p[0] + dx, p[1] + dy, rf"${et}$", fontsize=14, color=TINTA, ha="center", va="center")
    # cadena de cuerpos
    xs = 5.6
    ys = [3.15, 1.95, 0.75]
    nombres = [r"$\mathbb{Q}(\zeta)$", r"$\mathbb{Q}(\sqrt{5})$", r"$\mathbb{Q}$"]
    for y, n in zip(ys, nombres):
        ax.text(xs, y, n, fontsize=16, color=TINTA, ha="center", va="center")
    for k in range(2):
        ax.plot([xs, xs], [ys[k] - 0.28, ys[k + 1] + 0.28], color=LINEA, lw=1.4)
        ax.text(xs + 0.15, (ys[k] + ys[k + 1]) / 2, r"$2$", fontsize=13, color=TINTA, ha="left", va="center")
    ax.text(xs - 0.2, (ys[0] + ys[1]) / 2, r"$\{1,4\}$", fontsize=12, color=AZUL, ha="right", va="center")
    guardar(fig, "galois-ciclotomico-5.svg")


def frobenius_12():
    fig, ax = lienzo(10.2, 5.6)
    y = [0.8, 2.0, 3.2, 4.4]
    cx1, cx2, s = 2.7, 7.6, 1.05
    campos = {
        1: (cx1, y[0], r"$\mathbb{F}_{p}$", 0),
        2: (cx1 - s, y[1], r"$\mathbb{F}_{p^2}$", 1),
        3: (cx1 + s, y[1], r"$\mathbb{F}_{p^3}$", 1),
        4: (cx1 - s, y[2], r"$\mathbb{F}_{p^4}$", 2),
        6: (cx1 + s, y[2], r"$\mathbb{F}_{p^6}$", 2),
        12: (cx1, y[3], r"$\mathbb{F}_{p^{12}}$", 3),
    }
    aristas = [(1, 2), (1, 3), (2, 4), (2, 6), (3, 6), (4, 12), (6, 12)]
    diagrama(ax, campos, aristas, 1.05)
    grupos = {
        1: (cx2, y[0], r"$\langle F \rangle$", 0),
        2: (cx2 - s, y[1], r"$\langle F^2 \rangle$", 1),
        3: (cx2 + s, y[1], r"$\langle F^3 \rangle$", 1),
        4: (cx2 - s, y[2], r"$\langle F^4 \rangle$", 2),
        6: (cx2 + s, y[2], r"$\langle F^6 \rangle$", 2),
        12: (cx2, y[3], r"$\{\mathrm{id}\}$", 3),
    }
    diagrama(ax, grupos, aristas, 1.05)
    titulo(ax, cx1, 5.1, "cuerpos")
    titulo(ax, cx2, 5.1, "subgrupos")
    guardar(fig, "galois-frobenius-12.svg")


def discriminante_cubicas():
    fig, ax = lienzo(10.0, 4.6)

    def grafico(x0, f, xmin, xmax, titulo):
        u, v = 1.05, 0.24
        oy = 2.35
        ox = x0 + (0 - xmin) * u
        ax.annotate("", xy=(x0 + (xmax - xmin) * u + 0.15, oy), xytext=(x0 - 0.1, oy),
                    arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.0))
        ax.annotate("", xy=(ox, oy + 2.0), xytext=(ox, oy - 1.6),
                    arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.0))
        xs = np.linspace(xmin, xmax, 400)
        ys = f(xs)
        m = np.abs(ys) <= 6.5
        ax.plot(x0 + (xs[m] - xmin) * u, oy + ys[m] * v, color=AZUL, lw=2.0, zorder=3)
        raices = [r.real for r in np.roots(titulo[1]) if abs(r.imag) < 1e-9]
        for r in raices:
            ax.add_patch(Circle((x0 + (r - xmin) * u, oy), 0.07, fc=NARANJA, ec="none", zorder=4))
        ax.text(x0 + (xmax - xmin) * u / 2, 0.36, titulo[0], ha="center", va="center",
                fontsize=14, color=TINTA)

    grafico(0.55, lambda t: t ** 3 - 3 * t + 1, -2.2, 2.0,
            (r"$x^3-3x+1,\ \ \Delta=81$", [1, 0, -3, 1]))
    grafico(5.55, lambda t: t ** 3 - 2, -1.6, 2.2,
            (r"$x^3-2,\ \ \Delta=-108$", [1, 0, 0, -2]))
    guardar(fig, "galois-discriminante-cubicas.svg")


if __name__ == "__main__":
    ciclotomico_5()
    raices_x3_menos_2()
    correspondencia_klein()
    correspondencia_s3()
    quintica()
    arbol_homomorfismos()
    frobenius_12()
    discriminante_cubicas()
