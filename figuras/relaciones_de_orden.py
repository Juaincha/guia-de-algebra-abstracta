"""Figuras de «Relaciones de orden»."""
from matplotlib.patches import FancyBboxPatch

from estilo import AZUL, LINEA, NARANJA, TINTA, TURQUESA, VERDE, guardar, lienzo

NIVELES = [TURQUESA, AZUL, VERDE, NARANJA]


def nodo(ax, x, y, texto, color, w):
    h = 0.5
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.12",
                                fc="white", ec="none", zorder=2))
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.12",
                                fc=color, alpha=0.35, ec="none", zorder=3))
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.12",
                                fill=False, ec=color, lw=2, zorder=4))
    ax.text(x, y, texto, ha="center", va="center", fontsize=16, color=TINTA, zorder=5)


def diagrama(ax, nodos, aristas, ancho_nodo):
    for u, v in aristas:
        (x1, y1, _, _), (x2, y2, _, _) = nodos[u], nodos[v]
        ax.plot([x1, x2], [y1, y2], color=LINEA, lw=1.6, zorder=1)
    for x, y, texto, nivel in nodos.values():
        nodo(ax, x, y, texto, NIVELES[nivel], ancho_nodo)


def hasse():
    fig, ax = lienzo(9.6, 5.2)
    y = [1.35, 2.45, 3.55, 4.65]
    # divisores de 12 con «divide a»
    cx = 2.4
    div = {
        1: (cx, y[0], "$1$", 0),
        2: (cx - 0.9, y[1], "$2$", 1), 3: (cx + 0.9, y[1], "$3$", 1),
        4: (cx - 0.9, y[2], "$4$", 2), 6: (cx + 0.9, y[2], "$6$", 2),
        12: (cx, y[3], "$12$", 3),
    }
    diagrama(ax, div, [(1, 2), (1, 3), (2, 4), (2, 6), (3, 6), (4, 12), (6, 12)], 0.62)
    ax.text(cx, 0.5, r"$(\{1,2,3,4,6,12\},\ \mid\ )$", ha="center", va="center",
            fontsize=17, color=TINTA)
    # subconjuntos de {a,b,c} con la inclusión
    cx = 6.9
    sub = {
        "": (cx, y[0], r"$\emptyset$", 0),
        "a": (cx - 1.5, y[1], r"$\{a\}$", 1), "b": (cx, y[1], r"$\{b\}$", 1),
        "c": (cx + 1.5, y[1], r"$\{c\}$", 1),
        "ab": (cx - 1.5, y[2], r"$\{a,b\}$", 2), "ac": (cx, y[2], r"$\{a,c\}$", 2),
        "bc": (cx + 1.5, y[2], r"$\{b,c\}$", 2),
        "abc": (cx, y[3], r"$\{a,b,c\}$", 3),
    }
    aristas = [(u, v) for u in sub for v in sub
               if len(v) == len(u) + 1 and set(u) <= set(v)]
    diagrama(ax, sub, aristas, 1.12)
    ax.text(cx, 0.5, r"$(\mathcal{P}(\{a,b,c\}),\ \subseteq\ )$", ha="center",
            va="center", fontsize=17, color=TINTA)
    guardar(fig, "relaciones-de-orden-diagramas-de-hasse.svg")


def _lineas(ax, nodos, aristas, color=LINEA, lw=1.6):
    for u, v in aristas:
        (x1, y1), (x2, y2) = nodos[u][:2], nodos[v][:2]
        ax.plot([x1, x2], [y1, y2], color=color, lw=lw, zorder=1)


def maximales():
    from estilo import GRIS
    fig, ax = lienzo(9.0, 4.6)
    ys = [1.2, 2.4, 3.6]
    aristas = [(1, 2), (1, 3), (2, 4), (2, 6), (3, 6)]
    for cx, cadena in [(2.3, False), (6.7, True)]:
        nod = {1: (cx, ys[0]), 2: (cx - 0.9, ys[1]), 3: (cx + 0.9, ys[1]),
               4: (cx - 0.9, ys[2]), 6: (cx + 0.9, ys[2])}
        if cadena:
            resaltar = {1, 2, 4}
            _lineas(ax, nod, [a for a in aristas if not set(a) <= resaltar])
            _lineas(ax, nod, [(1, 2), (2, 4)], color=NARANJA, lw=3.2)
            for k, (x, y) in nod.items():
                nodo(ax, x, y, f"${k}$", NARANJA if k in resaltar else GRIS, 0.62)
            ax.text(cx, 0.4, "una cadena", ha="center", va="center", fontsize=15,
                    color=TINTA)
        else:
            _lineas(ax, nod, aristas)
            for k, (x, y) in nod.items():
                nodo(ax, x, y, f"${k}$", NARANJA if k in (4, 6) else AZUL, 0.62)
            ax.text(cx, 0.4, "dos maximales, sin máximo", ha="center", va="center",
                    fontsize=15, color=TINTA)
    guardar(fig, "relaciones-maximales.svg")


def zorn_ideales():
    fig, ax = lienzo(5.6, 4.6)
    cx = 2.8
    ys = [1.0, 2.25, 3.5]
    nod = {12: (cx, ys[0]), 4: (cx - 1.1, ys[1]), 6: (cx + 1.1, ys[1]),
           2: (cx - 1.1, ys[2]), 3: (cx + 1.1, ys[2])}
    _lineas(ax, nod, [(12, 4), (12, 6), (4, 2), (6, 2), (6, 3)])
    for k, (x, y) in nod.items():
        nodo(ax, x, y, rf"${k}\mathbb{{Z}}$", NARANJA if k in (2, 3) else AZUL, 0.95)
    ax.text(cx, 4.25, "maximales", ha="center", va="center", fontsize=14, color=NARANJA)
    guardar(fig, "relaciones-zorn-ideales.svg")


if __name__ == "__main__":
    hasse()
    maximales()
    zorn_ideales()
