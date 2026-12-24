"""Figuras de la sección «Teoría Algebraica de Números»."""
import math

from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

from estilo import AZUL, GRIS, LINEA, NARANJA, TINTA, TURQUESA, VERDE, guardar, lienzo


def redes_cuadraticas():
    fig, ax = lienzo(11.0, 5.2)
    u = 0.62
    centros = [(2.75, 2.75), (8.25, 2.75)]
    r = 2.2

    def ejes(c):
        for dx, dy in [(1, 0), (0, 1)]:
            ax.annotate("", xy=(c[0] + r * dx + 0.1 * dx, c[1] + r * dy + 0.1 * dy),
                        xytext=(c[0] - r * dx - 0.1 * dx, c[1] - r * dy - 0.1 * dy),
                        arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=0.9), zorder=1)

    # Enteros de Gauss
    c = centros[0]
    ejes(c)
    for a in range(-3, 4):
        for b in range(-3, 4):
            x, y = c[0] + u * a, c[1] + u * b
            if abs(x - c[0]) <= r and abs(y - c[1]) <= r:
                ax.add_patch(Circle((x, y), 0.09, fc=AZUL, ec="none", zorder=3))
    ax.text(c[0] + u + 0.08, c[1] - 0.12, r"$1$", fontsize=13, color=TINTA, va="top")
    ax.text(c[0] + 0.1, c[1] + u + 0.04, r"$i$", fontsize=13, color=TINTA, va="bottom")
    ax.text(c[0], 0.22, r"$\mathbb{Z}[i]$", ha="center", fontsize=16, color=TINTA)

    # Z[omega], con Z[sqrt(-3)] destacado
    c = centros[1]
    ejes(c)
    h = math.sqrt(3) / 2
    for a in range(-6, 7):
        for b in range(-4, 5):
            # elemento a/2 + b*sqrt(3)/2 * i con a = b mod 2
            if (a - b) % 2:
                continue
            x, y = c[0] + u * a / 2, c[1] + u * b * h
            if abs(x - c[0]) > r or abs(y - c[1]) > r:
                continue
            grande = b % 2 == 0
            ax.add_patch(Circle((x, y), 0.12 if grande else 0.08,
                                fc=NARANJA if grande else VERDE, ec="none", zorder=3))
    ax.text(c[0] + u + 0.08, c[1] - 0.12, r"$1$", fontsize=13, color=TINTA, va="top")
    ax.text(c[0] - u / 2 - 0.05, c[1] + u * h + 0.08, r"$\omega$", fontsize=14,
            color=TINTA, ha="right", va="bottom")
    ax.text(c[0], 0.22, r"$\mathbb{Z}[\omega] \supset \mathbb{Z}[\sqrt{-3}]$", ha="center",
            fontsize=16, color=TINTA)
    guardar(fig, "numeros-redes-cuadraticas.svg")


def residuos_mod_11():
    fig, ax = lienzo(4.4, 4.4)
    c = (2.2, 2.2)
    R = 1.5
    residuos = {(k * k) % 11 for k in range(1, 11)}
    ax.add_patch(Circle(c, R, fc="none", ec=GRIS, lw=1.0, zorder=1))
    for k in range(11):
        t = math.pi / 2 - 2 * math.pi * k / 11
        p = (c[0] + R * math.cos(t), c[1] + R * math.sin(t))
        if k == 0:
            color = "white"
        elif k in residuos:
            color = TURQUESA
        else:
            color = NARANJA
        ax.add_patch(Circle(p, 0.25, fc=color, ec=LINEA, lw=1.1, zorder=3, alpha=0.9))
        ax.text(p[0], p[1], rf"${k}$", fontsize=13, color=TINTA, ha="center", va="center", zorder=4)
    ax.text(c[0], c[1], r"$\mathbb{Z}_{11}$", fontsize=16, color=TINTA, ha="center", va="center")
    guardar(fig, "numeros-residuos-mod-11.svg")


def red_eisenstein():
    p, q = 11, 7
    a, b = (p - 1) // 2, (q - 1) // 2
    u = 0.7
    fig, ax = lienzo(5.6, 3.9)
    o = (0.75, 0.6)

    def pt(x, y):
        return (o[0] + u * x, o[1] + u * y)

    ax.plot([pt(0, 0)[0], pt(a + 0.6, 0)[0]], [pt(0, 0)[1]] * 2, color=LINEA, lw=1.1)
    ax.plot([pt(0, 0)[0]] * 2, [pt(0, 0)[1], pt(0, b + 0.6)[1]], color=LINEA, lw=1.1)
    ax.add_patch(Rectangle(pt(0, 0), u * p / 2, u * q / 2, fc="none", ec=GRIS, lw=1.0, ls="--"))
    ax.plot([pt(0, 0)[0], pt(p / 2, q / 2)[0]], [pt(0, 0)[1], pt(p / 2, q / 2)[1]], color=TINTA, lw=1.4)
    for x in range(1, a + 1):
        for y in range(1, b + 1):
            abajo = y < x * q / p
            ax.add_patch(Circle(pt(x, y), 0.11, fc=AZUL if abajo else NARANJA, ec="none", zorder=3))
    for x in range(1, a + 1):
        ax.text(pt(x, 0)[0], pt(x, 0)[1] - 0.22, rf"${x}$", fontsize=12, color=TINTA, ha="center", va="top")
    for y in range(1, b + 1):
        ax.text(pt(0, y)[0] - 0.18, pt(0, y)[1], rf"${y}$", fontsize=12, color=TINTA, ha="right", va="center")
    ax.text(pt(p / 2, q / 2)[0] + 0.1, pt(p / 2, q / 2)[1] + 0.05, r"$y=\frac{7}{11}x$", fontsize=13,
            color=TINTA, ha="left", va="bottom")
    guardar(fig, "numeros-red-eisenstein.svg")


def pell_2():
    u = 0.42
    fig, ax = lienzo(8.8, 6.3)
    ox, oy = 0.55, 0.6

    def P(x, y):
        return (ox + u * x, oy + u * y)

    ax.annotate("", xy=P(19.6, 0), xytext=P(-0.3, 0),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.0))
    ax.annotate("", xy=P(0, 13.2), xytext=P(0, -0.3),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.0))
    ax.text(*P(19.5, -0.7), r"$x$", fontsize=14, color=TINTA, ha="center", va="center")
    ax.text(*P(-0.7, 13.0), r"$y$", fontsize=14, color=TINTA, ha="center", va="center")
    for y in range(0, 13):
        for x in range(0, 19):
            ax.add_patch(Circle(P(x, y), 0.025, fc=GRIS, ec="none", alpha=0.5, zorder=1))
    ys = [k / 50 for k in range(0, 50 * 13 + 1)]
    xs = [math.sqrt(1 + 2 * y * y) for y in ys]
    pts = [P(x, y) for x, y in zip(xs, ys) if x <= 19.3]
    ax.plot([q[0] for q in pts], [q[1] for q in pts], color=AZUL, lw=1.8, zorder=2)
    sol = [(1, 0), (3, 2), (17, 12)]
    etq = [r"$(1,0)$", r"$(3,2)$", r"$(17,12)$"]
    desp = [(0.25, 0.32), (0.28, -0.05), (-0.25, 0.3)]
    alin = ["left", "left", "right"]
    for (x, y), e, (dx, dy), al in zip(sol, etq, desp, alin):
        q = P(x, y)
        ax.add_patch(Circle(q, 0.11, fc=NARANJA, ec="none", zorder=5))
        ax.text(q[0] + dx, q[1] + dy, e, fontsize=14, color=TINTA, ha=al, va="center", zorder=6)
    for a, b in [(sol[0], sol[1]), (sol[1], sol[2])]:
        ax.add_patch(FancyArrowPatch(P(*a), P(*b), arrowstyle="-|>", mutation_scale=14,
                                     color=NARANJA, lw=1.4, shrinkA=9, shrinkB=9,
                                     connectionstyle="arc3,rad=-0.3", zorder=4))
    ax.text(*P(0.4, 3.3), r"$\cdot(3+2\sqrt{2})$", fontsize=13, color=NARANJA,
            ha="left", va="center")
    ax.text(*P(6.0, 9.2), r"$\cdot(3+2\sqrt{2})$", fontsize=13, color=NARANJA,
            ha="right", va="center")
    ax.text(*P(13.5, 4.2), r"$x^2-2y^2=1$", fontsize=15, color=AZUL, ha="left", va="center")
    guardar(fig, "numeros-pell-2.svg")


def palomar_p():
    r5 = math.sqrt(5)
    u = 0.95
    fig, ax = lienzo(8.2, 6.2)
    ox, oy = 3.4, 3.35

    def P(a, b):
        return (ox + u * a, oy + u * r5 * b)

    rect = Rectangle((P(0, 0)[0] - 0.45, P(0, 0)[1] - 0.3), u + 0.9, u * r5 + 0.85,
                     fc="none", ec=GRIS, lw=1.4, ls=(0, (5, 3)), zorder=1)
    ax.add_patch(rect)
    for a in range(-3, 5):
        for b in range(-1, 2):
            enP = (a - b) % 2 == 0
            col = NARANJA if enP else AZUL
            ax.add_patch(Circle(P(a, b), 0.14, fc=col, ec="none", alpha=0.85, zorder=3))
    etiquetas = {(0, 0): r"$0$", (1, 0): r"$1$", (0, 1): r"$\sqrt{-5}$",
                 (1, 1): r"$1+\sqrt{-5}$"}
    for (a, b), e in etiquetas.items():
        x, y = P(a, b)
        ax.text(x, y + 0.34, e, fontsize=13, color=TINTA, ha="center", va="center", zorder=4)
    ax.add_patch(Circle((0.55, 0.42), 0.11, fc=NARANJA, ec="none"))
    ax.text(0.75, 0.42, r"$\in P$", fontsize=12, color=TINTA, ha="left", va="center")
    ax.add_patch(Circle((2.05, 0.42), 0.11, fc=AZUL, ec="none"))
    ax.text(2.25, 0.42, r"$\notin P$", fontsize=12, color=TINTA, ha="left", va="center")
    guardar(fig, "numeros-palomar-p.svg")


def _ciclo(ax, cx, cy, R, etiquetas, texto, color=NARANJA, r_nodo=0.32):
    n = len(etiquetas)
    pos = []
    for k in range(n):
        t = math.pi / 2 - 2 * math.pi * k / n
        pos.append((cx + R * math.cos(t), cy + R * math.sin(t)))
    for k in range(n):
        a, b = pos[k], pos[(k + 1) % n]
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=13, color=color,
                                     lw=1.4, shrinkA=19, shrinkB=19,
                                     connectionstyle="arc3,rad=-0.18", zorder=2))
    for (x, y), et in zip(pos, etiquetas):
        col = TURQUESA if et == "$1$" else AZUL
        ax.add_patch(Circle((x, y), r_nodo, fc=col, alpha=0.3, ec="none", zorder=3))
        ax.text(x, y, et, ha="center", va="center", fontsize=14, color=TINTA, zorder=4)
    ax.text(cx, cy, texto, ha="center", va="center", fontsize=14, color=color)


def raiz_primitiva_7():
    fig, ax = lienzo(8.6, 4.6)
    _ciclo(ax, 2.5, 2.35, 1.6, ["$3$", "$2$", "$6$", "$4$", "$5$", "$1$"], r"$\cdot 3$")
    _ciclo(ax, 6.6, 2.35, 1.05, ["$2$", "$4$", "$1$"], r"$\cdot 2$", color=GRIS)
    ax.text(2.5, 0.25, r"$\langle 3 \rangle=\mathbb{Z}_7^\times$", ha="center", va="center",
            fontsize=14, color=TINTA)
    ax.text(6.6, 0.25, r"$\langle 2 \rangle \neq \mathbb{Z}_7^\times$", ha="center",
            va="center", fontsize=14, color=TINTA)
    guardar(fig, "numeros-raiz-primitiva-7.svg")


def unidades_9_y_8():
    fig, ax = lienzo(8.6, 4.6)
    _ciclo(ax, 2.5, 2.35, 1.6, ["$2$", "$4$", "$8$", "$7$", "$5$", "$1$"], r"$\cdot 2$")
    ax.text(2.5, 0.25, r"$\mathbb{Z}_9^\times$", ha="center", va="center",
            fontsize=13, color=TINTA)
    c = (6.6, 2.0)
    ax.add_patch(Circle(c, 0.32, fc=TURQUESA, alpha=0.3, ec="none", zorder=3))
    ax.text(*c, "$1$", ha="center", va="center", fontsize=14, color=TINTA, zorder=4)
    for k, et in enumerate(["$3$", "$5$", "$7$"]):
        t = math.radians(150 - 60 * k)
        q = (c[0] + 1.45 * math.cos(t), c[1] + 1.45 * math.sin(t))
        ax.add_patch(Circle(q, 0.32, fc=AZUL, alpha=0.3, ec="none", zorder=3))
        ax.text(*q, et, ha="center", va="center", fontsize=14, color=TINTA, zorder=4)
        ax.add_patch(FancyArrowPatch(q, c, arrowstyle="-|>", mutation_scale=13, color=GRIS,
                                     lw=1.4, shrinkA=19, shrinkB=19, zorder=2))
    ax.text(c[0], c[1] - 0.75, r"$x^2$", ha="center", va="center", fontsize=14, color=GRIS)
    ax.text(6.6, 0.25, r"$\mathbb{Z}_8^\times$", ha="center", va="center",
            fontsize=13, color=TINTA)
    guardar(fig, "numeros-unidades-9-y-8.svg")


def sumas_dos_cuadrados():
    fig, ax = lienzo(11.0, 4.6)
    paneles = [(1.9, 21), (5.5, 25), (9.1, 65)]
    cy = 2.6
    for cx, n in paneles:
        R = math.sqrt(n)
        m = int(math.ceil(R))
        u = 1.5 / m
        puntos = [(cx + u * a, cy + u * b) for a in range(-m, m + 1) for b in range(-m, m + 1)]
        ax.plot([p[0] for p in puntos], [p[1] for p in puntos], "o", ms=2.6, color=GRIS,
                mec="none", zorder=1)
        for d in [(1, 0), (0, 1)]:
            ax.plot([cx - (m + 0.4) * u * d[0], cx + (m + 0.4) * u * d[0]],
                    [cy - (m + 0.4) * u * d[1], cy + (m + 0.4) * u * d[1]],
                    color=LINEA, lw=0.8, zorder=1)
        ax.add_patch(Circle((cx, cy), R * u, fc="none", ec=TINTA, lw=1.3, zorder=2))
        cuenta = 0
        for a in range(-m, m + 1):
            for b in range(-m, m + 1):
                if a * a + b * b == n:
                    cuenta += 1
                    color = NARANJA if a == 0 or b == 0 else AZUL
                    ax.add_patch(Circle((cx + u * a, cy + u * b), 0.075, fc=color,
                                        ec="none", zorder=3))
        ax.text(cx, 0.55, rf"$a^2+b^2={n}$", ha="center", va="center", fontsize=15,
                color=TINTA)
        ax.text(cx, 0.22, rf"$r_2({n})={cuenta}$", ha="center", va="center", fontsize=13,
                color=GRIS)
    guardar(fig, "numeros-sumas-dos-cuadrados.svg")


def _cuadrados_minimos(n):
    from itertools import product
    raiz = int(math.isqrt(n))
    for k in range(1, 5):
        for c in product(range(1, raiz + 1), repeat=k):
            if sum(x * x for x in c) == n:
                return k
    return None


def cuatro_cuadrados():
    fig, ax = lienzo(11.0, 5.5)
    colores = {1: TURQUESA, 2: AZUL, 3: VERDE, 4: NARANJA}
    lado = 0.95
    x0, y0 = 0.55, 5.23
    for n in range(1, 49):
        f, c = divmod(n - 1, 8)
        x, y = x0 + c * (lado + 0.12), y0 - (f + 1) * (lado * 0.78 + 0.08)
        ax.add_patch(Rectangle((x, y), lado, lado * 0.78, fc=colores[_cuadrados_minimos(n)],
                               ec="none", alpha=0.85, zorder=2))
        ax.text(x + lado / 2, y + lado * 0.39, rf"${n}$", ha="center", va="center",
                fontsize=14, color=TINTA, zorder=3)
    for k, (color, texto) in enumerate([(TURQUESA, "$1$"), (AZUL, "$2$"),
                                        (VERDE, "$3$"), (NARANJA, "$4$")]):
        y = 3.6 - k * 0.6
        ax.add_patch(Rectangle((9.15, y), 0.35, 0.3, fc=color, ec="none", alpha=0.85))
        ax.text(9.6, y + 0.15, texto, ha="left", va="center", fontsize=12, color=TINTA)
    guardar(fig, "numeros-cuatro-cuadrados.svg")


if __name__ == "__main__":
    residuos_mod_11()
    red_eisenstein()
    redes_cuadraticas()
    pell_2()
    palomar_p()
    raiz_primitiva_7()
    unidades_9_y_8()
    sumas_dos_cuadrados()
    cuatro_cuadrados()
