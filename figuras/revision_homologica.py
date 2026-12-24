"""Figuras de la revisión de «Álgebra Homológica»."""
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

from estilo import AZUL, GRIS, LINEA, NARANJA, TINTA, TURQUESA, guardar, lienzo


def flecha(ax, p, q, color=LINEA, lw=1.3, achicar=17, rad=0.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=11, color=color, lw=lw,
                                 shrinkA=achicar, shrinkB=achicar,
                                 connectionstyle=f"arc3,rad={rad}", zorder=3))


def resolucion_z4():
    """La resolución ··· → Z4 → Z4 → Z4 → Z2 → 0, elemento por elemento."""
    fig, ax = lienzo(8.6, 4.4)
    xs = [1.5, 3.4, 5.3, 7.2]
    ys = {0: 3.2, 1: 2.5, 2: 1.8, 3: 1.1}
    # tres columnas de Z4
    for x in xs[:3]:
        ax.add_patch(FancyBboxPatch((x - 0.38, 0.75), 0.76, 2.8, boxstyle="round,pad=0,rounding_size=0.18",
                                    fc="#f4f4f4", ec=LINEA, lw=1.1, zorder=1))
        for k, y in ys.items():
            ax.add_patch(Circle((x, y), 0.22, fc=TURQUESA if k % 2 == 0 else "white", ec=LINEA, lw=1.1, zorder=4))
            ax.text(x, y, rf"${k}$", fontsize=13, color=TINTA, ha="center", va="center", zorder=5)
        ax.text(x, 3.72, r"$\mathbb{Z}_4$", fontsize=15, color=TINTA, ha="center", va="bottom")
    # columna de Z2
    x2 = xs[3]
    y2 = {0: 2.85, 1: 1.45}
    ax.add_patch(FancyBboxPatch((x2 - 0.38, 1.05), 0.76, 2.2, boxstyle="round,pad=0,rounding_size=0.18",
                                fc="#f4f4f4", ec=LINEA, lw=1.1, zorder=1))
    for k, y in y2.items():
        ax.add_patch(Circle((x2, y), 0.22, fc="white", ec=LINEA, lw=1.1, zorder=4))
        ax.text(x2, y, rf"${k}$", fontsize=13, color=TINTA, ha="center", va="center", zorder=5)
    ax.text(x2, 3.72, r"$\mathbb{Z}_2$", fontsize=15, color=TINTA, ha="center", va="bottom")
    # flechas: multiplicar por 2
    for a, b in [(xs[0], xs[1]), (xs[1], xs[2])]:
        for k, y in ys.items():
            flecha(ax, (a, y), (b, ys[(2 * k) % 4]), color=AZUL)
        ax.text((a + b) / 2, 0.42, r"$\cdot 2$", fontsize=15, color=AZUL, ha="center", va="center")
    # flechas: reducción módulo 2
    for k, y in ys.items():
        flecha(ax, (xs[2], y), (x2, y2[k % 2]), color=NARANJA)
    ax.text((xs[2] + x2) / 2, 0.42, r"$\varepsilon$", fontsize=15, color=NARANJA, ha="center", va="center")
    # puntos suspensivos a la izquierda
    ax.text(0.55, 2.15, r"$\cdots$", fontsize=18, color=GRIS, ha="center", va="center")
    guardar(fig, "homologica-resolucion-z4.svg")


if __name__ == "__main__":
    resolucion_z4()
