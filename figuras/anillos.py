"""Figuras de la sección «Teoría de Anillos»."""
from matplotlib.patches import Rectangle

from estilo import (AZUL, GRIS, LINEA, NARANJA, ROJO, TINTA, TURQUESA, VERDE,
                    guardar, lienzo)
from relaciones_de_orden import diagrama


def tabla_producto(ax, x0, y0, n, celda, titulo):
    ax.text(x0 + celda * (n + 1) / 2, y0 + 0.35, titulo, ha="center", va="center",
            fontsize=15, color=TINTA)
    ax.text(x0 + celda / 2, y0 - celda / 2, r"$\cdot$", ha="center", va="center",
            fontsize=16, color=TINTA)
    for k in range(n):
        ax.text(x0 + celda * (k + 1.5), y0 - celda / 2, f"${k}$", ha="center",
                va="center", fontsize=14, color=TINTA)
        ax.text(x0 + celda / 2, y0 - celda * (k + 1.5), f"${k}$", ha="center",
                va="center", fontsize=14, color=TINTA)
    h = 0.03
    for i in range(n):
        for j in range(n):
            r = (i * j) % n
            if r == 0 and i and j:
                color = ROJO
            elif r == 1:
                color = AZUL
            else:
                color = GRIS
            alpha = 0.4 if color != GRIS else 0.15
            ax.add_patch(Rectangle((x0 + celda * (j + 1) + h, y0 - celda * (i + 2) + h),
                                   celda - 2 * h, celda - 2 * h, fc=color, alpha=alpha,
                                   ec="none"))
            ax.text(x0 + celda * (j + 1.5), y0 - celda * (i + 1.5), f"${r}$",
                    ha="center", va="center", fontsize=14, color=TINTA)
    total = celda * (n + 1)
    ax.plot([x0, x0 + total], [y0 - celda, y0 - celda], color=LINEA, lw=1.4)
    ax.plot([x0 + celda, x0 + celda], [y0, y0 - total], color=LINEA, lw=1.4)


def tabla_operacion(ax, x0, y0, n, celda, titulo, simbolo, op, color_de):
    ax.text(x0 + celda * (n + 1) / 2, y0 + 0.35, titulo, ha="center", va="center",
            fontsize=15, color=TINTA)
    ax.text(x0 + celda / 2, y0 - celda / 2, simbolo, ha="center", va="center",
            fontsize=16, color=TINTA)
    for k in range(n):
        ax.text(x0 + celda * (k + 1.5), y0 - celda / 2, f"${k}$", ha="center",
                va="center", fontsize=14, color=TINTA)
        ax.text(x0 + celda / 2, y0 - celda * (k + 1.5), f"${k}$", ha="center",
                va="center", fontsize=14, color=TINTA)
    h = 0.03
    for i in range(n):
        for j in range(n):
            r = op(i, j) % n
            color, alpha = color_de(i, j, r)
            ax.add_patch(Rectangle((x0 + celda * (j + 1) + h, y0 - celda * (i + 2) + h),
                                   celda - 2 * h, celda - 2 * h, fc=color, alpha=alpha,
                                   ec="none"))
            ax.text(x0 + celda * (j + 1.5), y0 - celda * (i + 1.5), f"${r}$",
                    ha="center", va="center", fontsize=14, color=TINTA)
    total = celda * (n + 1)
    ax.plot([x0, x0 + total], [y0 - celda, y0 - celda], color=LINEA, lw=1.4)
    ax.plot([x0 + celda, x0 + celda], [y0, y0 - total], color=LINEA, lw=1.4)


def suma_y_producto_z4():
    fig, ax = lienzo(8.4, 4.2)
    colores = [TURQUESA, AZUL, VERDE, NARANJA]
    tabla_operacion(ax, 0.5, 3.4, 4, 0.6, r"$(\mathbb{Z}_4,+)$", r"$+$",
                    lambda i, j: i + j, lambda i, j, r: (colores[r], 0.3))

    def color_producto(i, j, r):
        if r == 1:
            return AZUL, 0.4
        if r == 0 and i and j:
            return ROJO, 0.4
        return GRIS, 0.15

    tabla_operacion(ax, 4.9, 3.4, 4, 0.6, r"$(\mathbb{Z}_4,\cdot)$", r"$\cdot$",
                    lambda i, j: i * j, color_producto)
    guardar(fig, "anillos-suma-y-producto-z4.svg")


def z5_y_z6():
    fig, ax = lienzo(9.4, 4.7)
    c = 0.52
    tabla_producto(ax, 0.55, 4.0, 5, c, r"$\mathbb{Z}_5$")
    tabla_producto(ax, 4.75, 4.0, 6, c, r"$\mathbb{Z}_6$")
    guardar(fig, "anillos-producto-z5-y-z6.svg")


def ideales_z12():
    fig, ax = lienzo(7.4, 5.0)
    y = [0.8, 1.95, 3.1, 4.25]
    nodos = {
        "1": (3.7, y[3], r"$\mathbb{Z}_{12}$", 0),
        "2": (2.4, y[2], r"$\langle[2]\rangle$", 3),
        "3": (5.0, y[2], r"$\langle[3]\rangle$", 3),
        "4": (1.1, y[1], r"$\langle[4]\rangle$", 1),
        "6": (3.7, y[1], r"$\langle[6]\rangle$", 1),
        "12": (3.7, y[0], r"$\langle[0]\rangle$", 0),
    }
    aristas = [("12", "4"), ("12", "6"), ("4", "2"), ("6", "2"), ("6", "3"),
               ("2", "1"), ("3", "1")]
    diagrama(ax, nodos, aristas, 1.15)
    guardar(fig, "anillos-ideales-z12.svg")


def chino():
    fig, ax = lienzo(7.4, 3.9)
    c = 0.95
    x0, y0 = 1.65, 3.05
    colores = [TURQUESA, AZUL, VERDE]
    for b in range(5):
        ax.text(x0 + c * (b + 0.5), y0 + 0.3, f"${b}$", ha="center", va="center",
                fontsize=14, color=TINTA)
    for a in range(3):
        ax.text(x0 - 0.35, y0 - c * (a + 0.5) * 0.85, f"${a}$", ha="center",
                va="center", fontsize=14, color=TINTA)
    ax.text(x0 + c * 2.5, y0 + 0.62, r"$k \ \mathrm{mod}\ 5$", ha="center", va="center",
            fontsize=12, color=GRIS)
    ax.text(x0 - 0.75, y0 - c * 1.5 * 0.85, r"$k \ \mathrm{mod}\ 3$", ha="center", va="center",
            rotation=90, fontsize=12, color=GRIS)
    for k in range(15):
        a, b = k % 3, k % 5
        x, yy = x0 + c * b, y0 - c * (a + 1) * 0.85
        ax.add_patch(Rectangle((x + 0.03, yy + 0.03), c - 0.06, c * 0.85 - 0.06,
                               fc=colores[a], alpha=0.3, ec="none"))
        ax.text(x + c / 2, yy + c * 0.85 / 2, f"${k}$", ha="center", va="center",
                fontsize=15, color=TINTA)
    guardar(fig, "anillos-teorema-chino-15.svg")


def monomios_grado_3():
    import math
    from matplotlib.patches import Circle
    fig, ax = lienzo(5.6, 5.0)
    L = 3.9
    A = (0.85, 0.75)
    B = (A[0] + L, A[1])
    C = (A[0] + L / 2, A[1] + L * math.sqrt(3) / 2)

    def punto(a, b, c):
        # a, b, c exponentes de x, y, z; baricéntricas
        return (a * C[0] + b * A[0] + c * B[0]) / 3, (a * C[1] + b * A[1] + c * B[1]) / 3

    nombres = {0: "", 1: "", 2: "^2", 3: "^3"}
    for a in range(4):
        for b in range(4 - a):
            c = 3 - a - b
            exps = sorted((a, b, c), reverse=True)
            col = {(3, 0, 0): TURQUESA, (2, 1, 0): NARANJA, (1, 1, 1): AZUL}[tuple(exps)]
            partes = [v + nombres[e] for v, e in zip("xyz", (a, b, c)) if e > 0]
            et = "$" + "".join(partes) + "$"
            x, y = punto(a, b, c)
            ax.add_patch(Circle((x, y), 0.36, fc=col, alpha=0.3, ec="none", zorder=2))
            ax.text(x, y, et, ha="center", va="center", fontsize=13, color=TINTA, zorder=3)
    guardar(fig, "anillos-monomios-grado-3.svg")


def series_formales():
    from matplotlib.patches import Rectangle as _R
    from estilo import AZUL as _AZ, NARANJA as _NA, TINTA as _TI, TURQUESA as _TU, GRIS as _GR
    fig, ax = lienzo(9.4, 3.8)
    x0, y0, h = 0.5, 2.3, 0.9
    anchos = [2.6, 1.8, 1.5, 1.3, 1.2]
    textos = [r"$\mathrm{ord}=0$", r"$\mathrm{ord}=1$", r"$\mathrm{ord}=2$", r"$\mathrm{ord}=3$", r"$\cdots$"]
    cols = [_TU, _AZ, _AZ, _AZ, _AZ]
    xs = [x0]
    for w in anchos:
        xs.append(xs[-1] + w)
    for i, (w, t, c) in enumerate(zip(anchos, textos, cols)):
        ax.add_patch(_R((xs[i], y0), w, h, fc=c, alpha=0.18 + 0.08 * min(i, 3), ec=c, lw=1.4))
        ax.text(xs[i] + w / 2, y0 + h / 2, t, ha="center", va="center", fontsize=13,
                color=_TI, linespacing=1.3)
    for m in range(1, 4):
        y = y0 - 0.45 * m
        ax.plot([xs[m] + 0.05, xs[-1] - 0.05], [y, y], color=_NA, lw=2.2)
        ax.plot([xs[m] + 0.05, xs[m] + 0.05], [y, y + 0.15], color=_NA, lw=2.2)
        et = r"$\langle x \rangle$" if m == 1 else rf"$\langle x^{m} \rangle$"
        ax.text(xs[m] - 0.15, y, et, ha="right", va="center", fontsize=14, color=_NA)
    guardar(fig, "anillos-series-formales.svg")


if __name__ == "__main__":
    suma_y_producto_z4()
    z5_y_z6()
    ideales_z12()
    chino()
    monomios_grado_3()
    series_formales()
