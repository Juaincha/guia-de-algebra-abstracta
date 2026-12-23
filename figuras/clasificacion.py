"""Figuras de «Grupos simples», «Grupos abelianos finitos» y «Grupos de
orden pequeño»."""
from matplotlib.patches import FancyBboxPatch, Rectangle

from estilo import (AZUL, MORADO, NARANJA, TINTA, TURQUESA, VERDE, guardar,
                    lienzo)


def celda(ax, x, y, lado, color):
    ax.add_patch(Rectangle((x, y), lado, lado, fc=color, alpha=0.55, ec="white",
                           lw=1.6, zorder=2))


def clases_a5():
    fig, ax = lienzo(10.4, 4.4)
    clases = [
        (1, TURQUESA, r"$\mathrm{id}$", "no mover nada"),
        (15, AZUL, r"$(12)(34)$", "giros de 180°"),
        (20, VERDE, r"$(123)$", "giros de 120° y 240°"),
        (12, NARANJA, r"$(12345)$", "giros de 72° y 288°"),
        (12, MORADO, r"$(13524)$", "giros de 144° y 216°"),
    ]
    lado, cols = 0.36, 12
    x0, y0 = 0.45, 1.2
    k = 0
    for n, color, _, _ in clases:
        for _ in range(n):
            fila, col = divmod(k, cols)
            celda(ax, x0 + col * lado, y0 + (4 - fila) * lado, lado, color)
            k += 1
    yy = 3.75
    for n, color, rep, giro in clases:
        ax.add_patch(Rectangle((5.25, yy - 0.15), 0.3, 0.3, fc=color, alpha=0.55,
                               ec="none"))
        ax.text(5.75, yy, rep, ha="left", va="center", fontsize=14, color=TINTA)
        ax.text(7.25, yy, f"${n}$", ha="right", va="center", fontsize=14, color=TINTA)
        ax.text(7.55, yy, giro, ha="left", va="center", fontsize=12, color=TINTA)
        yy -= 0.62
    ax.text(x0 + cols * lado / 2, 0.85, r"$60=1+15+20+12+12$", ha="center",
            va="center", fontsize=14, color=TINTA)
    guardar(fig, "simples-clases-a5.svg")


def particiones():
    fig, ax = lienzo(10.0, 3.6)
    casos = [
        ([3], r"$\mathbb{Z}_8$"),
        ([2, 1], r"$\mathbb{Z}_4 \times \mathbb{Z}_2$"),
        ([1, 1, 1], r"$\mathbb{Z}_2 \times \mathbb{Z}_2 \times \mathbb{Z}_2$"),
    ]
    colores = [AZUL, VERDE, NARANJA]
    lado = 0.5
    for i, ((filas), etiqueta) in enumerate(casos):
        cx = 1.75 + 3.25 * i
        ytop = 3.1
        for f, largo in enumerate(filas):
            for c in range(largo):
                ax.add_patch(Rectangle((cx - 0.75 + c * lado, ytop - (f + 1) * lado),
                                       lado, lado, fc=colores[i], alpha=0.5,
                                       ec="white", lw=2))
        ax.text(cx, 0.6, etiqueta, ha="center", va="center", fontsize=15, color=TINTA)
        partes = "+".join(str(v) for v in filas)
        ax.text(cx, 1.15, f"$3={partes}$", ha="center", va="center", fontsize=13,
                color=TINTA)
    guardar(fig, "abelianos-particiones-orden-8.svg")


def orden_pequeno():
    grupos = {
        1: [("e", 0)], 2: [(r"\mathbb{Z}_2", 0)], 3: [(r"\mathbb{Z}_3", 0)],
        4: [(r"\mathbb{Z}_4", 0), (r"\mathbb{Z}_2^2", 0)],
        5: [(r"\mathbb{Z}_5", 0)],
        6: [(r"\mathbb{Z}_6", 0), ("D_3", 1)],
        7: [(r"\mathbb{Z}_7", 0)],
        8: [(r"\mathbb{Z}_8", 0), (r"\mathbb{Z}_4 \times \mathbb{Z}_2", 0),
            (r"\mathbb{Z}_2^3", 0), ("D_4", 1), ("Q_8", 1)],
        9: [(r"\mathbb{Z}_9", 0), (r"\mathbb{Z}_3^2", 0)],
        10: [(r"\mathbb{Z}_{10}", 0), ("D_5", 1)],
    }
    fig, ax = lienzo(10.9, 4.9)
    ancho, alto = 0.92, 0.5
    for n, lista in grupos.items():
        x = 0.55 + (n - 1) * 1.0
        ax.text(x + ancho / 2, 4.35, f"${n}$", ha="center", va="center", fontsize=15,
                color=TINTA)
        for j, (nombre, noab) in enumerate(lista):
            y = 3.55 - j * 0.62
            color = NARANJA if noab else AZUL
            ax.add_patch(FancyBboxPatch((x, y - alto / 2), ancho, alto,
                                        boxstyle="round,pad=0,rounding_size=0.1",
                                        fc=color, alpha=0.3, ec=color, lw=1.6))
            tam = 10 if len(nombre) > 20 else 12
            ax.text(x + ancho / 2, y, f"${nombre}$", ha="center", va="center",
                    fontsize=tam, color=TINTA)
    ax.add_patch(FancyBboxPatch((3.6, 0.38), 0.3, 0.26, boxstyle="round,pad=0,rounding_size=0.06",
                                fc=AZUL, alpha=0.3, ec=AZUL))
    ax.text(4.0, 0.51, "abeliano", ha="left", va="center", fontsize=12, color=TINTA)
    ax.add_patch(FancyBboxPatch((5.6, 0.38), 0.3, 0.26, boxstyle="round,pad=0,rounding_size=0.06",
                                fc=NARANJA, alpha=0.3, ec=NARANJA))
    ax.text(6.0, 0.51, "no abeliano", ha="left", va="center", fontsize=12, color=TINTA)
    guardar(fig, "orden-pequeno-grupos-hasta-10.svg")


if __name__ == "__main__":
    clases_a5()
    particiones()
    orden_pequeno()
