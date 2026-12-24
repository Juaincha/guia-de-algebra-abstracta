"""Figuras de la sección «Lógica proposicional»."""
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

from estilo import (AZUL, GRIS, LINEA, NARANJA, ROJO, TINTA, TURQUESA, VERDE,
                    guardar, lienzo)
from relaciones_de_orden import nodo


def arbol():
    fig, ax = lienzo(6.6, 4.8)
    nodos = {
        "or": (3.4, 4.0, r"$\vee$", NARANJA),
        "not": (2.3, 2.95, r"$\neg$", AZUL),
        "C": (4.5, 2.95, r"$C$", TURQUESA),
        "and": (2.3, 1.9, r"$\wedge$", VERDE),
        "A": (1.3, 0.85, r"$A$", TURQUESA),
        "B": (3.3, 0.85, r"$B$", TURQUESA),
    }
    for u, v in [("or", "not"), ("or", "C"), ("not", "and"), ("and", "A"), ("and", "B")]:
        (x1, y1, _, _), (x2, y2, _, _) = nodos[u], nodos[v]
        ax.plot([x1, x2], [y1, y2], color=LINEA, lw=1.6, zorder=1)
    for x, y, t, c in nodos.values():
        nodo(ax, x, y, t, c, 0.75)
    etiquetas = [
        (3.95, 4.0, r"$\neg(A \wedge B) \vee C$"),
        (2.85, 2.95, r"$\neg(A \wedge B)$"),
        (2.85, 1.9, r"$A \wedge B$"),
    ]
    for x, y, t in etiquetas:
        ax.text(x, y, t, ha="left", va="center", fontsize=13, color=GRIS)
    guardar(fig, "logica-arbol-de-una-formula.svg")


FILAS = [("V", "V"), ("V", "F"), ("F", "V"), ("F", "F")]
CONECTIVOS = [
    ("FFFF", r"$\bot$"), ("FFFV", r"$\neg(A \vee B)$"), ("FFVF", r"$\neg A \wedge B$"),
    ("FFVV", r"$\neg A$"), ("FVFF", r"$A \wedge \neg B$"), ("FVFV", r"$\neg B$"),
    ("FVVF", r"$\neg(A \equiv B)$"), ("FVVV", r"$\neg(A \wedge B)$"), ("VFFF", r"$A \wedge B$"),
    ("VFFV", r"$A \equiv B$"), ("VFVF", r"$B$"), ("VFVV", r"$A \Rightarrow B$"),
    ("VVFF", r"$A$"), ("VVFV", r"$A \Leftarrow B$"), ("VVVF", r"$A \vee B$"),
    ("VVVV", r"$\top$"),
]


def dieciseis():
    fig, ax = lienzo(11.0, 4.3)
    c = 0.55
    x0, ytop = 1.55, 3.75
    for j, h in enumerate(["A", "B"]):
        ax.text(0.45 + j * 0.5 + 0.2, ytop + c / 2, f"${h}$", ha="center", va="center",
                fontsize=14, color=TINTA)
        # Sin letras V y F: el color dice el valor, y la figura sirve igual
        # en español y en inglés (donde se escribe T y F).
        for i, fila in enumerate(FILAS):
            color = VERDE if fila[j] == "V" else ROJO
            ax.add_patch(Rectangle((0.45 + j * 0.5, ytop - (i + 1) * c), 0.4, c, fc=color,
                                   alpha=0.35, ec="white", lw=2))
    for k, (bits, nombre) in enumerate(CONECTIVOS):
        x = x0 + k * c
        for i, b in enumerate(bits):
            color = VERDE if b == "V" else ROJO
            ax.add_patch(Rectangle((x, ytop - (i + 1) * c), c, c, fc=color, alpha=0.35,
                                   ec="white", lw=2))
        ax.text(x + c / 2, ytop - 4 * c - 0.15, nombre, ha="right", va="top", rotation=60,
                rotation_mode="anchor", fontsize=12, color=TINTA)
    ax.plot([x0 - 0.12, x0 - 0.12], [ytop - 4 * c, ytop + 0.05], color=LINEA, lw=1.4)
    guardar(fig, "logica-dieciseis-conectivos.svg")


def venn():
    fig, ax = lienzo(10.6, 3.6)
    paneles = [
        (r"$A^c$", [True, False]),
        (r"$B^c$", [False, True]),
        (r"$A^c \cap B^c=(A \cup B)^c$", [True, True]),
    ]
    for k, (titulo, blancos) in enumerate(paneles):
        x0 = 0.45 + k * 3.45
        ax.add_patch(FancyBboxPatch((x0, 0.75), 3.0, 2.25,
                                    boxstyle="round,pad=0,rounding_size=0.1",
                                    fc=AZUL, alpha=0.3, ec=LINEA, lw=1.4, zorder=1))
        centros = [(x0 + 1.15, 1.85), (x0 + 1.85, 1.85)]
        for (cx, cy), blanco in zip(centros, blancos):
            if blanco:
                ax.add_patch(Circle((cx, cy), 0.75, fc="#fdfdfd", ec="none", zorder=2))
        for (cx, cy), letra in zip(centros, "AB"):
            ax.add_patch(Circle((cx, cy), 0.75, fill=False, ec=TINTA, lw=1.6, zorder=3))
        ax.text(centros[0][0] - 0.35, 1.85, "$A$", ha="center", va="center", fontsize=15,
                color=TINTA, zorder=4)
        ax.text(centros[1][0] + 0.35, 1.85, "$B$", ha="center", va="center", fontsize=15,
                color=TINTA, zorder=4)
        ax.text(x0 + 1.5, 0.4, titulo, ha="center", va="center", fontsize=14, color=TINTA)
        ax.text(x0 + 0.2, 2.8, "$X$", ha="center", va="center", fontsize=13, color=TINTA,
                zorder=4)
    guardar(fig, "logica-venn-de-morgan.svg")


if __name__ == "__main__":
    arbol()
    dieciseis()
    venn()
