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


if __name__ == "__main__":
    hasse()
