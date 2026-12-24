"""Figuras de la sección «Presentaciones de Grupos»."""
import math

from matplotlib.patches import Circle, FancyArrowPatch

from estilo import AZUL, LINEA, NARANJA, TINTA, VERDE, guardar, lienzo


def flecha(ax, p, q, color, lw=1.6, rad=0.0, achicar=0.0, z=3):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=12, color=color,
                                 lw=lw, shrinkA=achicar, shrinkB=achicar,
                                 connectionstyle=f"arc3,rad={rad}", zorder=z))


def arista_con_flecha(ax, p, q, color, lw=1.5):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=color, lw=lw, zorder=2)
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    d = (q[0] - p[0], q[1] - p[1])
    n = math.hypot(*d)
    u = (d[0] / n, d[1] / n)
    t = min(0.09, n * 0.25)
    ax.add_patch(FancyArrowPatch((m[0] - u[0] * t, m[1] - u[1] * t), (m[0] + u[0] * t, m[1] + u[1] * t),
                                 arrowstyle="-|>", mutation_scale=10, color=color, lw=0, zorder=3))


def arbol_grupo_libre():
    fig, ax = lienzo(6.0, 6.0)
    o = (3.0, 3.0)
    dirs = {"a": (1, 0), "A": (-1, 0), "b": (0, 1), "B": (0, -1)}
    inv = {"a": "A", "A": "a", "b": "B", "B": "b"}
    color = {"a": AZUL, "A": AZUL, "b": NARANJA, "B": NARANJA}

    def rama(p, ultima, largo, nivel):
        if nivel == 0:
            return
        for x, d in dirs.items():
            if ultima is not None and x == inv[ultima]:
                continue
            q = (p[0] + d[0] * largo, p[1] + d[1] * largo)
            if x in "ab":
                arista_con_flecha(ax, p, q, color[x], lw=1.6 if nivel > 2 else 1.1)
            else:
                arista_con_flecha(ax, q, p, color[x], lw=1.6 if nivel > 2 else 1.1)
            ax.add_patch(Circle(q, 0.05 if nivel > 2 else 0.035, fc=TINTA, ec="none", zorder=4))
            rama(q, x, largo / 2, nivel - 1)

    rama(o, None, 1.3, 4)
    ax.add_patch(Circle(o, 0.08, fc=TINTA, ec="none", zorder=5))
    ax.text(o[0] - 0.12, o[1] - 0.2, r"$e$", fontsize=15, color=TINTA, ha="right", va="top")
    ax.text(o[0] + 1.3 + 0.1, o[1] - 0.12, r"$a$", fontsize=14, color=TINTA, ha="left", va="top")
    ax.text(o[0] - 1.3 - 0.1, o[1] - 0.12, r"$a^{-1}$", fontsize=14, color=TINTA, ha="right", va="top")
    ax.text(o[0] + 0.2, o[1] + 1.3, r"$b$", fontsize=14, color=TINTA, ha="left", va="center")
    ax.text(o[0] + 0.2, o[1] - 1.3, r"$b^{-1}$", fontsize=14, color=TINTA, ha="left", va="center")
    guardar(fig, "presentaciones-arbol-grupo-libre.svg")


def cayley_d4():
    fig, ax = lienzo(5.4, 5.4)
    c = (2.7, 2.7)
    R, r = 1.9, 0.85
    ext, inn = [], []
    for k in range(4):
        t = math.pi / 2 * k - math.pi / 4 + math.pi / 2
        ext.append((c[0] + R * math.cos(t), c[1] + R * math.sin(t)))
        inn.append((c[0] + r * math.cos(t), c[1] + r * math.sin(t)))
    for k in range(4):
        flecha(ax, ext[k], ext[(k + 1) % 4], AZUL, achicar=13)
        flecha(ax, inn[(k + 1) % 4], inn[k], AZUL, achicar=13)
        ax.plot([ext[k][0], inn[k][0]], [ext[k][1], inn[k][1]], color=NARANJA, lw=1.8, zorder=2)
    et_ext = [r"$e$", r"$r$", r"$r^2$", r"$r^3$"]
    et_inn = [r"$s$", r"$sr^3$", r"$sr^2$", r"$sr$"]
    for k in range(4):
        for p, et in [(ext[k], et_ext[k]), (inn[k], et_inn[k])]:
            ax.add_patch(Circle(p, 0.2, fc="white", ec=LINEA, lw=1.1, zorder=4))
            ax.text(p[0], p[1], et, fontsize=11 if "s" in et else 13, color=TINTA,
                    ha="center", va="center", zorder=5)
    guardar(fig, "presentaciones-cayley-d4.svg")


def cayley_z2():
    fig, ax = lienzo(5.1, 4.4)
    u = 0.9
    o = (0.75, 0.7)

    def p(i, j):
        return (o[0] + u * i, o[1] + u * j)

    for i in range(5):
        for j in range(4):
            if i < 4:
                arista_con_flecha(ax, p(i, j), p(i + 1, j), AZUL)
            if j < 3:
                arista_con_flecha(ax, p(i, j), p(i, j + 1), NARANJA)
    camino = [p(1, 1), p(2, 1), p(2, 2), p(1, 2), p(1, 1)]
    for a, b in zip(camino, camino[1:]):
        flecha(ax, a, b, VERDE, lw=2.6, achicar=6, z=4)
    for i in range(5):
        for j in range(4):
            ax.add_patch(Circle(p(i, j), 0.06, fc=TINTA, ec="none", zorder=5))
    ax.text(p(1, 1)[0] - 0.1, p(1, 1)[1] - 0.12, r"$e$", fontsize=14, color=TINTA, ha="right", va="top",
            zorder=6)
    guardar(fig, "presentaciones-cayley-z2.svg")


if __name__ == "__main__":
    arbol_grupo_libre()
    cayley_d4()
    cayley_z2()
