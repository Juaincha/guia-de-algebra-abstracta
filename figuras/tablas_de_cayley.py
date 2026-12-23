"""Figuras de «Tablas de Cayley»."""
from estilo import AZUL, GRIS, NARANJA, TINTA, TURQUESA, VERDE, guardar, lienzo, tabla


def z4_y_klein():
    celda = 0.8
    lado = celda * 5
    fig, ax = lienzo(2 * lado + 1.5, lado + 1.25)
    colores = [GRIS, TURQUESA, AZUL, VERDE]
    # Z4: e=[0], a=[1], b=[2], c=[3]
    z4 = [[(i + j) % 4 for j in range(4)] for i in range(4)]
    # Klein: a·a=b·b=c·c=e y el producto de dos distintos de e es el tercero
    klein = [[i ^ j for j in range(4)] for i in range(4)]
    et = ["$e$", "$a$", "$b$", "$c$"]
    tabla(ax, 0.4, lado + 0.95, celda, et, z4, colores, "$·$")
    tabla(ax, lado + 1.1, lado + 0.95, celda, et, klein, colores, "$·$")
    ax.text(0.4 + lado / 2, 0.42, r"$\mathbb{Z}_4$", ha="center", va="center",
            fontsize=20, color=TINTA)
    ax.text(lado + 1.1 + lado / 2, 0.42, r"$V$", ha="center", va="center",
            fontsize=20, color=TINTA)
    guardar(fig, "tablas-de-cayley-z4-y-klein.svg")


if __name__ == "__main__":
    z4_y_klein()
