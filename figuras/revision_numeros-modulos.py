"""Figuras agregadas en la revisión de «Teoría Algebraica de Números» y «Teoría de Módulos»."""
import math

from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

from estilo import AZUL, GRIS, LINEA, NARANJA, TINTA, TURQUESA, guardar, lienzo


def dirichlet_raiz_2():
    """Partes fraccionarias de k*sqrt(2), k = 0..5, en cinco intervalos de [0,1)."""
    fig, ax = lienzo(9.0, 2.6)
    x0, x1, y = 0.7, 8.3, 1.05
    L = x1 - x0
    for j in range(5):
        if j == 0:
            ax.add_patch(Rectangle((x0, y - 0.32), L / 5, 0.64, fc=NARANJA, alpha=0.18,
                                   ec="none", zorder=1))
    ax.plot([x0, x1], [y, y], color=LINEA, lw=1.6, zorder=2)
    for j in range(6):
        x = x0 + L * j / 5
        ax.plot([x, x], [y - 0.16, y + 0.16], color=LINEA, lw=1.4, zorder=2)
        et = r"$0$" if j == 0 else (r"$1$" if j == 5 else rf"$\frac{{{j}}}{{5}}$")
        ax.text(x, y - 0.32, et, fontsize=15, color=TINTA, ha="center", va="top")
    r = [(k * math.sqrt(2)) % 1 for k in range(6)]
    for k, v in enumerate(r):
        x = x0 + L * v
        destacado = k in (0, 5)
        ax.add_patch(Circle((x, y), 0.1, fc=NARANJA if destacado else AZUL, ec="none", zorder=4))
        ax.text(x, y + 0.3, rf"$r_{k}$", fontsize=15, color=TINTA, ha="center", va="bottom", zorder=5)
    guardar(fig, "numeros-dirichlet-raiz-2.svg")


def bases_de_z2():
    """A la izquierda, la base (1,0), (1,1) de Z^2; a la derecha, (2,0), (0,1), que no genera."""
    fig, ax = lienzo(10.4, 5.0)
    u = 0.62
    centros = [(2.75, 2.65), (7.65, 2.65)]
    rango = range(-3, 4)

    def P(c, a, b):
        return (c[0] + u * a, c[1] + u * b)

    for idx, c in enumerate(centros):
        # ejes
        for dx, dy in [(1, 0), (0, 1)]:
            ax.annotate("", xy=(c[0] + 3.45 * u * dx, c[1] + 3.45 * u * dy),
                        xytext=(c[0] - 3.45 * u * dx, c[1] - 3.45 * u * dy),
                        arrowprops=dict(arrowstyle="-|>", color=GRIS, lw=0.8), zorder=1)
        if idx == 0:
            # rejilla inclinada: rectas b = const y rectas a - b = const
            for b in rango:
                ax.plot([P(c, -3.3, b)[0], P(c, 3.3, b)[0]], [P(c, 0, b)[1]] * 2,
                        color=TURQUESA, lw=0.8, alpha=0.7, zorder=1)
            for s in range(-6, 7):
                # puntos (s + t, t)
                pts = [(s + t, t) for t in [-3.3, 3.3]]
                ax.plot([P(c, *pts[0])[0], P(c, *pts[1])[0]], [P(c, *pts[0])[1], P(c, *pts[1])[1]],
                        color=TURQUESA, lw=0.8, alpha=0.7, zorder=1)
            ax.set_clip_on(True)
        for a in rango:
            for b in rango:
                if idx == 0:
                    color, rad = AZUL, 0.085
                else:
                    color, rad = (NARANJA, 0.1) if a % 2 == 0 else (GRIS, 0.06)
                ax.add_patch(Circle(P(c, a, b), rad, fc=color, ec="none", zorder=3))
        vecs = [((1, 0), (1, 1)), ((2, 0), (0, 1))][idx]
        etqs = [(r"$(1,0)$", r"$(1,1)$"), (r"$(2,0)$", r"$(0,1)$")][idx]
        desp = [((0.0, -0.3), (0.15, 0.3)), ((0.0, -0.3), (-0.2, 0.32))][idx]
        for (va, vb), e, (dx, dy) in zip(vecs, etqs, desp):
            ax.add_patch(FancyArrowPatch(P(c, 0, 0), P(c, va, vb), arrowstyle="-|>",
                                         mutation_scale=15, color=TINTA, lw=1.8,
                                         shrinkA=0, shrinkB=2, zorder=5))
            q = P(c, va, vb)
            ax.text(q[0] + dx, q[1] + dy, e, fontsize=14, color=TINTA, ha="center",
                    va="center", zorder=6,
                    bbox=dict(boxstyle="round,pad=0.08", fc="#fdfdfd", ec="none", alpha=0.85))
    # recorte de la rejilla inclinada al cuadrado del panel izquierdo
    c = centros[0]
    caja = Rectangle((c[0] - 3.45 * u, c[1] - 3.45 * u), 6.9 * u, 6.9 * u, transform=ax.transData)
    for line in ax.lines:
        line.set_clip_path(caja)
    guardar(fig, "modulos-bases-de-z2.svg")


if __name__ == "__main__":
    dirichlet_raiz_2()
    bases_de_z2()
