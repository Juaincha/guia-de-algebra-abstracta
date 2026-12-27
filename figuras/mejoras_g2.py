"""Figuras agregadas en la revisión final (grupo g2): Teoría de Cuerpos, Teoría de
Galois y Teoría Algebraica de Números."""
import math

from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle

from estilo import (AZUL, GRIS, LINEA, MORADO, NARANJA, ROJO, TINTA, TURQUESA, VERDE,
                    guardar, lienzo)


def flecha(ax, a, b, color=LINEA, lw=1.4, curva=0.0, escala=13, zorder=3):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=escala,
                                 color=color, lw=lw, zorder=zorder,
                                 connectionstyle=f"arc3,rad={curva}",
                                 shrinkA=0, shrinkB=0))


def caja(ax, x, y, texto, color, ancho=1.0, alto=0.55, tam=15):
    ax.add_patch(FancyBboxPatch((x - ancho / 2, y - alto / 2), ancho, alto,
                                boxstyle="round,pad=0,rounding_size=0.1",
                                fc=color, alpha=0.28, ec="none", zorder=2))
    ax.text(x, y, texto, ha="center", va="center", fontsize=tam, color=TINTA, zorder=4)


def ejes(ax, o, u, xr, yr, etiquetas=True):
    ax.annotate("", xy=(o[0] + xr * u, o[1]), xytext=(o[0] - xr * u, o[1]),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.0))
    ax.annotate("", xy=(o[0], o[1] + yr * u), xytext=(o[0], o[1] - yr * u),
                arrowprops=dict(arrowstyle="-|>", color=LINEA, lw=1.0))
    if etiquetas:
        ax.text(o[0] + xr * u - 0.05, o[1] - 0.25, r"$\mathrm{Re}$", ha="center",
                va="center", fontsize=11, color=TINTA)
        ax.text(o[0] - 0.3, o[1] + yr * u - 0.08, r"$\mathrm{Im}$", ha="center",
                va="center", fontsize=11, color=TINTA)


# ---------------------------------------------------------------------------
# Teoría de Cuerpos
# ---------------------------------------------------------------------------

def caracteristica_sumar_uno():
    fig, ax = lienzo(10.0, 3.9)
    # Z_5: sumar 1 da la vuelta
    c, r = (2.15, 2.05), 1.15
    pts = []
    for k in range(5):
        t = math.pi / 2 - 2 * math.pi * k / 5
        pts.append((c[0] + r * math.cos(t), c[1] + r * math.sin(t)))
    for k in range(5):
        a, b = pts[k], pts[(k + 1) % 5]
        col = ROJO if k == 4 else AZUL
        flecha(ax, a, b, color=col, curva=-0.25, lw=1.6)
    for k, (x, y) in enumerate(pts):
        ax.add_patch(Circle((x, y), 0.27, fc="#fdfdfd", ec=TURQUESA, lw=2.0, zorder=5))
        ax.text(x, y, rf"${k}$", ha="center", va="center", fontsize=15, color=TINTA,
                zorder=6)
    ax.text(c[0], c[1], r"$+1$", ha="center", va="center", fontsize=14, color=AZUL)
    ax.text(c[0] - 1.55, 3.45, r"$\mathbb{Z}_5$", ha="center", va="center", fontsize=17,
            color=TINTA)
    # Q: sumar 1 nunca vuelve al 0
    x0, y0, paso = 4.7, 2.05, 0.88
    ax.plot([x0 - 0.35, x0 + 5.3 * paso], [y0, y0], color=LINEA, lw=1.1, zorder=1)
    for k in range(6):
        x = x0 + k * paso
        ax.add_patch(Circle((x, y0), 0.27, fc="#fdfdfd", ec=TURQUESA, lw=2.0, zorder=5))
        ax.text(x, y0, rf"${k}$", ha="center", va="center", fontsize=15, color=TINTA,
                zorder=6)
        if k < 5:
            flecha(ax, (x + 0.12, y0 + 0.3), (x + paso - 0.12, y0 + 0.3), color=AZUL,
                   curva=-0.5, lw=1.6)
    ax.text(x0 + 5.85 * paso, y0 + 0.05, r"$\cdots$", ha="center", va="center",
            fontsize=18, color=TINTA)
    ax.text(x0 + 2.5 * paso, y0 + 0.85, r"$+1$", ha="center", va="center", fontsize=14,
            color=AZUL)
    ax.text(x0 - 0.1, 3.45, r"$\mathbb{Q}$", ha="center", va="center", fontsize=17,
            color=TINTA)
    ax.text(c[0], 0.42, r"$\mathrm{car}(\mathbb{Z}_5)=5$", ha="center", va="center",
            fontsize=14, color=TINTA)
    ax.text(x0 + 2.5 * paso, 0.95, r"$\mathrm{car}(\mathbb{Q})=0$", ha="center",
            va="center", fontsize=14, color=TINTA)
    guardar(fig, "cuerpos-caracteristica-sumar-uno.svg")


def tabla_mult(ax, x0, y0, celda, n, tam=15):
    ax.text(x0 + celda / 2, y0 - celda / 2, r"$\cdot$", ha="center", va="center",
            fontsize=tam + 4, color=TINTA)
    for k in range(n):
        ax.text(x0 + celda * (k + 1.5), y0 - celda / 2, rf"${k}$", ha="center",
                va="center", fontsize=tam, color=TINTA)
        ax.text(x0 + celda / 2, y0 - celda * (k + 1.5), rf"${k}$", ha="center",
                va="center", fontsize=tam, color=TINTA)
    h = 0.03
    for i in range(n):
        for j in range(n):
            v = (i * j) % n
            if v == 1:
                fc, al = TURQUESA, 0.55
            elif v == 0 and i > 0 and j > 0:
                fc, al = ROJO, 0.45
            elif v == 0:
                fc, al = GRIS, 0.18
            else:
                fc, al = None, 0
            if fc:
                ax.add_patch(Rectangle((x0 + celda * (j + 1) + h, y0 - celda * (i + 2) + h),
                                       celda - 2 * h, celda - 2 * h, fc=fc, alpha=al,
                                       ec="none"))
            ax.text(x0 + celda * (j + 1.5), y0 - celda * (i + 1.5), rf"${v}$",
                    ha="center", va="center", fontsize=tam, color=TINTA)
    total = celda * (n + 1)
    ax.plot([x0, x0 + total], [y0 - celda, y0 - celda], color=LINEA, lw=1.4)
    ax.plot([x0 + celda, x0 + celda], [y0, y0 - total], color=LINEA, lw=1.4)


def tablas_z5_z6():
    fig, ax = lienzo(9.4, 5.1)
    celda = 0.56
    tabla_mult(ax, 0.45, 4.4, celda, 5)
    tabla_mult(ax, 4.85, 4.4, celda, 6)
    ax.text(0.45 + 3.5 * celda, 4.72, r"$\mathbb{Z}_5$", ha="center", va="center",
            fontsize=17, color=TINTA)
    ax.text(4.85 + 4 * celda, 4.72, r"$\mathbb{Z}_6$", ha="center", va="center",
            fontsize=17, color=TINTA)
    guardar(fig, "cuerpos-tablas-z5-z6.svg")


def f9_polinomios_minimos():
    fig, ax = lienzo(9.6, 4.4)
    celda = 1.05
    x0, y0 = 1.0, 0.75  # esquina inferior izquierda de la cuadrícula
    colores = {0: TURQUESA, 1: AZUL, 2: NARANJA, 3: VERDE}

    def grupo(a, b):
        return 0 if b == 0 else a + 1

    def nombre(a, b):
        partes = []
        if a:
            partes.append(str(a))
        if b == 1:
            partes.append("i")
        elif b == 2:
            partes.append("2i")
        return "$" + ("+".join(partes) if partes else "0") + "$"

    for a in range(3):
        for b in range(3):
            x, y = x0 + a * celda, y0 + b * celda
            ax.add_patch(FancyBboxPatch((x + 0.06, y + 0.06), celda - 0.12, celda - 0.12,
                                        boxstyle="round,pad=0,rounding_size=0.1",
                                        fc=colores[grupo(a, b)], alpha=0.35, ec="none"))
            ax.text(x + celda / 2, y + celda / 2, nombre(a, b), ha="center", va="center",
                    fontsize=16, color=TINTA)
    for a in range(3):
        ax.text(x0 + (a + 0.5) * celda, y0 - 0.28, rf"$a={a}$", ha="center", va="center",
                fontsize=12, color=GRIS)
    for b in range(3):
        ax.text(x0 - 0.42, y0 + (b + 0.5) * celda, rf"$b={b}$", ha="center", va="center",
                fontsize=12, color=GRIS)
    # leyenda: los factores de x^9 - x
    lx = 4.75
    filas = [(r"$x\,(x-1)\,(x-2)$", TURQUESA), (r"$x^2+1$", AZUL),
             (r"$x^2+x+2$", NARANJA), (r"$x^2+2x+2$", VERDE)]
    for k, (t, col) in enumerate(filas):
        y = 3.55 - k * 0.72
        ax.add_patch(FancyBboxPatch((lx, y - 0.22), 0.44, 0.44,
                                    boxstyle="round,pad=0,rounding_size=0.08",
                                    fc=col, alpha=0.35, ec="none"))
        ax.text(lx + 0.65, y, t, ha="left", va="center", fontsize=15, color=TINTA)
    ax.text(lx, 0.62, r"$x^9-x=x\,(x-1)(x-2)(x^2+1)(x^2+x+2)(x^2+2x+2)$", ha="left",
            va="center", fontsize=11.5, color=TINTA)
    guardar(fig, "cuerpos-f9-polinomios-minimos.svg")


# ---------------------------------------------------------------------------
# Teoría de Galois
# ---------------------------------------------------------------------------

def raiz(ax, p, dentro, tam=0.09):
    if dentro:
        ax.add_patch(Circle(p, tam, fc=VERDE, ec="none", zorder=6))
    else:
        ax.add_patch(Circle(p, tam, fc="#fdfdfd", ec=GRIS, lw=1.8, zorder=6))


def recta_real(ax, o, u, xr):
    ax.plot([o[0] - xr * u, o[0] + xr * u], [o[1], o[1]], color=AZUL, lw=6, alpha=0.25,
            solid_capstyle="round", zorder=2)


def automorfismos_candidatos():
    fig, ax = lienzo(10.0, 4.5)
    u = 1.15
    # Q(sqrt 2): las dos raíces están en el cuerpo
    o = (2.55, 2.0)
    recta_real(ax, o, u, 1.85)
    ejes(ax, o, u, 1.95, 1.45)
    r = math.sqrt(2)
    for s in (1, -1):
        raiz(ax, (o[0] + s * r * u, o[1]), True)
    ax.text(o[0] + r * u, o[1] - 0.32, r"$\sqrt{2}$", ha="center", va="center",
            fontsize=15, color=TINTA)
    ax.text(o[0] - r * u, o[1] - 0.32, r"$-\sqrt{2}$", ha="center", va="center",
            fontsize=15, color=TINTA)
    flecha(ax, (o[0] + r * u - 0.05, o[1] + 0.15), (o[0] - r * u + 0.05, o[1] + 0.15),
           color=NARANJA, curva=0.55, lw=1.7)
    flecha(ax, (o[0] - r * u + 0.05, o[1] + 0.15), (o[0] + r * u - 0.05, o[1] + 0.15),
           color=NARANJA, curva=0.55, lw=1.7)
    ax.text(o[0] + 0.25, o[1] + 1.2, r"$\sigma$", ha="center", va="center", fontsize=16,
            color=NARANJA)
    ax.text(0.75, 3.95, r"$\mathbb{Q}(\sqrt{2})$", ha="left", va="center", fontsize=15,
            color=TINTA)
    # Q(cbrt 2): solo una raíz está en el cuerpo
    o = (7.35, 2.05)
    recta_real(ax, o, u, 1.85)
    ejes(ax, o, u, 1.95, 1.6)
    r = 2 ** (1 / 3)
    etiquetas = [r"$\sqrt[3]{2}$", r"$\sqrt[3]{2}\,\omega$", r"$\sqrt[3]{2}\,\omega^2$"]
    desp = [(0.0, -0.33), (-0.55, 0.12), (-0.55, -0.12)]
    for k in range(3):
        t = 2 * math.pi * k / 3
        p = (o[0] + r * u * math.cos(t), o[1] + r * u * math.sin(t))
        raiz(ax, p, k == 0)
        ax.text(p[0] + desp[k][0], p[1] + desp[k][1], etiquetas[k], ha="center",
                va="center", fontsize=14, color=TINTA)
    ax.text(5.45, 3.95, r"$\mathbb{Q}(\sqrt[3]{2})$", ha="left", va="center", fontsize=15,
            color=TINTA)
    guardar(fig, "galois-automorfismos-candidatos.svg")


def raices_x4_menos_2():
    fig, ax = lienzo(9.6, 4.6)
    # torre
    tx = 1.55
    ys = [0.75, 2.3, 3.85]
    nombres = [r"$\mathbb{Q}$", r"$\mathbb{Q}(\sqrt{2})$", r"$\mathbb{Q}(\sqrt[4]{2})$"]
    for y, t in zip(ys, nombres):
        caja(ax, tx, y, t, AZUL, ancho=1.45, alto=0.6)
    for k in range(2):
        ax.plot([tx, tx], [ys[k] + 0.3, ys[k + 1] - 0.3], color=LINEA, lw=1.4)
        ax.text(tx + 0.2, (ys[k] + ys[k + 1]) / 2, r"$2$", ha="left", va="center",
                fontsize=14, color=TINTA)
    ax.add_patch(FancyArrowPatch((tx - 0.73, ys[0]), (tx - 0.73, ys[2]), arrowstyle="-",
                                 connectionstyle="arc3,rad=-0.45", color=GRIS, lw=1.3,
                                 ls=(0, (4, 3)), shrinkA=4, shrinkB=4))
    ax.text(0.33, (ys[0] + ys[2]) / 2, r"$4$", ha="center", va="center", fontsize=14,
            color=GRIS)
    # raíces de x^4 - 2
    o, u = (6.35, 2.3), 1.35
    recta_real(ax, o, u, 1.75)
    ejes(ax, o, u, 1.85, 1.55)
    r = 2 ** 0.25
    puntos = [(r, 0), (0, r), (-r, 0), (0, -r)]
    etiquetas = [r"$\sqrt[4]{2}$", r"$i\sqrt[4]{2}$", r"$-\sqrt[4]{2}$", r"$-i\sqrt[4]{2}$"]
    desp = [(0.05, -0.32), (0.75, 0.0), (-0.05, -0.32), (0.75, 0.0)]
    for (a, b), t, (dx, dy) in zip(puntos, etiquetas, desp):
        p = (o[0] + a * u, o[1] + b * u)
        raiz(ax, p, b == 0)
        ax.text(p[0] + dx, p[1] + dy, t, ha="center", va="center", fontsize=14,
                color=TINTA)
    flecha(ax, (o[0] + r * u + 0.03, o[1] + 0.12), (o[0] + 0.12, o[1] + r * u + 0.03),
           color=NARANJA, curva=0.35, lw=1.7)
    ax.text(o[0] + 1.35, o[1] + 1.25, r"$\varphi$", ha="center", va="center", fontsize=16,
            color=NARANJA)
    guardar(fig, "galois-raices-x4-menos-2.svg")


def elemento_primitivo_imagenes():
    fig, ax = lienzo(10.0, 4.0)
    x0, u = 6.25, 0.95
    r2, r3 = math.sqrt(2), math.sqrt(3)
    colores = {(1, 1): TURQUESA, (1, -1): AZUL, (-1, 1): NARANJA, (-1, -1): MORADO}
    filas = [(3.0, 0), (1.35, 1)]
    for y, c in filas:
        ax.plot([x0 - 3.75 * u, x0 + 3.75 * u], [y, y], color=LINEA, lw=1.1, zorder=1)
        for t in range(-3, 4):
            ax.plot([x0 + t * u] * 2, [y - 0.07, y + 0.07], color=GRIS, lw=1.0, zorder=1)
        ax.plot([x0] * 2, [y - 0.13, y + 0.13], color=LINEA, lw=1.3, zorder=1)
        if c == 0:
            ax.text(x0, y - 0.3, r"$0$", ha="center", va="center", fontsize=11, color=GRIS)
        vistos = {}
        for (s, t), col in colores.items():
            v = s * r2 + c * t * r3
            clave = round(v, 6)
            n = vistos.get(clave, 0)
            vistos[clave] = n + 1
            ax.add_patch(Circle((x0 + v * u, y + 0.2 + 0.26 * n), 0.11, fc=col, ec="none",
                                zorder=5))
    ax.text(1.15, 3.0, r"$\gamma=\sqrt{2}$", ha="center", va="center", fontsize=15,
            color=TINTA)
    ax.text(1.15, 1.35, r"$\gamma=\sqrt{2}+\sqrt{3}$", ha="center", va="center",
            fontsize=15, color=TINTA)
    for v, t in [(r2, r"$\sqrt{2}$"), (-r2, r"$-\sqrt{2}$")]:
        ax.text(x0 + v * u, 2.65, t, ha="center", va="center", fontsize=13, color=TINTA)
    for v, t, dy in [(r2 + r3, r"$\sqrt{2}+\sqrt{3}$", -0.35),
                     (-r2 + r3, r"$-\sqrt{2}+\sqrt{3}$", -0.35),
                     (r2 - r3, r"$\sqrt{2}-\sqrt{3}$", -0.75),
                     (-r2 - r3, r"$-\sqrt{2}-\sqrt{3}$", -0.35)]:
        ax.text(x0 + v * u, 1.35 + dy, t, ha="center", va="center", fontsize=12,
                color=TINTA)
    guardar(fig, "galois-elemento-primitivo-imagenes.svg")


# ---------------------------------------------------------------------------
# Teoría Algebraica de Números
# ---------------------------------------------------------------------------

def factorizacion_de_6():
    fig, ax = lienzo(8.0, 6.4)
    ys = [5.7, 4.45, 3.2, 1.95, 0.7]
    xs = [1.75, 3.25, 4.75, 6.25]
    caja(ax, 4.0, ys[0], r"$\langle 6\rangle$", GRIS, ancho=1.0)
    caja(ax, 4.0, ys[4], r"$\langle 6\rangle$", GRIS, ancho=1.0)
    arriba = [(2.5, r"$\langle 2\rangle$", (0, 1)), (5.5, r"$\langle 3\rangle$", (2, 3))]
    abajo = [(2.5, r"$\langle 1+\sqrt{-5}\,\rangle$", (0, 2)),
             (5.5, r"$\langle 1-\sqrt{-5}\,\rangle$", (1, 3))]
    primos = [r"$P$", r"$P$", r"$Q$", r"$Q'$"]
    for x, t in zip(xs, primos):
        caja(ax, x, ys[2], t, VERDE, ancho=0.8)
    for x, t, (i, j) in arriba:
        caja(ax, x, ys[1], t, AZUL, ancho=1.0)
        ax.plot([4.0, x], [ys[0] - 0.28, ys[1] + 0.28], color=AZUL, lw=1.5, zorder=1)
        for k in (i, j):
            ax.plot([x, xs[k]], [ys[1] - 0.28, ys[2] + 0.28], color=AZUL, lw=1.5, zorder=1)
    for x, t, (i, j) in abajo:
        caja(ax, x, ys[3], t, NARANJA, ancho=1.9)
        ax.plot([4.0, x], [ys[4] + 0.28, ys[3] - 0.28], color=NARANJA, lw=1.5, zorder=1)
        for k in (i, j):
            ax.plot([x, xs[k]], [ys[3] + 0.28, ys[2] - 0.28], color=NARANJA, lw=1.5,
                    zorder=1)
    guardar(fig, "numeros-factorizacion-de-6.svg")


def tres_comportamientos():
    fig, ax = lienzo(10.4, 4.3)
    yz, yo = 3.35, 1.45
    ax.text(0.75, yz, r"$\mathbb{Z}$", ha="center", va="center", fontsize=17, color=TINTA)
    ax.text(0.75, yo, r"$\mathbb{Z}[\sqrt{-5}]$", ha="center", va="center", fontsize=15,
            color=TINTA)
    # inerte: 11
    x = 2.85
    caja(ax, x, yz, r"$\langle 11\rangle$", AZUL, ancho=1.0)
    caja(ax, x, yo, r"$\langle 11\rangle$", VERDE, ancho=1.0)
    ax.plot([x, x], [yz - 0.28, yo + 0.28], color=LINEA, lw=1.5)
    ax.text(x, 0.55, r"$\left(\frac{-5}{11}\right)=-1$", ha="center", va="center",
            fontsize=13, color=TINTA)
    ax.text(x, yo - 0.48, r"$N=121$", ha="center", va="center", fontsize=11,
            color=GRIS)
    # se parte: 3
    x = 5.75
    caja(ax, x, yz, r"$\langle 3\rangle$", AZUL, ancho=0.9)
    for dx, t in [(-1.05, r"$\langle 3,1+\sqrt{-5}\,\rangle$"),
                  (1.05, r"$\langle 3,1-\sqrt{-5}\,\rangle$")]:
        caja(ax, x + dx, yo, t, VERDE, ancho=1.95, tam=13)
        ax.plot([x, x + dx], [yz - 0.28, yo + 0.28], color=LINEA, lw=1.5)
        ax.text(x + dx, yo - 0.48, r"$N=3$", ha="center", va="center", fontsize=11,
                color=GRIS)
    ax.text(x, 0.55, r"$\left(\frac{-5}{3}\right)=1$", ha="center", va="center",
            fontsize=13, color=TINTA)
    # se ramifica: 5
    x = 8.95
    caja(ax, x, yz, r"$\langle 5\rangle$", AZUL, ancho=0.9)
    caja(ax, x, yo, r"$\langle \sqrt{-5}\,\rangle^2$", VERDE, ancho=1.25)
    for dx in (-0.07, 0.07):
        ax.plot([x + dx, x + dx], [yz - 0.28, yo + 0.3], color=LINEA, lw=1.5)
    ax.text(x, 0.55, r"$5 \mid -5$", ha="center", va="center", fontsize=13, color=TINTA)
    ax.text(x, yo - 0.48, r"$N=5$", ha="center", va="center", fontsize=11,
            color=GRIS)
    guardar(fig, "numeros-inerte-parte-ramifica.svg")


def unidades_en_el_circulo():
    fig, ax = lienzo(12.0, 4.6)
    u = 0.72
    cy = 2.5
    paneles = [
        (2.0, r"$\mathbb{Z}[i]$", [(a, b) for a in range(-3, 4) for b in range(-3, 4)]),
        (6.0, r"$\mathbb{Z}[\omega]$",
         [(a - b / 2, b * math.sqrt(3) / 2) for a in range(-4, 5) for b in range(-3, 4)]),
        (10.0, r"$\mathbb{Z}[\sqrt{-5}\,]$",
         [(a, b * math.sqrt(5)) for a in range(-3, 4) for b in range(-1, 2)]),
    ]
    lim = 2.45
    for cx, nombre, pts in paneles:
        o = (cx, cy)
        ax.plot([cx - lim * u, cx + lim * u], [cy, cy], color=LINEA, lw=0.9, zorder=1)
        ax.plot([cx, cx], [cy - lim * u, cy + lim * u], color=LINEA, lw=0.9, zorder=1)
        ax.add_patch(Circle(o, u, fc="none", ec=NARANJA, lw=1.6, ls=(0, (4, 3)), zorder=3))
        for x, y in pts:
            if abs(x) > lim + 1e-9 or abs(y) > lim + 1e-9:
                continue
            unidad = abs(x * x + y * y - 1) < 1e-9
            ax.add_patch(Circle((cx + x * u, cy + y * u), 0.1 if unidad else 0.065,
                                fc=NARANJA if unidad else AZUL, ec="none", zorder=5))
        ax.text(cx, 0.35, nombre, ha="center", va="center", fontsize=15, color=TINTA)
    guardar(fig, "numeros-unidades-en-el-circulo.svg")


if __name__ == "__main__":
    caracteristica_sumar_uno()
    tablas_z5_z6()
    f9_polinomios_minimos()
    automorfismos_candidatos()
    raices_x4_menos_2()
    elemento_primitivo_imagenes()
    factorizacion_de_6()
    tres_comportamientos()
    unidades_en_el_circulo()
