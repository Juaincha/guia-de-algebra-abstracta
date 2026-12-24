"""Figuras de la sección «Teoría de Representaciones»."""
import math

from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle

from estilo import (AZUL, GRIS, GRIS_SUAVE, LINEA, MORADO, NARANJA, ROJO, TINTA, TURQUESA, VERDE,
                    guardar, lienzo)


def triangulo():
    fig, ax = lienzo(5.0, 4.4)
    c = (2.5, 2.15)
    R = 1.45
    vs = [(c[0] + R * math.cos(2 * math.pi * k / 3), c[1] + R * math.sin(2 * math.pi * k / 3))
          for k in range(3)]
    ax.add_patch(Polygon(vs, closed=True, fc=TURQUESA, alpha=0.25, ec="none", zorder=2))
    ax.add_patch(Polygon(vs, closed=True, fill=False, ec=TINTA, lw=1.8, zorder=2))
    # Ejes
    ax.annotate("", xy=(4.75, c[1]), xytext=(0.3, c[1]),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.0))
    ax.annotate("", xy=(c[0], 4.15), xytext=(c[0], 0.25),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.0))
    # Eje de la reflexión s
    ax.plot([0.45, 4.55], [c[1], c[1]], color=NARANJA, lw=2.2, ls=(0, (4, 3)), zorder=3)
    ax.text(0.55, c[1] + 0.12, r"$s$", fontsize=15, color=NARANJA, va="bottom")
    # Rotación r
    ax.add_patch(FancyArrowPatch((c[0] + 0.62, c[1] + 0.12), (c[0] - 0.36, c[1] + 0.52),
                                 connectionstyle="arc3,rad=0.55", arrowstyle="-|>",
                                 mutation_scale=16, color=AZUL, lw=2.0, zorder=4))
    ax.text(c[0] + 0.25, c[1] + 0.78, r"$r$", fontsize=15, color=AZUL, ha="center")
    nombres = ["1", "2", "3"]
    for (x, y), n, k in zip(vs, nombres, range(3)):
        dx, dy = math.cos(2 * math.pi * k / 3), math.sin(2 * math.pi * k / 3)
        desp = (0.12, 0.28) if k == 0 else (0.25 * dx, 0.25 * dy)
        ax.text(x + desp[0], y + desp[1], n, fontsize=14, color=TINTA,
                ha="center", va="center")
    guardar(fig, "representaciones-triangulo.svg")


def tabla_s3():
    filas = ["trivial", "signo", "triángulo"]
    cols = [r"$e$", r"$(1\,2)$", r"$(1\,2\,3)$"]
    valores = [[1, 1, 1], [1, -1, 1], [2, 0, -1]]
    fig, ax = lienzo(6.0, 3.0)
    x0, y0, an, al, cab = 2.1, 2.55, 1.15, 0.55, 1.6
    for j, col in enumerate(cols):
        ax.text(x0 + an * (j + 0.5), y0 - al / 2, col, ha="center", va="center",
                fontsize=14, color=TINTA)
    for i, (f, fila) in enumerate(zip(filas, valores)):
        y = y0 - al * (i + 1.5)
        ax.text(x0 - 0.15, y, f, ha="right", va="center", fontsize=14, color=TINTA)
        for j, v in enumerate(fila):
            color = VERDE if v > 0 else (ROJO if v < 0 else GRIS)
            ax.add_patch(Rectangle((x0 + an * j + 0.04, y0 - al * (i + 2) + 0.04),
                                   an - 0.08, al - 0.08, fc=color,
                                   alpha=0.18 + 0.12 * abs(v), ec="none"))
            ax.text(x0 + an * (j + 0.5), y, f"${v}$", ha="center", va="center",
                    fontsize=15, color=TINTA)
    ax.plot([x0 - cab, x0 + 3 * an], [y0 - al, y0 - al], color=LINEA, lw=1.5)
    ax.plot([x0, x0], [y0, y0 - 4 * al], color=LINEA, lw=1.5)
    guardar(fig, "representaciones-tabla-s3.svg")


def tabla_s4():
    filas = ["trivial", "signo", "triángulo", "estándar", r"estándar $\cdot$ signo"]
    cols = [r"$e$", r"$(1\,2)$", r"$(1\,2)(3\,4)$", r"$(1\,2\,3)$", r"$(1\,2\,3\,4)$"]
    tamanos = [1, 6, 3, 8, 6]
    valores = [[1, 1, 1, 1, 1], [1, -1, 1, 1, -1], [2, 0, 2, -1, 0], [3, 1, -1, 0, -1], [3, -1, -1, 0, 1]]
    fig, ax = lienzo(8.6, 4.5)
    x0, y0, an, al, cab = 2.75, 4.05, 1.12, 0.55, 2.45
    for j, (col, t) in enumerate(zip(cols, tamanos)):
        ax.text(x0 + an * (j + 0.5), y0 - al / 2, col, ha="center", va="center", fontsize=12, color=TINTA)
        ax.text(x0 + an * (j + 0.5), y0 - al * 6.55, f"${t}$", ha="center", va="center", fontsize=12,
                color=GRIS_SUAVE)
    ax.text(x0 - 0.15, y0 - al * 6.55, "tamaño", ha="right", va="center", fontsize=12, color=GRIS_SUAVE)
    for i, (f, fila) in enumerate(zip(filas, valores)):
        y = y0 - al * (i + 1.5)
        ax.text(x0 - 0.15, y, f, ha="right", va="center", fontsize=13, color=TINTA)
        for j, v in enumerate(fila):
            color = VERDE if v > 0 else (ROJO if v < 0 else GRIS)
            ax.add_patch(Rectangle((x0 + an * j + 0.04, y0 - al * (i + 2) + 0.04),
                                   an - 0.08, al - 0.08, fc=color,
                                   alpha=0.18 + 0.12 * abs(v), ec="none"))
            ax.text(x0 + an * (j + 0.5), y, f"${v}$", ha="center", va="center", fontsize=14, color=TINTA)
    ax.plot([x0 - cab, x0 + 5 * an], [y0 - al, y0 - al], color=LINEA, lw=1.5)
    ax.plot([x0, x0], [y0, y0 - 6 * al], color=LINEA, lw=1.5)
    guardar(fig, "representaciones-tabla-s4.svg")


def diagramas_young():
    particiones = [[4], [3, 1], [2, 2], [2, 1, 1], [1, 1, 1, 1]]
    nombres = [r"$4$", r"$3+1$", r"$2+2$", r"$2+1+1$", r"$1+1+1+1$"]
    colores = [TURQUESA, AZUL, VERDE, NARANJA, MORADO]
    l = 0.34
    fig, ax = lienzo(8.4, 2.85)
    x = 0.45
    for part, nom, c in zip(particiones, nombres, colores):
        top = 2.3
        for i, fila in enumerate(part):
            for j in range(fila):
                ax.add_patch(Rectangle((x + j * l, top - (i + 1) * l), l, l, fc=c, alpha=0.55,
                                       ec=LINEA, lw=1.1))
        ancho = max(part) * l
        ax.text(x + ancho / 2, 0.32, nom, ha="center", va="center", fontsize=13, color=TINTA)
        x += max(ancho, 0.9) + 0.55
    guardar(fig, "representaciones-young-4.svg")


def ganchos():
    part = [4, 2, 1]
    l = 0.6
    fig, ax = lienzo(4.0, 2.9)
    x0, top = 0.8, 2.45
    filas = len(part)

    def gancho(i, j):
        brazo = part[i] - j - 1
        pierna = sum(1 for k in range(i + 1, filas) if part[k] > j)
        return brazo + pierna + 1

    for i, fila in enumerate(part):
        for j in range(fila):
            en_gancho = (i == 0) or (j == 0)
            ax.add_patch(Rectangle((x0 + j * l, top - (i + 1) * l), l, l,
                                   fc=NARANJA if (i, j) == (0, 0) else (TURQUESA if en_gancho else "white"),
                                   alpha=0.6 if en_gancho else 1, ec=LINEA, lw=1.2))
            ax.text(x0 + (j + 0.5) * l, top - (i + 0.5) * l, f"${gancho(i, j)}$", ha="center",
                    va="center", fontsize=15, color=TINTA)
    guardar(fig, "representaciones-ganchos.svg")


def caracteres_z4():
    from matplotlib.patches import Circle
    fig, ax = lienzo(5.6, 4.95)
    x0, y0, d, r = 1.6, 4.0, 1.1, 0.4
    for k in range(4):
        ax.text(x0 + k * d, y0 + 0.72, rf"${k}$", ha="center", va="center", fontsize=14,
                color=TINTA)
    colores = [GRIS, AZUL, VERDE, NARANJA]
    for j in range(4):
        y = y0 - j * d
        ax.text(x0 - 0.85, y, rf"$\chi_{j}$", ha="center", va="center", fontsize=14,
                color=TINTA)
        for k in range(4):
            c = (x0 + k * d, y)
            ax.add_patch(Circle(c, r, fc="none", ec=GRIS, lw=1.0, zorder=1))
            ang = math.pi / 2 * ((j * k) % 4)
            fin = (c[0] + r * math.cos(ang), c[1] + r * math.sin(ang))
            ax.add_patch(FancyArrowPatch(c, fin, arrowstyle="-|>", mutation_scale=11,
                                         color=colores[j], lw=1.8, shrinkA=0, shrinkB=0,
                                         zorder=3))
    guardar(fig, "representaciones-caracteres-z4.svg")


def ciclo_6():
    from matplotlib.patches import Circle
    fig, ax = lienzo(9.6, 3.9)
    c, R = (2.0, 1.95), 1.3
    pos = []
    for k in range(6):
        t = math.pi / 2 - 2 * math.pi * k / 6
        pos.append((c[0] + R * math.cos(t), c[1] + R * math.sin(t)))
    for k in range(6):
        a, b = pos[k], pos[(k + 1) % 6]
        ax.plot([a[0], b[0]], [a[1], b[1]], color=LINEA, lw=1.6, zorder=1)
    for k, p in enumerate(pos):
        ax.add_patch(Circle(p, 0.25, fc="#b5f0ef", ec="none", zorder=2))
        ax.text(*p, rf"${k}$", ha="center", va="center", fontsize=13, color=TINTA, zorder=3)
    # recta de valores propios
    xa, xb, y = 4.6, 9.0, 1.65
    u = (xb - xa) / 4.6
    def X(v):
        return xa + (v + 2.3) * u
    ax.plot([X(-2.3), X(2.3)], [y, y], color=LINEA, lw=1.2)
    for v in (-2, -1, 0, 1, 2):
        ax.plot([X(v), X(v)], [y - 0.07, y + 0.07], color=LINEA, lw=1.2)
        ax.text(X(v), y - 0.35, rf"${v}$", ha="center", va="center", fontsize=13, color=TINTA)
    multiplicidad = {2: 1, 1: 2, -1: 2, -2: 1}
    for v, m in multiplicidad.items():
        for i in range(m):
            ax.add_patch(Circle((X(v), y + 0.3 + 0.32 * i), 0.12, fc=NARANJA, ec="none",
                                zorder=3))
    ax.text(X(0), 3.25, r"$2\cos\frac{2\pi j}{6}$", ha="center", va="center", fontsize=15,
            color=TINTA)
    guardar(fig, "representaciones-ciclo-6.svg")


def diedral_pentagono():
    from matplotlib.patches import Circle
    fig, ax = lienzo(9.0, 4.6)
    R = 1.6
    for cx, paso, nom in [(2.4, 1, r"$\rho_1$: un quinto de vuelta"),
                          (6.6, 2, r"$\rho_2$: dos quintos de vuelta")]:
        cy = 2.5
        pts = [(cx + R * math.cos(math.radians(90 - 72 * k)),
                cy + R * math.sin(math.radians(90 - 72 * k))) for k in range(5)]
        ax.add_patch(Polygon(pts, closed=True, fc="#eeeeee", ec=GRIS, lw=1.2, zorder=1))
        for k in range(5):
            a, b = pts[(k * paso) % 5], pts[((k + 1) * paso) % 5]
            ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=13,
                                         color=NARANJA, lw=1.8, shrinkA=9, shrinkB=9, zorder=2))
        for k, (x, y) in enumerate(pts):
            ax.add_patch(Circle((x, y), 0.2, fc="white", ec=AZUL, lw=1.6, zorder=3))
            ax.text(x, y, f"${k}$", ha="center", va="center", fontsize=12, color=TINTA,
                    zorder=4)
        ax.text(cx, 0.35, nom, ha="center", va="center", fontsize=14, color=TINTA)
    guardar(fig, "representaciones-diedral-pentagono.svg")


def kronecker():
    fig, ax = lienzo(9.4, 4.0)
    cols = [[AZUL, VERDE], [NARANJA, MORADO]]
    # A y B
    def matriz(x0, y0, w, h, etiquetas, color):
        ax.add_patch(Rectangle((x0, y0), w, h, fc="none", ec=color, lw=1.6))
        for (i, j), t in etiquetas.items():
            ax.text(x0 + (j + 0.5) * w / 2, y0 + h - (i + 0.5) * h / 2, t, ha="center",
                    va="center", fontsize=14, color=TINTA)
    matriz(0.5, 1.3, 1.5, 1.5, {(0, 0): "$a_{11}$", (0, 1): "$a_{12}$",
                                (1, 0): "$a_{21}$", (1, 1): "$a_{22}$"}, LINEA)
    ax.text(1.25, 3.05, "$A$", ha="center", va="center", fontsize=15, color=TINTA)
    ax.text(2.35, 2.05, r"$\otimes$", ha="center", va="center", fontsize=20, color=TINTA)
    ax.add_patch(Rectangle((2.75, 1.55), 1.0, 1.0, fc="#eeeeee", ec=LINEA, lw=1.6))
    ax.text(3.25, 2.05, "$B$", ha="center", va="center", fontsize=16, color=TINTA)
    ax.text(4.2, 2.05, "$=$", ha="center", va="center", fontsize=20, color=TINTA)
    x0, y0, L = 4.7, 0.3, 3.5
    for i in range(2):
        for j in range(2):
            ax.add_patch(Rectangle((x0 + j * L / 2, y0 + L / 2 - i * L / 2), L / 2, L / 2,
                                   fc=cols[i][j], alpha=0.25, ec=cols[i][j], lw=1.8))
            ax.text(x0 + (j + 0.5) * L / 2, y0 + L / 2 - i * L / 2 + L / 4,
                    f"$a_{{{i + 1}{j + 1}}}B$", ha="center", va="center", fontsize=16,
                    color=TINTA)
    guardar(fig, "representaciones-kronecker.svg")


if __name__ == "__main__":
    ganchos()
    triangulo()
    tabla_s3()
    tabla_s4()
    diagramas_young()
    caracteres_z4()
    ciclo_6()
    diedral_pentagono()
    kronecker()
