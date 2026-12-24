"""Figuras agregadas en la revisión de las secciones de Galois y categorías."""
import math

from matplotlib.patches import Circle, Polygon

from estilo import GRIS, LINEA, NARANJA, TINTA, TURQUESA, guardar, lienzo


def periodos_17():
    u = 1.35
    ancho, alto = 7.2, 3.9
    fig, ax = lienzo(ancho, alto)
    o = (4.45, 1.95)
    # eje real desde -2.8 hasta 1.9 (en unidades del círculo)
    ax.annotate("", xy=(o[0] + 1.85 * u, o[1]), xytext=(o[0] - 2.9 * u, o[1]),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.0))
    ax.add_patch(Circle(o, u, fc="none", ec=GRIS, lw=1.1, ls=(0, (4, 3))))
    cuadrados = {(k * k) % 17 for k in range(1, 17)}
    for a in range(17):
        t = 2 * math.pi * a / 17
        x, y = o[0] + u * math.cos(t), o[1] + u * math.sin(t)
        color = TINTA if a == 0 else (TURQUESA if a in cuadrados else NARANJA)
        ax.add_patch(Circle((x, y), 0.075, fc=color, ec="none", zorder=5))
        if a > 0:
            r = u + 0.24
            ax.text(o[0] + r * math.cos(t), o[1] + r * math.sin(t), f"${a}$",
                    ha="center", va="center", fontsize=10, color=TINTA)
    ax.text(o[0] + u + 0.2, o[1] + 0.2, r"$0$", ha="center", va="center",
            fontsize=10, color=TINTA)
    # las dos sumas sobre el eje real
    s17 = math.sqrt(17)
    for valor, color, et in [((-1 + s17) / 2, TURQUESA, r"$\eta_0$"),
                             ((-1 - s17) / 2, NARANJA, r"$\eta_1$")]:
        x = o[0] + valor * u
        d = 0.11
        ax.add_patch(Polygon([(x - d, o[1]), (x, o[1] + d), (x + d, o[1]), (x, o[1] - d)],
                             closed=True, fc=color, ec=TINTA, lw=0.8, zorder=6))
        ax.text(x, o[1] - 0.32, et, ha="center", va="center", fontsize=14, color=TINTA)
    ax.plot([o[0], o[0]], [o[1] - 0.06, o[1] + 0.06], color=LINEA, lw=1.0)
    guardar(fig, "galois-periodos-17.svg")


if __name__ == "__main__":
    periodos_17()
