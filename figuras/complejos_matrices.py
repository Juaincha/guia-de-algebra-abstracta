"""Figuras de la sección «Números complejos y matrices»."""
import math

from matplotlib.patches import Arc, Circle, FancyArrowPatch, Polygon

from estilo import (AZUL, GRIS, LINEA, MORADO, NARANJA, TINTA, TURQUESA, VERDE, guardar,
                    lienzo)


def flecha(ax, a, b, color, lw=2.0, z=3):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=16, color=color,
                                 lw=lw, shrinkA=0, shrinkB=0, zorder=z))


def ejes(ax, p, xmin, xmax, ymin, ymax, re_im=True):
    ax.annotate("", xy=p(xmax, 0), xytext=p(xmin, 0),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.1))
    ax.annotate("", xy=p(0, ymax), xytext=p(0, ymin),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.1))
    if re_im:
        ax.text(*p(xmax - 0.05, -0.28), r"$\mathrm{Re}$", ha="center", va="center",
                fontsize=13, color=TINTA)
        ax.text(*p(-0.32, ymax - 0.05), r"$\mathrm{Im}$", ha="center", va="center",
                fontsize=13, color=TINTA)


def cuadricula(ax, p, xs, ys):
    for k in xs:
        ax.plot(*zip(p(k, ys[0]), p(k, ys[-1])), color="#ececec", lw=0.8, zorder=1)
    for k in ys:
        ax.plot(*zip(p(xs[0], k), p(xs[-1], k)), color="#ececec", lw=0.8, zorder=1)


def punteada(ax, a, b, color, lw=1.3):
    ax.plot(*zip(a, b), color=color, lw=lw, ls=(0, (4, 3)), zorder=2)


def plano_y_conjugado():
    fig, ax = lienzo(5.4, 5.6)
    u, o = 0.95, (1.0, 2.75)

    def p(x, y):
        return (o[0] + u * x, o[1] + u * y)

    cuadricula(ax, p, range(-0, 5), range(-2, 3))
    ejes(ax, p, -0.6, 4.4, -2.6, 2.7)
    for k in (1, 2, 3, 4):
        ax.text(*p(k, -0.22), rf"${k}$", ha="center", va="center", fontsize=11,
                color=GRIS)
    for k in (1, 2, -1, -2):
        ax.text(*p(-0.25, k), rf"${k}$", ha="center", va="center", fontsize=11, color=GRIS)
    # proyecciones de z = 3+2i
    punteada(ax, p(3, 0), p(3, 2), GRIS)
    punteada(ax, p(0, 2), p(3, 2), GRIS)
    punteada(ax, p(3, 0), p(3, -2), GRIS)
    # módulo
    ax.plot(*zip(p(0, 0), p(3, 2)), color=VERDE, lw=2.6, zorder=3)
    ax.text(*p(1.2, 1.15), r"$|z|=\sqrt{13}$", ha="right", va="center", fontsize=13,
            color=VERDE, rotation=0)
    # z y su conjugado
    ax.add_patch(Circle(p(3, 2), 0.075, fc=AZUL, ec="none", zorder=5))
    ax.text(*p(3.15, 2.25), r"$z=3+2i$", ha="left", va="center", fontsize=14, color=AZUL)
    ax.add_patch(Circle(p(3, -2), 0.075, fc=NARANJA, ec="none", zorder=5))
    ax.text(*p(3.15, -2.25), r"$\overline{z}=3-2i$", ha="left", va="center", fontsize=14,
            color=NARANJA)
    guardar(fig, "complejos-plano-y-conjugado.svg")


def suma_paralelogramo():
    fig, ax = lienzo(6.4, 4.6)
    u, o = 1.0, (1.55, 0.75)

    def p(x, y):
        return (o[0] + u * x, o[1] + u * y)

    cuadricula(ax, p, range(0, 5), range(0, 4))
    ejes(ax, p, -0.4, 4.6, -0.4, 3.7)
    z, w = (1, 2), (3, 1)
    s = (z[0] + w[0], z[1] + w[1])
    ax.add_patch(Polygon([p(0, 0), p(*z), p(*s), p(*w)], closed=True, fc=TURQUESA,
                         alpha=0.18, ec="none", zorder=1))
    punteada(ax, p(*z), p(*s), NARANJA)
    punteada(ax, p(*w), p(*s), AZUL)
    flecha(ax, p(0, 0), p(*z), AZUL, 2.4)
    flecha(ax, p(0, 0), p(*w), NARANJA, 2.4)
    flecha(ax, p(0, 0), p(*s), VERDE, 2.4)
    ax.text(*p(-0.15, 2.0), r"$z=1+2i$", ha="right", va="center", fontsize=13, color=AZUL)
    ax.text(*p(3.1, 0.7), r"$w=3+i$", ha="left", va="center", fontsize=13, color=NARANJA)
    ax.text(*p(3.6, 3.3), r"$z+w=4+3i$", ha="center", va="center", fontsize=13,
            color=VERDE)
    guardar(fig, "complejos-suma-paralelogramo.svg")


def producto_rotacion():
    fig, ax = lienzo(5.8, 5.0)
    u, o = 1.55, (1.2, 0.95)

    def p(x, y):
        return (o[0] + u * x, o[1] + u * y)

    ejes(ax, p, -0.5, 2.6, -0.4, 2.45)
    # circunferencia unitaria
    ax.add_patch(Arc(p(0, 0), 2 * u, 2 * u, theta1=-12, theta2=100, color=GRIS, lw=1.0,
                     ls=(0, (3, 3)), zorder=1))
    ax.text(*p(1.08, -0.17), r"$1$", ha="center", va="center", fontsize=12, color=GRIS)
    datos = [(1.25, 20, AZUL, r"$z$"), (1.5, 50, NARANJA, r"$w$"),
             (1.25 * 1.5, 70, VERDE, r"$zw$")]
    for r, ang, c, et in datos:
        t = math.radians(ang)
        q = (r * math.cos(t), r * math.sin(t))
        flecha(ax, p(0, 0), p(*q), c, 2.4)
        ax.text(*p(q[0] + 0.12 * math.cos(t), q[1] + 0.12 * math.sin(t)), et,
                ha="left" if ang < 60 else "center", va="bottom", fontsize=15, color=c)
    # ángulos
    for rad, a0, a1, c, et, pos in [(0.42, 0, 20, AZUL, r"$\alpha$", 10),
                                    (0.62, 0, 50, NARANJA, r"$\beta$", 36),
                                    (0.9, 0, 70, VERDE, r"$\alpha+\beta$", 58)]:
        ax.add_patch(Arc(p(0, 0), 2 * rad * u, 2 * rad * u, theta1=a0, theta2=a1, color=c,
                         lw=1.6, zorder=2))
    ax.text(*p(0.52 * math.cos(math.radians(9)), 0.52 * math.sin(math.radians(9))),
            r"$\alpha$", ha="left", va="center", fontsize=13, color=AZUL)
    ax.text(*p(0.74 * math.cos(math.radians(40)), 0.74 * math.sin(math.radians(40))),
            r"$\beta$", ha="left", va="center", fontsize=13, color=NARANJA)
    ax.text(*p(1.15 * math.cos(math.radians(60)), 1.15 * math.sin(math.radians(60))),
            r"$\alpha+\beta$", ha="center", va="center", fontsize=13, color=VERDE)
    guardar(fig, "complejos-producto-rotacion.svg")


def raices_sextas():
    fig, ax = lienzo(5.4, 5.2)
    u, o = 1.75, (2.7, 2.55)

    def p(x, y):
        return (o[0] + u * x, o[1] + u * y)

    ejes(ax, p, -1.35, 1.4, -1.3, 1.3, re_im=False)
    ax.add_patch(Circle(p(0, 0), u, fc="none", ec=GRIS, lw=1.0, ls=(0, (3, 3)), zorder=1))
    pts = [p(math.cos(2 * math.pi * k / 6), math.sin(2 * math.pi * k / 6)) for k in range(6)]
    ax.add_patch(Polygon(pts, closed=True, fc=TURQUESA, alpha=0.12, ec=LINEA, lw=1.2,
                         zorder=2))
    # color según el orden: 1 gris, 2 verde, 3 azul, 6 naranjo
    orden_color = {1: GRIS, 2: VERDE, 3: AZUL, 6: NARANJA}
    etiquetas = [r"$1$", r"$\zeta$", r"$\zeta^2$", r"$\zeta^3$", r"$\zeta^4$",
                 r"$\zeta^5$"]
    for k in range(6):
        orden = 6 // math.gcd(k, 6)
        c = orden_color[orden]
        ax.add_patch(Circle(pts[k], 0.09, fc=c, ec="none", zorder=5))
        t = 2 * math.pi * k / 6
        q = p(1.28 * math.cos(t), 1.2 * math.sin(t))
        ha = "center"
        if k == 0:
            q, ha = p(1.12, 0.14), "left"
        if k == 3:
            q, ha = p(-1.12, 0.16), "right"
        ax.text(*q, etiquetas[k], ha=ha, va="center", fontsize=15, color=c)
    # ángulo 2pi/6
    ax.add_patch(Arc(p(0, 0), 0.7 * u, 0.7 * u, theta1=0, theta2=60, color=NARANJA, lw=1.5,
                     zorder=3))
    ax.text(*p(0.46 * math.cos(math.radians(30)), 0.46 * math.sin(math.radians(30))),
            r"$\frac{2\pi}{6}$", ha="left", va="center", fontsize=13, color=NARANJA)
    guardar(fig, "complejos-raices-sextas.svg")


def forma(ang):
    """Una bandera sin simetrías, girada en ang grados."""
    base = [(0, 0), (1, 0), (1, 0.25), (0.35, 0.25), (0.35, 0.55), (0.75, 0.55),
            (0.75, 0.8), (0, 0.8)]
    t = math.radians(ang)
    return [(x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t))
            for x, y in base]


def rotacion_y_reflexion():
    fig, ax = lienzo(10.4, 4.9)
    u = 1.55

    # Rotación en 60 grados
    o = (2.6, 1.55)

    def p(x, y):
        return (o[0] + u * x, o[1] + u * y)

    ejes(ax, p, -1.45, 1.6, -0.55, 1.95, re_im=False)
    ax.add_patch(Polygon([p(*q) for q in forma(0)], closed=True, fc=GRIS, alpha=0.35,
                         ec=GRIS, lw=1.2, zorder=2))
    ax.add_patch(Polygon([p(*q) for q in forma(60)], closed=True, fc=AZUL, alpha=0.35,
                         ec=AZUL, lw=1.2, zorder=2))
    t = math.radians(60)
    flecha(ax, p(0, 0), p(1.3, 0), LINEA, 1.6)
    flecha(ax, p(0, 0), p(1.3 * math.cos(t), 1.3 * math.sin(t)), AZUL, 1.8)
    ax.text(*p(1.42, -0.17), r"$e_1$", ha="center", va="center", fontsize=15, color=TINTA)
    flecha(ax, p(0, 0), p(0, 1.3), LINEA, 1.6)
    ax.text(*p(0.17, 1.42), r"$e_2$", ha="center", va="center", fontsize=15, color=TINTA)
    ax.text(*p(1.3 * math.cos(t) + 0.08, 1.3 * math.sin(t) + 0.12), r"$R_\theta e_1$",
            ha="left", va="center", fontsize=15, color=AZUL)
    flecha(ax, p(0, 0), p(-1.3 * math.sin(t), 1.3 * math.cos(t)), AZUL, 1.8)
    ax.text(*p(-1.3 * math.sin(t) - 0.05, 1.3 * math.cos(t) + 0.15), r"$R_\theta e_2$",
            ha="center", va="center", fontsize=15, color=AZUL)
    ax.add_patch(Arc(p(0, 0), 2 * 1.08 * u, 2 * 1.08 * u, theta1=4, theta2=56,
                     color=NARANJA, lw=1.5, zorder=3))
    ax.text(*p(1.18 * math.cos(math.radians(30)), 1.18 * math.sin(math.radians(30))),
            r"$\theta$", ha="left", va="center", fontsize=14, color=NARANJA)

    # Reflexión en la recta de ángulo 30 grados
    o = (7.75, 1.95)

    def p(x, y):
        return (o[0] + u * x, o[1] + u * y)

    ejes(ax, p, -0.75, 1.6, -1.05, 1.65, re_im=False)
    phi = math.radians(30)
    ax.plot(*zip(p(-0.7 * math.cos(phi), -0.7 * math.sin(phi)),
                 p(1.75 * math.cos(phi), 1.75 * math.sin(phi))),
            color=NARANJA, lw=1.4, ls=(0, (5, 3)), zorder=1)
    c2, s2 = math.cos(2 * phi), math.sin(2 * phi)

    def refl(q):
        x, y = q
        return (c2 * x + s2 * y, s2 * x - c2 * y)

    ax.add_patch(Polygon([p(*q) for q in forma(0)], closed=True, fc=GRIS, alpha=0.35,
                         ec=GRIS, lw=1.2, zorder=2))
    ax.add_patch(Polygon([p(*refl(q)) for q in forma(0)], closed=True, fc=VERDE,
                         alpha=0.35, ec=VERDE, lw=1.2, zorder=2))
    ax.add_patch(Arc(p(0, 0), 2 * 0.55 * u, 2 * 0.55 * u, theta1=180, theta2=210,
                     color=NARANJA, lw=1.5, zorder=3))
    ax.text(*p(0.68 * math.cos(math.radians(196)), 0.68 * math.sin(math.radians(196))),
            r"$\varphi$", ha="right", va="center", fontsize=15, color=NARANJA)
    ax.text(*p(1.78 * math.cos(phi), 1.78 * math.sin(phi) + 0.12), r"$S_\varphi$",
            ha="center", va="bottom", fontsize=15, color=VERDE)
    guardar(fig, "complejos-rotacion-y-reflexion.svg")


def determinante_area():
    fig, ax = lienzo(10.0, 4.6)
    u = 0.95

    def panel(o, v1, v2, color, et):
        def p(x, y):
            return (o[0] + u * x, o[1] + u * y)

        cuadricula(ax, p, range(0, 5), range(0, 4))
        ejes(ax, p, -0.3, 4.5, -0.3, 3.5, re_im=False)
        ax.add_patch(Polygon([p(0, 0), p(1, 0), p(1, 1), p(0, 1)], closed=True, fc=GRIS,
                             alpha=0.35, ec="none", zorder=2))
        s = (v1[0] + v2[0], v1[1] + v2[1])
        ax.add_patch(Polygon([p(0, 0), p(*v1), p(*s), p(*v2)], closed=True, fc=color,
                             alpha=0.22, ec=color, lw=1.2, zorder=2))
        flecha(ax, p(0, 0), p(*v1), AZUL, 2.4, z=4)
        flecha(ax, p(0, 0), p(*v2), NARANJA, 2.4, z=4)
        # giro de la primera columna a la segunda
        a1 = math.degrees(math.atan2(v1[1], v1[0]))
        a2 = math.degrees(math.atan2(v2[1], v2[0]))
        lo, hi = min(a1, a2), max(a1, a2)
        estilo = "-|>" if a2 > a1 else "<|-"
        r = 0.75
        q1 = p(r * math.cos(math.radians(lo + 3)), r * math.sin(math.radians(lo + 3)))
        q2 = p(r * math.cos(math.radians(hi - 3)), r * math.sin(math.radians(hi - 3)))
        ax.add_patch(FancyArrowPatch(q1, q2, connectionstyle="arc3,rad=0.3",
                                     arrowstyle=estilo, mutation_scale=12, color=TINTA,
                                     lw=1.2, zorder=5))
        ax.text(*p(s[0] / 2 + 0.05, s[1] / 2 + 0.05), et, ha="center", va="center",
                fontsize=17, color=TINTA, zorder=6)
        return p

    p = panel((0.55, 0.6), (3, 1), (1, 2), TURQUESA, r"$5$")
    ax.text(*p(3.15, 0.75), r"$(3,1)$", ha="left", va="center", fontsize=14, color=AZUL)
    ax.text(*p(1.0, 2.25), r"$(1,2)$", ha="center", va="bottom", fontsize=14,
            color=NARANJA)
    p = panel((5.45, 0.6), (1, 2), (3, 1), MORADO, r"$-5$")
    ax.text(*p(3.15, 0.75), r"$(3,1)$", ha="left", va="center", fontsize=14,
            color=NARANJA)
    ax.text(*p(1.0, 2.25), r"$(1,2)$", ha="center", va="bottom", fontsize=14, color=AZUL)
    guardar(fig, "complejos-determinante-area.svg")


def indice_giro():
    fig, ax = lienzo(5.9, 4.6)
    u, o = 1.05, (2.85, 1.0)

    def p(x, y):
        return (o[0] + u * x, o[1] + u * y)

    cuadricula(ax, p, range(-2, 3), range(0, 4))
    ejes(ax, p, -2.35, 2.5, -0.4, 3.35)
    tri = [(1, 0.5), (2, 0.5), (1, 2)]
    girado = [(-y, x) for x, y in tri]
    ax.add_patch(Polygon([p(*q) for q in tri], closed=True, fc=AZUL, alpha=0.3, ec=AZUL,
                         lw=1.4, zorder=2))
    ax.add_patch(Polygon([p(*q) for q in girado], closed=True, fc=NARANJA, alpha=0.3,
                         ec=NARANJA, lw=1.4, zorder=2))
    for q, c in [(tri[2], AZUL), (girado[2], NARANJA)]:
        ax.add_patch(Circle(p(*q), 0.06, fc=c, ec="none", zorder=5))
    ax.text(*p(1.1, 2.15), r"$z=1+2i$", ha="left", va="center", fontsize=13, color=AZUL)
    ax.text(*p(-2.0, 1.25), r"$iz=-2+i$", ha="center", va="center", fontsize=13,
            color=NARANJA)
    ax.add_patch(FancyArrowPatch(p(1.75, 1.0), p(-0.9, 1.85), connectionstyle="arc3,rad=0.45",
                                 arrowstyle="-|>", mutation_scale=14, color=TINTA, lw=1.3,
                                 zorder=4))
    ax.text(*p(0.35, 2.35), r"$\cdot\, i$", ha="center", va="center", fontsize=15,
            color=TINTA)
    guardar(fig, "complejos-indice-giro.svg")


if __name__ == "__main__":
    plano_y_conjugado()
    suma_paralelogramo()
    producto_rotacion()
    raices_sextas()
    rotacion_y_reflexion()
    determinante_area()
    indice_giro()
