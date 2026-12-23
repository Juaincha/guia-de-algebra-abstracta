"""Estilo común de las figuras de la guía.

Imita las figuras ya publicadas: fondo #fdfdfd con borde gris redondeado,
texto en Computer Modern (mathtext) de color #222222 y la misma paleta.
Las coordenadas de cada lienzo están en pulgadas.
"""
import os

import matplotlib

matplotlib.use("svg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

plt.rcParams.update({
    "mathtext.fontset": "cm",
    "font.family": "serif",
    "svg.fonttype": "path",
    "svg.hashsalt": "guia-de-algebra-abstracta",
})

TINTA = "#222222"
LINEA = "#555555"
GRIS_SUAVE = "#6b6b6b"
TURQUESA = "#53dfdd"
AZUL = "#448aff"
VERDE = "#44cf6e"
NARANJA = "#e9973f"
MORADO = "#a882ff"
GRIS = "#9a9a9a"
ROJO = "#e05a5a"

# Colores de las clases [0], [1], [2], ... como en particiones-modulo-5.svg
COLORES_CLASES = [TURQUESA, AZUL, VERDE, NARANJA, GRIS, MORADO, ROJO]

CONTENIDO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content")


def lienzo(ancho, alto):
    fig = plt.figure(figsize=(ancho, alto))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, ancho)
    ax.set_ylim(0, alto)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.add_patch(FancyBboxPatch(
        (0.06, 0.06), ancho - 0.12, alto - 0.12,
        boxstyle="round,pad=0,rounding_size=0.18",
        fc="#fdfdfd", ec="#d6d6d6", lw=1.2, zorder=0))
    return fig, ax


def guardar(fig, nombre):
    ruta = os.path.join(CONTENIDO, nombre)
    fig.savefig(ruta, format="svg", metadata={"Date": None})
    plt.close(fig)
    print("guardada", nombre)


def tabla(ax, x0, y0, celda, etiquetas, entradas, colores, simbolo, tam=18):
    """Dibuja una tabla de operación como la de la portada.

    entradas[i][j] es el índice (en etiquetas) del resultado fila i, columna j.
    (x0, y0) es la esquina superior izquierda de la tabla completa.
    """
    from matplotlib.patches import Rectangle

    n = len(etiquetas)
    hueco = 0.035
    ax.text(x0 + celda / 2, y0 - celda / 2, simbolo, ha="center", va="center",
            fontsize=tam, color=TINTA)
    for k, et in enumerate(etiquetas):
        ax.text(x0 + celda * (k + 1.5), y0 - celda / 2, et, ha="center",
                va="center", fontsize=tam, color=TINTA)
        ax.text(x0 + celda / 2, y0 - celda * (k + 1.5), et, ha="center",
                va="center", fontsize=tam, color=TINTA)
    for i in range(n):
        for j in range(n):
            r = entradas[i][j]
            x = x0 + celda * (j + 1) + hueco
            y = y0 - celda * (i + 2) + hueco
            ax.add_patch(Rectangle((x, y), celda - 2 * hueco, celda - 2 * hueco,
                                   fc=colores[r], alpha=0.35, ec="none"))
            ax.text(x0 + celda * (j + 1.5), y0 - celda * (i + 1.5), etiquetas[r],
                    ha="center", va="center", fontsize=tam, color=TINTA)
    total = celda * (n + 1)
    ax.plot([x0, x0 + total], [y0 - celda, y0 - celda], color=LINEA, lw=1.5)
    ax.plot([x0 + celda, x0 + celda], [y0, y0 - total], color=LINEA, lw=1.5)
