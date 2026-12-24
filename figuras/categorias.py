"""Figuras de la sección «Teoría de Categorías»."""
from matplotlib.patches import FancyArrowPatch

from estilo import AZUL, LINEA, NARANJA, TINTA, VERDE, guardar, lienzo


def flecha(ax, a, b, color, texto, pos, lado="left", punteada=False, enc=0.42):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=16, color=color,
                                 lw=1.8, shrinkA=enc * 45, shrinkB=enc * 45,
                                 ls=(0, (4, 3)) if punteada else "-", zorder=3))
    ax.text(pos[0], pos[1], texto, fontsize=15, color=color, ha=lado, va="center")


def nodo(ax, p, texto):
    ax.text(p[0], p[1], texto, fontsize=17, color=TINTA, ha="center", va="center")


def cuadrado_natural():
    fig, ax = lienzo(5.0, 3.6)
    fa, fb, ga, gb = (1.1, 2.8), (3.9, 2.8), (1.1, 0.8), (3.9, 0.8)
    for p, t in [(fa, r"$F(A)$"), (fb, r"$F(B)$"), (ga, r"$G(A)$"), (gb, r"$G(B)$")]:
        nodo(ax, p, t)
    flecha(ax, fa, fb, AZUL, r"$F(f)$", (2.5, 3.12), "center", enc=0.75)
    flecha(ax, ga, gb, AZUL, r"$G(f)$", (2.5, 0.48), "center", enc=0.75)
    flecha(ax, fa, ga, NARANJA, r"$\eta_A$", (0.62, 1.8), "right")
    flecha(ax, fb, gb, NARANJA, r"$\eta_B$", (4.38, 1.8), "left")
    guardar(fig, "categorias-cuadrado-natural.svg")


def producto():
    fig, ax = lienzo(5.2, 4.2)
    x, p, a, b = (2.6, 3.6), (2.6, 2.0), (0.9, 0.6), (4.3, 0.6)
    for q, t in [(x, r"$X$"), (p, r"$P$"), (a, r"$A$"), (b, r"$B$")]:
        nodo(ax, q, t)
    flecha(ax, x, a, AZUL, r"$f$", (1.45, 2.4), "right", enc=0.42)
    flecha(ax, x, b, AZUL, r"$g$", (3.75, 2.4), "left", enc=0.42)
    flecha(ax, x, p, NARANJA, r"$h$", (2.75, 2.8), "left", punteada=True, enc=0.3)
    flecha(ax, p, a, VERDE, r"$p_A$", (1.75, 1.05), "right", enc=0.42)
    flecha(ax, p, b, VERDE, r"$p_B$", (3.45, 1.05), "left", enc=0.42)
    guardar(fig, "categorias-producto.svg")


def composicion():
    fig, ax = lienzo(5.6, 2.6)
    a, b, c = (0.8, 1.7), (2.8, 1.7), (4.8, 1.7)
    for p, t in [(a, r"$A$"), (b, r"$B$"), (c, r"$C$")]:
        nodo(ax, p, t)
    flecha(ax, a, b, AZUL, r"$f$", (1.8, 2.0), "center", enc=0.35)
    flecha(ax, b, c, AZUL, r"$g$", (3.8, 2.0), "center", enc=0.35)
    ax.add_patch(FancyArrowPatch(a, c, arrowstyle="-|>", mutation_scale=16, color=NARANJA,
                                 lw=1.8, shrinkA=16, shrinkB=16,
                                 connectionstyle="arc3,rad=0.45", zorder=3))
    ax.text(2.8, 0.66, r"$g \circ f$", fontsize=15, color=NARANJA, ha="center",
            va="center")
    guardar(fig, "categorias-composicion.svg")


def pullback():
    fig, ax = lienzo(5.4, 4.6)
    x, p, a, b, c = (0.75, 3.95), (2.0, 2.65), (4.35, 2.65), (2.0, 0.65), (4.35, 0.65)
    for q, t in [(x, r"$X$"), (p, r"$P$"), (a, r"$A$"), (b, r"$B$"), (c, r"$C$")]:
        nodo(ax, q, t)
    flecha(ax, a, c, AZUL, r"$f$", (4.5, 1.65), "left", enc=0.3)
    flecha(ax, b, c, AZUL, r"$g$", (3.2, 0.42), "center", enc=0.3)
    flecha(ax, p, a, VERDE, r"$p_A$", (3.2, 2.9), "center", enc=0.3)
    flecha(ax, p, b, VERDE, r"$p_B$", (1.72, 1.65), "right", enc=0.3)
    flecha(ax, x, a, NARANJA, r"$u$", (2.8, 3.75), "center", enc=0.3)
    flecha(ax, x, b, NARANJA, r"$v$", (0.95, 2.1), "right", enc=0.3)
    flecha(ax, x, p, TINTA, r"$h$", (1.55, 3.45), "left", punteada=True, enc=0.25)
    guardar(fig, "categorias-pullback.svg")


def adjuntos_limites():
    from estilo import GRIS
    fig, ax = lienzo(10.0, 3.6)

    def columna(cx, arriba, abajo, funtor, cat_arriba, cat_abajo, color):
        ya, yb = 2.75, 0.85
        ax.text(cx, ya, arriba, ha="center", va="center", fontsize=16, color=TINTA)
        ax.text(cx, yb, abajo, ha="center", va="center", fontsize=16, color=TINTA)
        ax.add_patch(FancyArrowPatch((cx, ya - 0.32), (cx, yb + 0.32), arrowstyle="-|>",
                                     mutation_scale=16, color=color, lw=1.8, zorder=3))
        ax.text(cx + 0.18, (ya + yb) / 2, funtor, ha="left", va="center", fontsize=16,
                color=color)
        ax.text(cx - 1.75, ya, cat_arriba, ha="right", va="center", fontsize=13, color=GRIS)
        ax.text(cx - 1.75, yb, cat_abajo, ha="right", va="center", fontsize=13, color=GRIS)

    columna(3.2, r"$G \times H$", r"$U(G) \times U(H)$", r"$U$", r"$\mathbf{Grp}$",
            r"$\mathbf{Set}$", AZUL)
    columna(7.9, r"$S \sqcup T$", r"$F(S) * F(T)$", r"$F$", r"$\mathbf{Set}$",
            r"$\mathbf{Grp}$", NARANJA)
    guardar(fig, "categorias-adjuntos-limites.svg")


def equivalencia_matrices():
    from matplotlib.patches import Circle, Ellipse
    from estilo import GRIS, TURQUESA
    fig, ax = lienzo(9.4, 4.2)
    # nube de espacios de dimensión 3
    ax.add_patch(Ellipse((2.6, 2.1), 3.6, 2.6, fc=TURQUESA, alpha=0.12, ec=GRIS, lw=1.0))
    puntos = [((1.65, 2.75), r"$K^3$"), ((2.95, 3.0), r"$K[x]_{<3}$"),
              ((3.35, 1.85), r"$U$"), ((1.9, 1.45), r"$V$"),
              ((2.7, 1.05), r"$W$")]
    for (x, y), t in puntos:
        ax.add_patch(Circle((x, y), 0.06, fc=TINTA, ec="none", zorder=3))
        ax.text(x + 0.12, y + 0.16, t, ha="left", va="center", fontsize=13, color=TINTA)
    ax.text(2.6, 0.45, r"espacios de dimensión $3$", ha="center", va="center",
            fontsize=12, color=GRIS)
    ax.add_patch(Circle((7.6, 2.1), 0.09, fc=TINTA, ec="none", zorder=3))
    ax.text(7.6, 2.5, r"$3$", ha="center", va="center", fontsize=16, color=TINTA)
    ax.text(7.6, 0.45, r"$\mathbf{Mat}$", ha="center", va="center", fontsize=13, color=GRIS)
    ax.add_patch(FancyArrowPatch((4.55, 2.35), (7.35, 2.2), arrowstyle="-|>", mutation_scale=16,
                                 color=AZUL, lw=1.8, connectionstyle="arc3,rad=-0.15"))
    ax.text(6.0, 2.95, r"$G=\dim$", ha="center", va="center", fontsize=15, color=AZUL)
    ax.add_patch(FancyArrowPatch((7.35, 1.95), (1.85, 2.65), arrowstyle="-|>", mutation_scale=16,
                                 color=NARANJA, lw=1.8, connectionstyle="arc3,rad=-0.35",
                                 shrinkB=6))
    ax.text(5.5, 1.05, r"$F(3)=K^3$", ha="center", va="center", fontsize=15, color=NARANJA)
    guardar(fig, "categorias-equivalencia-matrices.svg")


def inicial_terminal():
    import math
    fig, ax = lienzo(9.0, 4.4)
    for cx, centro, sale in [(2.3, "$I$", True), (6.7, "$T$", False)]:
        cy = 2.2
        nodo(ax, (cx, cy), centro)
        for k, t in enumerate(["$X_1$", "$X_2$", "$X_3$", "$X_4$"]):
            a = math.radians(45 + 90 * k)
            p = (cx + 1.6 * math.cos(a), cy + 1.5 * math.sin(a))
            nodo(ax, p, t)
            a0, b0 = ((cx, cy), p) if sale else (p, (cx, cy))
            ax.add_patch(FancyArrowPatch(a0, b0, arrowstyle="-|>", mutation_scale=15,
                                         color=AZUL if sale else NARANJA, lw=1.7,
                                         shrinkA=17, shrinkB=17, zorder=3))
    ax.text(2.3, 0.15, "inicial", ha="center", va="center", fontsize=14, color=AZUL)
    ax.text(6.7, 0.15, "terminal", ha="center", va="center", fontsize=14, color=NARANJA)
    guardar(fig, "categorias-inicial-terminal.svg")


def mono_epi():
    fig, ax = lienzo(8.0, 4.2)
    y1, y2 = 3.2, 1.0
    # mono: X => A -> B
    X, A, B = (1.0, y1), (3.6, y1), (6.2, y1)
    for p, t in [(X, "$X$"), (A, "$A$"), (B, "$B$")]:
        nodo(ax, p, t)
    for rad, t, dy in [(0.25, "$g_1$", 0.55), (-0.25, "$g_2$", -0.55)]:
        ax.add_patch(FancyArrowPatch(X, A, arrowstyle="-|>", mutation_scale=15, color=AZUL,
                                     lw=1.7, shrinkA=16, shrinkB=16,
                                     connectionstyle=f"arc3,rad={rad}", zorder=3))
        ax.text(2.3, y1 + dy, t, ha="center", va="center", fontsize=14, color=AZUL)
    flecha(ax, A, B, NARANJA, "$f$", (4.9, y1 + 0.3), "center", enc=0.35)
    ax.text(7.3, y1, "mono", ha="center", va="center", fontsize=14, color=TINTA)
    # epi: A -> B => Y
    A2, B2, Y = (1.0, y2), (3.6, y2), (6.2, y2)
    for p, t in [(A2, "$A$"), (B2, "$B$"), (Y, "$Y$")]:
        nodo(ax, p, t)
    flecha(ax, A2, B2, NARANJA, "$f$", (2.3, y2 + 0.3), "center", enc=0.35)
    for rad, t, dy in [(0.25, "$h_1$", 0.55), (-0.25, "$h_2$", -0.55)]:
        ax.add_patch(FancyArrowPatch(B2, Y, arrowstyle="-|>", mutation_scale=15, color=AZUL,
                                     lw=1.7, shrinkA=16, shrinkB=16,
                                     connectionstyle=f"arc3,rad={rad}", zorder=3))
        ax.text(4.9, y2 + dy, t, ha="center", va="center", fontsize=14, color=AZUL)
    ax.text(7.3, y2, "epi", ha="center", va="center", fontsize=14, color=TINTA)
    guardar(fig, "categorias-mono-epi.svg")


if __name__ == "__main__":
    pullback()
    cuadrado_natural()
    producto()
    composicion()
    adjuntos_limites()
    equivalencia_matrices()
    inicial_terminal()
    mono_epi()
