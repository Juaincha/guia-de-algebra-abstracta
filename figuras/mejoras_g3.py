"""Figuras agregadas en la mejora final de «Teoría de Módulos», «Teoría de
Representaciones» y «Teoría de Categorías» (grupo g3)."""
import math

from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle

from estilo import (AZUL, GRIS, LINEA, MORADO, NARANJA, TINTA, TURQUESA, VERDE, guardar,
                    lienzo)


def flecha(ax, a, b, color, lw=1.8, punteada=False, sa=16, sb=16, rad=0.0, ms=16):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=ms, color=color,
                                 lw=lw, shrinkA=sa, shrinkB=sb,
                                 ls=(0, (4, 3)) if punteada else "-",
                                 connectionstyle=f"arc3,rad={rad}", zorder=3))


def texto(ax, p, t, color=TINTA, tam=16, ha="center"):
    ax.text(p[0], p[1], t, fontsize=tam, color=color, ha=ha, va="center", zorder=5)


# ---------------------------------------------------------------- Módulos

def operador_en_el_plano():
    """T(a,b)=(2a,3b): v, x·v, x²·v y (x²-1)·v en el plano."""
    u = 0.42
    o = (0.75, 0.6)
    fig, ax = lienzo(4.0, 5.0)

    def p(x, y):
        return (o[0] + u * x, o[1] + u * y)

    for k in range(0, 6):
        ax.plot([p(k, 0)[0]] * 2, [p(0, 0)[1], p(0, 10)[1]], color="#e6e6e6", lw=0.8, zorder=1)
    for k in range(0, 11):
        ax.plot([p(0, 0)[0], p(5.6, 0)[0]], [p(0, k)[1]] * 2, color="#e6e6e6", lw=0.8, zorder=1)
    ax.annotate("", xy=p(6.2, 0), xytext=p(-0.3, 0),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.1))
    ax.annotate("", xy=p(0, 10.6), xytext=p(0, -0.3),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.1))
    for k in (1, 2, 3, 4, 5):
        texto(ax, (p(k, 0)[0], p(k, 0)[1] - 0.2), rf"${k}$", LINEA, 10)
    for k in (1, 3, 8, 9):
        texto(ax, (p(0, k)[0] - 0.2, p(0, k)[1]), rf"${k}$", LINEA, 10)

    T = lambda v: (2 * v[0], 3 * v[1])  # noqa: E731
    v = (1, 1)
    xv = T(v)
    x2v = T(xv)
    w = (x2v[0] - v[0], x2v[1] - v[1])
    assert xv == (2, 3) and x2v == (4, 9) and w == (3, 8)

    for q, col in [(v, AZUL), (xv, VERDE), (x2v, NARANJA), (w, MORADO)]:
        ax.add_patch(FancyArrowPatch(p(0, 0), p(*q), arrowstyle="-|>", mutation_scale=14,
                                     color=col, lw=2.0, shrinkA=0, shrinkB=0, zorder=3))
    # -v trasladado desde x²·v hasta (x²-1)·v
    ax.add_patch(FancyArrowPatch(p(*x2v), p(*w), arrowstyle="-|>", mutation_scale=12,
                                 color=GRIS, lw=1.6, ls=(0, (3, 2)), shrinkA=2, shrinkB=2,
                                 zorder=3))
    texto(ax, (p(*v)[0] + 0.3, p(*v)[1] - 0.05), r"$v$", AZUL, 15)
    texto(ax, (p(*xv)[0] + 0.45, p(*xv)[1]), r"$x\cdot v$", VERDE, 15)
    texto(ax, (p(*x2v)[0] + 0.15, p(*x2v)[1] + 0.25), r"$x^2\cdot v$", NARANJA, 15)
    texto(ax, (p(1.25, 9.6)[0], p(1.25, 9.6)[1]), r"$(x^2-1)\cdot v$", MORADO, 15)
    texto(ax, (p(3.5, 8.5)[0] + 0.3, p(3.5, 8.5)[1] - 0.2), r"$-v$", GRIS, 13)
    guardar(fig, "modulos-operador-en-el-plano.svg")


def factores_invariantes():
    """Z2+Z2+Z4+Z3+Z9: potencias por primo en columnas, producto = d_i."""
    pot = {2: [4, 2, 2], 3: [9, 3, 1]}
    d = [pot[2][j] * pot[3][j] for j in range(3)]
    assert d == [36, 6, 2] and d[2] * d[1] * d[0] == 2 * 2 * 4 * 3 * 9
    assert d[1] % d[2] == 0 and d[0] % d[1] == 0

    fig, ax = lienzo(6.0, 3.9)
    c = 0.95
    x0 = 1.55
    ys = [3.0, 2.05, 0.85]
    cols = [AZUL, VERDE]
    for i, (pr, fila) in enumerate(pot.items()):
        texto(ax, (x0 - 0.75, ys[i]), rf"$p={pr}$", TINTA, 15)
        for j, n in enumerate(fila):
            x = x0 + j * c
            gris = n == 1
            ax.add_patch(FancyBboxPatch((x - c / 2 + 0.06, ys[i] - 0.36), c - 0.12, 0.72,
                                        boxstyle="round,pad=0,rounding_size=0.08",
                                        fc="#eeeeee" if gris else cols[i],
                                        alpha=1 if gris else 0.28, ec="none", zorder=1))
            texto(ax, (x, ys[i]), rf"${n}$", GRIS if gris else TINTA, 17)
    yl = (ys[1] + ys[2]) / 2 + 0.05
    ax.plot([x0 - c / 2, x0 + 2.5 * c], [yl, yl], color=LINEA, lw=1.4)
    texto(ax, (x0 - 0.75, yl), r"$\times$", LINEA, 17)
    for j, n in enumerate(d):
        x = x0 + j * c
        ax.add_patch(FancyBboxPatch((x - c / 2 + 0.06, ys[2] - 0.36), c - 0.12, 0.72,
                                    boxstyle="round,pad=0,rounding_size=0.08",
                                    fc=NARANJA, alpha=0.32, ec="none", zorder=1))
        texto(ax, (x, ys[2]), rf"${n}$", TINTA, 17)
        texto(ax, (x, ys[2] - 0.55), rf"$d_{3 - j}$", NARANJA, 13)
    texto(ax, (x0 + 3.15 * c, ys[2]), r"$2 \mid 6 \mid 36$", TINTA, 13, ha="left")
    guardar(fig, "abelianos-de-divisores-a-factores.svg")


# ------------------------------------------------------- Representaciones

def valores_propios_rotacion():
    """Raíces cúbicas de la unidad; ω+ω² = -1 es la traza de ρ(r)."""
    fig, ax = lienzo(5.0, 4.6)
    R = 1.45
    o = (2.75, 2.3)

    def p(z):
        return (o[0] + R * z.real, o[1] + R * z.imag)

    w = complex(math.cos(2 * math.pi / 3), math.sin(2 * math.pi / 3))
    s = w + w ** 2
    assert abs(s - (-1)) < 1e-12
    ax.annotate("", xy=(o[0] + R + 0.55, o[1]), xytext=(o[0] - R - 0.55, o[1]),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.0))
    ax.annotate("", xy=(o[0], o[1] + R + 0.5), xytext=(o[0], o[1] - R - 0.5),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.0))
    ax.add_patch(Circle(o, R, fc="none", ec=GRIS, lw=1.2, zorder=1))
    # paralelogramo de la suma
    for a, b in [(w, s), (w ** 2, s)]:
        ax.plot([p(a)[0], p(b)[0]], [p(a)[1], p(b)[1]], color=GRIS, lw=1.1, ls=(0, (3, 2)),
                zorder=2)
    for z, col in [(w, AZUL), (w ** 2, AZUL), (s, NARANJA)]:
        ax.add_patch(FancyArrowPatch(o, p(z), arrowstyle="-|>", mutation_scale=13, color=col,
                                     lw=1.9, shrinkA=0, shrinkB=3, zorder=3))
    for z, col in [(1, GRIS), (w, AZUL), (w ** 2, AZUL), (s, NARANJA)]:
        ax.add_patch(Circle(p(complex(z)), 0.07, fc=col, ec="none", zorder=4))
    texto(ax, (p(1)[0] + 0.22, p(1)[1] + 0.25), r"$1$", GRIS, 15)
    texto(ax, (p(w)[0] - 0.05, p(w)[1] + 0.3), r"$\omega$", AZUL, 17)
    texto(ax, (p(w ** 2)[0] - 0.05, p(w ** 2)[1] - 0.32), r"$\omega^2$", AZUL, 17)
    texto(ax, (p(s)[0] - 0.12, p(s)[1] + 0.32), r"$\omega+\omega^2=-1$", NARANJA, 14,
          ha="right")
    guardar(fig, "representaciones-valores-propios-rotacion.svg")


def regular_por_bloques():
    """Matriz de la representación regular en una base adecuada: bloques de S3 y D4."""
    fig, ax = lienzo(9.4, 5.05)
    c = 0.42
    casos = [
        (0.75, [(1, TURQUESA), (1, AZUL), (2, NARANJA), (2, NARANJA)], r"$S_3$",
         r"$1^2+1^2+2^2=6$"),
        (5.15, [(1, TURQUESA), (1, AZUL), (1, VERDE), (1, MORADO), (2, NARANJA),
                (2, NARANJA)], r"$D_4$", r"$1^2+1^2+1^2+1^2+2^2=8$"),
    ]
    for x0, bloques, nombre, suma in casos:
        n = sum(b for b, _ in bloques)
        assert n == sum(b * b for b, _ in {(b, col): 0 for b, col in bloques})
        ox = x0 + (8 - n) * c / 2
        oy = 1.35 + n * c  # borde superior; todas las matrices apoyadas en y=1.35
        for i in range(n + 1):
            ax.plot([ox, ox + n * c], [oy - i * c] * 2, color="#e3e3e3", lw=0.7, zorder=1)
            ax.plot([ox + i * c] * 2, [oy, oy - n * c], color="#e3e3e3", lw=0.7, zorder=1)
        k = 0
        for b, col in bloques:
            ax.add_patch(Rectangle((ox + k * c + 0.03, oy - (k + b) * c + 0.03),
                                   b * c - 0.06, b * c - 0.06, fc=col, alpha=0.55,
                                   ec="none", zorder=2))
            k += b
        ax.add_patch(Rectangle((ox, oy - n * c), n * c, n * c, fc="none", ec=LINEA, lw=1.3,
                               zorder=3))
        cx = x0 + 4 * c
        texto(ax, (cx, 1.0), nombre, TINTA, 16)
        texto(ax, (cx, 0.48), suma, TINTA, 14)
    guardar(fig, "representaciones-regular-por-bloques.svg")


def inducida_s3():
    """Ind de A3 a S3: dos copias de W, c actúa en cada una, t las intercambia."""
    import cmath
    w = cmath.exp(2j * math.pi / 3)
    # comprobaciones: c t = t c^2 en S3 (como permutaciones)
    comp = lambda a, b: tuple(a[b[i]] for i in range(3))  # noqa: E731
    c_ = (1, 2, 0)
    t_ = (1, 0, 2)
    assert comp(c_, t_) == comp(t_, comp(c_, c_))
    assert abs(w + w ** 2 + 1) < 1e-12

    fig, ax = lienzo(6.4, 3.35)
    A, B = (1.75, 1.42), (4.65, 1.42)
    for q, t, sub in [(A, r"$e\,W$", r"$A_3$"), (B, r"$t\,W$", r"$tA_3$")]:
        ax.add_patch(FancyBboxPatch((q[0] - 0.55, q[1] - 0.38), 1.1, 0.76,
                                    boxstyle="round,pad=0,rounding_size=0.18",
                                    fc=TURQUESA, alpha=0.18, ec=LINEA, lw=1.2, zorder=2))
        texto(ax, q, t, TINTA, 17)
        texto(ax, (q[0], q[1] - 0.68), sub, GRIS, 13)
    # bucles de c sobre cada copia
    for q, et in [(A, r"$c:\ \omega$"), (B, r"$c:\ \omega^2$")]:
        ax.add_patch(FancyArrowPatch((q[0] - 0.32, q[1] + 0.4), (q[0] + 0.32, q[1] + 0.4),
                                     arrowstyle="-|>", mutation_scale=14, color=AZUL, lw=1.8,
                                     connectionstyle="arc3,rad=-1.5", zorder=3))
        texto(ax, (q[0], q[1] + 1.2), et, AZUL, 15)
    # t intercambia las copias
    flecha(ax, (A[0] + 0.58, A[1] + 0.15), (B[0] - 0.58, B[1] + 0.15), NARANJA, sa=2, sb=2,
           rad=-0.25)
    flecha(ax, (B[0] - 0.58, B[1] - 0.15), (A[0] + 0.58, A[1] - 0.15), NARANJA, sa=2, sb=2,
           rad=-0.25)
    texto(ax, ((A[0] + B[0]) / 2, A[1] + 0.62), r"$t:\ 1$", NARANJA, 15)
    texto(ax, ((A[0] + B[0]) / 2, A[1] - 0.62), r"$t:\ 1$", NARANJA, 15)
    guardar(fig, "representaciones-inducida-s3.svg")


# ------------------------------------------------------------ Categorías

def yoneda_cuadrado():
    fig, ax = lienzo(9.4, 4.0)
    # cuadrado de conjuntos
    tl, tr, bl, br = (1.35, 3.0), (4.05, 3.0), (1.35, 0.95), (4.05, 0.95)
    for q, t in [(tl, r"$\mathrm{Hom}(A,A)$"), (tr, r"$\mathrm{Hom}(A,X)$"),
                 (bl, r"$F(A)$"), (br, r"$F(X)$")]:
        texto(ax, q, t, TINTA, 15)
    flecha(ax, tl, tr, AZUL, sa=52, sb=52)
    texto(ax, (2.7, 3.32), r"$\varphi_*$", AZUL, 15)
    flecha(ax, bl, br, AZUL, sa=28, sb=28)
    texto(ax, (2.7, 1.27), r"$F(\varphi)$", AZUL, 15)
    flecha(ax, tl, bl, NARANJA, sa=14, sb=14)
    texto(ax, (1.2, 1.97), r"$\eta_A$", NARANJA, 15, ha="right")
    flecha(ax, tr, br, NARANJA, sa=14, sb=14)
    texto(ax, (4.2, 1.97), r"$\eta_X$", NARANJA, 15, ha="left")
    # cuadrado de elementos
    tl, tr, bl, br = (6.0, 3.0), (8.35, 3.0), (6.0, 0.95), (8.35, 0.95)
    for q, t, col in [(tl, r"$\mathrm{id}_A$", TINTA), (tr, r"$\varphi$", TINTA),
                      (bl, r"$u$", VERDE), (br, r"$F(\varphi)(u)$", VERDE)]:
        texto(ax, q, t, col, 16)
    for a, b, col, sa, sb in [(tl, tr, AZUL, 22, 12), (bl, br, AZUL, 12, 42),
                              (tl, bl, NARANJA, 14, 14), (tr, br, NARANJA, 14, 14)]:
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="]->,widthA=0.45,lengthA=0", mutation_scale=12, color=col,
                                     lw=1.6, shrinkA=sa, shrinkB=sb, zorder=3))
    ax.plot([5.15, 5.15], [0.5, 3.5], color="#dddddd", lw=1.0)
    guardar(fig, "categorias-yoneda-cuadrado.svg")


def objeto_libre():
    fig, ax = lienzo(6.4, 4.4)
    S, UF, UX = (1.0, 1.0), (3.55, 1.0), (3.55, 3.4)
    FS, X = (5.45, 1.0), (5.45, 3.4)
    # S --iota--> U(F(S)), f: S -> U(X), U(fbar): U(F(S)) -> U(X)
    texto(ax, S, r"$S$", TINTA, 17)
    texto(ax, UF, r"$U(F(S))$", TINTA, 16)
    texto(ax, UX, r"$U(X)$", TINTA, 16)
    flecha(ax, S, UF, VERDE, sa=12, sb=38)
    texto(ax, (2.05, 0.72), r"$\iota$", VERDE, 16)
    flecha(ax, S, UX, AZUL, sa=14, sb=24)
    texto(ax, (2.0, 2.45), r"$f$", AZUL, 16, ha="right")
    flecha(ax, UF, UX, NARANJA, sa=14, sb=14, punteada=True)
    texto(ax, (3.42, 2.2), r"$U(\bar f)$", NARANJA, 15, ha="right")
    # en C
    texto(ax, FS, r"$F(S)$", TINTA, 16)
    texto(ax, X, r"$X$", TINTA, 17)
    flecha(ax, FS, X, NARANJA, sa=14, sb=14, punteada=True)
    texto(ax, (5.6, 2.2), r"$\bar f$", NARANJA, 16, ha="left")
    ax.plot([4.5, 4.5], [0.45, 3.95], color="#dddddd", lw=1.0)
    texto(ax, (2.3, 4.0), r"$\mathbf{Set}$", GRIS, 13)
    texto(ax, (5.45, 4.0), r"$\mathcal{C}$", GRIS, 14)
    guardar(fig, "categorias-objeto-libre.svg")


if __name__ == "__main__":
    operador_en_el_plano()
    factores_invariantes()
    valores_propios_rotacion()
    regular_por_bloques()
    inducida_s3()
    yoneda_cuadrado()
    objeto_libre()
