"""Figuras de la parte «Factorización» de Teoría de Anillos."""
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

from estilo import (AZUL, GRIS, LINEA, MORADO, NARANJA, ROJO, TINTA, TURQUESA, VERDE,
                    guardar, lienzo, tabla)


def division_gauss():
    """La división con resto en Z[i]: a/b cae en un cuadrado de la red."""
    fig, ax = lienzo(6.4, 5.6)
    u = 1.05
    ox, oy = 0.95, 0.75

    def p(x, y):
        return ox + u * x, oy + u * y

    # ejes
    ax.annotate("", xy=p(4.6, 0), xytext=p(-0.3, 0),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.2))
    ax.annotate("", xy=p(0, 4.4), xytext=p(0, -0.3),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.2))
    ax.text(*p(4.6, -0.28), r"$\mathrm{Re}$", ha="center", va="center", fontsize=13,
            color=TINTA)
    ax.text(*p(-0.32, 4.35), r"$\mathrm{Im}$", ha="center", va="center", fontsize=13,
            color=TINTA)
    for k in range(1, 5):
        ax.text(*p(k, -0.28), f"${k}$", ha="center", va="center", fontsize=12,
                color=GRIS)
        ax.text(*p(-0.28, k), f"${k}i$", ha="center", va="center", fontsize=12,
                color=GRIS)

    # el cuadrado donde cae a/b
    x0, y0 = p(2, 2)
    ax.add_patch(Rectangle((x0, y0), u, u, fc=TURQUESA, alpha=0.18, ec=TURQUESA,
                           lw=1.4))
    # puntos de la red
    for x in range(0, 5):
        for y in range(0, 5):
            ax.add_patch(Circle(p(x, y), 0.05, fc=GRIS, ec="none", zorder=3))

    # el disco de radio sqrt(2)/2 alrededor de q
    q = p(2, 2)
    ax.add_patch(Circle(q, u * 0.7071, fc="none", ec=AZUL, lw=1.2, ls=(0, (4, 3)),
                        zorder=2))
    ax.add_patch(Circle(q, 0.1, fc=AZUL, ec="none", zorder=4))
    ax.text(*p(0.9, 1.5), r"$q=2+2i$", ha="center", va="center",
            fontsize=14, color=AZUL)

    z = p(2.4, 2.2)
    ax.add_patch(Circle(z, 0.09, fc=NARANJA, ec="none", zorder=5))
    ax.text(p(3.12, 2.5)[0], p(3.12, 2.5)[1], r"$\frac{a}{b}=\frac{12}{5}+\frac{11}{5}\,i$",
            ha="left", va="center", fontsize=16, color=NARANJA)
    ax.add_patch(FancyArrowPatch(z, q, arrowstyle="-|>", mutation_scale=12,
                                 color=LINEA, lw=1.2, shrinkA=6, shrinkB=7, zorder=4))
    guardar(fig, "anillos-division-gauss.svg")


def es_primo(n):
    if n < 2:
        return False
    k = 2
    while k * k <= n:
        if n % k == 0:
            return False
        k += 1
    return True


def tipo_primo_gauss(a, b):
    """0 si no es primo de Gauss; 1 asociado de 1+i; 2 norma p = 1 mod 4;
    3 primo p = 3 mod 4 (en los ejes)."""
    if a == 0 or b == 0:
        m = abs(a) + abs(b)
        return 3 if es_primo(m) and m % 4 == 3 else 0
    n = a * a + b * b
    if not es_primo(n):
        return 0
    return 1 if n == 2 else 2


def primos_gauss():
    R = 9
    c = 0.33
    lado = c * (2 * R + 1)
    fig, ax = lienzo(lado + 1.0, lado + 1.55)
    ox, oy = 0.5 + c * (R + 0.5), 1.15 + c * (R + 0.5)
    ax.plot([ox - c * (R + 0.5), ox + c * (R + 0.5)], [oy, oy], color="#d6d6d6", lw=1)
    ax.plot([ox, ox], [oy - c * (R + 0.5), oy + c * (R + 0.5)], color="#d6d6d6", lw=1)
    colores = {1: MORADO, 2: AZUL, 3: NARANJA}
    for a in range(-R, R + 1):
        for b in range(-R, R + 1):
            x, y = ox + c * a, oy + c * b
            t = tipo_primo_gauss(a, b)
            if t:
                ax.add_patch(Rectangle((x - c * 0.45, y - c * 0.45), c * 0.9, c * 0.9,
                                       fc=colores[t], alpha=0.75, ec="none", zorder=3))
            else:
                ax.add_patch(Circle((x, y), 0.025, fc=GRIS, ec="none", zorder=2))
    ax.add_patch(Circle((ox, oy), 0.05, fc=TINTA, ec="none", zorder=4))
    leyenda = [(MORADO, r"asociados de $1+i$"),
               (AZUL, r"$a+bi$ con $a^2+b^2=p\equiv 1\ (4)$"),
               (NARANJA, r"$p\equiv 3\ (4)$ y sus asociados")]
    xs = [0.55, 2.35, 5.0]
    for (col, txt), x in zip(leyenda, xs):
        ax.add_patch(Rectangle((x, 0.42), 0.2, 0.2, fc=col, alpha=0.75, ec="none"))
        ax.text(x + 0.3, 0.52, txt, ha="left", va="center", fontsize=10.5, color=TINTA)
    guardar(fig, "anillos-primos-de-gauss.svg")


def cuerpo_de_cuatro():
    # elementos c0 + c1·α codificados como 2 bits (c0, c1)
    etiquetas = [r"$0$", r"$1$", r"$\alpha$", r"$\alpha+1$"]
    codigo = [(0, 0), (1, 0), (0, 1), (1, 1)]
    indice = {v: k for k, v in enumerate(codigo)}

    def suma(i, j):
        a, b = codigo[i], codigo[j]
        return indice[((a[0] + b[0]) % 2, (a[1] + b[1]) % 2)]

    def producto(i, j):
        a0, a1 = codigo[i]
        b0, b1 = codigo[j]
        # (a0 + a1 x)(b0 + b1 x) con x^2 = x + 1
        c0 = a0 * b0 + a1 * b1
        c1 = a0 * b1 + a1 * b0 + a1 * b1
        return indice[(c0 % 2, c1 % 2)]

    colores = [GRIS, TURQUESA, AZUL, VERDE]
    sumas = [[suma(i, j) for j in range(4)] for i in range(4)]
    productos = [[producto(i, j) for j in range(4)] for i in range(4)]
    fig, ax = lienzo(9.6, 4.4)
    c = 0.74
    tabla(ax, 0.55, 4.0, c, etiquetas, sumas, colores, r"$+$", tam=15)
    tabla(ax, 5.15, 4.0, c, etiquetas, productos, colores, r"$\cdot$", tam=15)
    guardar(fig, "anillos-cuerpo-de-cuatro.svg")


def normas_z_raiz_menos_5():
    import math
    from matplotlib.patches import Circle as Circ
    fig, ax = lienzo(6.4, 6.2)
    u = 0.55
    o = (3.2, 3.1)
    r5 = math.sqrt(5)

    def p(a, b):
        return (o[0] + u * a, o[1] + u * b * r5)

    ax.annotate("", xy=(o[0] + 2.95, o[1]), xytext=(o[0] - 2.95, o[1]),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=0.9))
    ax.annotate("", xy=(o[0], o[1] + 2.85), xytext=(o[0], o[1] - 2.85),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=0.9))
    estilos = {2: (ROJO, (0, (3, 3))), 3: (ROJO, (0, (3, 3))), 4: (AZUL, "-"),
               6: (VERDE, "-"), 9: (NARANJA, "-")}
    for n, (col, ls) in estilos.items():
        ax.add_patch(Circ(o, u * math.sqrt(n), fill=False, ec=col, lw=1.6, ls=ls,
                          alpha=0.85, zorder=2))
    for a in range(-5, 6):
        for b in range(-2, 3):
            x, y = p(a, b)
            if abs(x - o[0]) > 2.85 or abs(y - o[1]) > 2.75:
                continue
            ax.add_patch(Circ((x, y), 0.07, fc=TINTA, ec="none", zorder=4))
    for (a, b, t, dx, dy) in [(2, 0, r"$2$", 0.12, -0.28), (3, 0, r"$3$", 0.12, -0.28),
                              (1, 1, r"$1+\sqrt{-5}$", 0.12, 0.12),
                              (1, -1, r"$1-\sqrt{-5}$", 0.12, -0.3)]:
        x, y = p(a, b)
        ax.text(x + dx, y + dy, t, fontsize=12, color=TINTA)
    guardar(fig, "anillos-normas-z-raiz-menos-5.svg")


if __name__ == "__main__":
    normas_z_raiz_menos_5()
    division_gauss()
    primos_gauss()
    cuerpo_de_cuatro()
