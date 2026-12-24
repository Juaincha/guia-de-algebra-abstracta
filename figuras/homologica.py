"""Figuras de la sección «Álgebra Homológica»."""
import math

from matplotlib.patches import Circle, Ellipse, FancyArrowPatch

from estilo import AZUL, GRIS, LINEA, NARANJA, TINTA, TURQUESA, guardar, lienzo


def flecha(ax, p, q, color=LINEA, lw=1.5, rad=0.0, achicar=0.0, estilo="-|>", z=3):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=estilo, mutation_scale=13, color=color, lw=lw,
                                 shrinkA=achicar, shrinkB=achicar,
                                 connectionstyle=f"arc3,rad={rad}", zorder=z))


def exactitud():
    fig, ax = lienzo(7.6, 3.6)
    cy = 1.75
    xa, xb, xc = 1.2, 3.8, 6.4
    for x, w, h in [(xa, 1.3, 1.9), (xb, 1.9, 2.6), (xc, 1.3, 1.9)]:
        ax.add_patch(Ellipse((x, cy), w, h, fc="#f4f4f4", ec=LINEA, lw=1.3, zorder=1))
    ax.add_patch(Ellipse((xb, cy), 0.95, 1.35, fc=TURQUESA, ec=AZUL, lw=1.3, zorder=2))
    ax.add_patch(Circle((xc, cy), 0.07, fc=TINTA, zorder=4))
    ax.text(xc + 0.13, cy - 0.05, r"$0$", fontsize=14, color=TINTA, ha="left", va="center")
    ax.text(xb, cy, r"$\mathrm{Im}\,f$" + "\n" + r"$=\ker g$", fontsize=13, color=TINTA,
            ha="center", va="center", zorder=3, linespacing=1.4)
    for p, q in [((xa + 0.3, cy + 0.5), (xb - 0.25, cy + 0.55)), ((xa + 0.3, cy - 0.5), (xb - 0.25, cy - 0.55))]:
        flecha(ax, p, q, color=AZUL, rad=-0.15 if p[1] > cy else 0.15)
    for p in [(xb + 0.35, cy + 0.5), (xb + 0.35, cy - 0.5)]:
        flecha(ax, p, (xc - 0.08, cy + (0.04 if p[1] > cy else -0.04)), color=NARANJA,
               rad=-0.12 if p[1] > cy else 0.12)
    for x, et in [(xa, r"$A$"), (xb, r"$B$"), (xc, r"$C$")]:
        ax.text(x, cy + (1.12 if x != xb else 1.45) - 0.05, et, fontsize=17, color=TINTA, ha="center", va="bottom")
    ax.text((xa + xb) / 2 - 0.1, cy + 1.0, r"$f$", fontsize=16, color=AZUL, ha="center")
    ax.text((xb + xc) / 2 + 0.25, cy + 0.85, r"$g$", fontsize=16, color=NARANJA, ha="center")
    guardar(fig, "homologica-exactitud.svg")


def z4_y_klein():
    fig, ax = lienzo(7.2, 3.6)
    # Z4: cuatro puntos en un ciclo
    c = (1.9, 1.95)
    R = 0.95
    pts = {k: (c[0] + R * math.cos(math.pi / 2 - k * math.pi / 2), c[1] + R * math.sin(math.pi / 2 - k * math.pi / 2))
           for k in range(4)}
    for k in range(4):
        flecha(ax, pts[k], pts[(k + 1) % 4], color=AZUL, achicar=14, rad=-0.25)
    for k, p in pts.items():
        sub = k % 2 == 0
        ax.add_patch(Circle(p, 0.25, fc=TURQUESA if sub else "white", ec=LINEA, lw=1.2, zorder=4))
        ax.text(p[0], p[1], rf"${k}$", fontsize=14, color=TINTA, ha="center", va="center", zorder=5)
    ax.text(c[0], 0.2, r"$\mathbb{Z}_4$", fontsize=16, color=TINTA, ha="center", va="bottom")
    # Z2 x Z2: un cuadrado
    o = (4.7, 1.3)
    lado = 1.3
    q = {(0, 0): o, (1, 0): (o[0] + lado, o[1]), (0, 1): (o[0], o[1] + lado), (1, 1): (o[0] + lado, o[1] + lado)}
    for a, b in [((0, 0), (1, 0)), ((0, 1), (1, 1))]:
        ax.plot([q[a][0], q[b][0]], [q[a][1], q[b][1]], color=AZUL, lw=1.8, zorder=2)
    for a, b in [((0, 0), (0, 1)), ((1, 0), (1, 1))]:
        ax.plot([q[a][0], q[b][0]], [q[a][1], q[b][1]], color=NARANJA, lw=1.8, zorder=2)
    for k, p in q.items():
        sub = k[1] == 0
        ax.add_patch(Circle(p, 0.3, fc=TURQUESA if sub else "white", ec=LINEA, lw=1.2, zorder=4))
        ax.text(p[0], p[1], rf"${k[0]}{k[1]}$", fontsize=12, color=TINTA, ha="center", va="center", zorder=5)
    ax.text(o[0] + lado / 2, 0.2, r"$\mathbb{Z}_2 \times \mathbb{Z}_2$", fontsize=16, color=TINTA,
            ha="center", va="bottom")
    guardar(fig, "homologica-z4-y-klein.svg")


def levantamiento():
    fig, ax = lienzo(5.0, 3.6)
    P, B, C, Z = (3.4, 2.85), (1.4, 0.9), (3.4, 0.9), (4.6, 0.9)
    for p, et in [(P, r"$P$"), (B, r"$B$"), (C, r"$C$"), (Z, r"$0$")]:
        ax.text(p[0], p[1], et, fontsize=19, color=TINTA, ha="center", va="center")
    flecha(ax, P, C, color=AZUL, achicar=14, lw=1.7)
    flecha(ax, B, C, color=NARANJA, achicar=14, lw=1.7)
    flecha(ax, C, Z, color=LINEA, achicar=14, lw=1.4)
    ax.add_patch(FancyArrowPatch(P, B, arrowstyle="-|>", mutation_scale=13, color=TINTA, lw=1.5,
                                 shrinkA=14, shrinkB=14, linestyle=(0, (4, 3)), zorder=3))
    ax.text(3.6, 1.9, r"$\varphi$", fontsize=16, color=AZUL, ha="left", va="center")
    ax.text(2.4, 0.62, r"$g$", fontsize=16, color=NARANJA, ha="center", va="center")
    ax.text(2.15, 2.1, r"$\psi$", fontsize=16, color=TINTA, ha="right", va="center")
    guardar(fig, "homologica-levantamiento.svg")


def homologia():
    fig, ax = lienzo(7.6, 3.8)
    cy = 1.8
    xa, xb, xc = 1.2, 3.8, 6.4
    for x, w, h in [(xa, 1.3, 1.9), (xb, 2.2, 2.9), (xc, 1.3, 1.9)]:
        ax.add_patch(Ellipse((x, cy), w, h, fc="#f4f4f4", ec=LINEA, lw=1.3, zorder=1))
    ax.add_patch(Ellipse((xb, cy), 1.65, 2.2, fc=NARANJA, ec=NARANJA, lw=1.2, alpha=0.35, zorder=2))
    ax.add_patch(Ellipse((xb, cy - 0.25), 0.95, 1.1, fc=TURQUESA, ec=AZUL, lw=1.3, zorder=3))
    ax.add_patch(Circle((xc, cy), 0.07, fc=TINTA, zorder=4))
    ax.text(xc + 0.13, cy - 0.05, r"$0$", fontsize=14, color=TINTA, ha="left", va="center")
    ax.text(xb, cy - 0.25, r"$\mathrm{Im}\,d_{n+1}$", fontsize=12, color=TINTA, ha="center", va="center", zorder=4)
    ax.text(xb, cy + 0.68, r"$\ker d_n$", fontsize=13, color=TINTA, ha="center", va="center", zorder=4)
    for p, q in [((xa + 0.3, cy + 0.45), (xb - 0.3, cy + 0.05)), ((xa + 0.3, cy - 0.5), (xb - 0.3, cy - 0.6))]:
        flecha(ax, p, q, color=AZUL, rad=-0.12 if p[1] > cy else 0.12)
    for p in [(xb + 0.55, cy + 0.6), (xb + 0.5, cy - 0.7)]:
        flecha(ax, p, (xc - 0.08, cy + (0.04 if p[1] > cy else -0.04)), color=NARANJA,
               rad=-0.12 if p[1] > cy else 0.12)
    for x, et, dy in [(xa, r"$C_{n+1}$", 1.0), (xb, r"$C_n$", 1.5), (xc, r"$C_{n-1}$", 1.0)]:
        ax.text(x, cy + dy, et, fontsize=16, color=TINTA, ha="center", va="bottom")
    ax.text((xa + xb) / 2 - 0.15, cy + 0.85, r"$d_{n+1}$", fontsize=15, color=AZUL, ha="center")
    ax.text((xb + xc) / 2 + 0.3, cy + 0.95, r"$d_n$", fontsize=15, color=NARANJA, ha="center")
    guardar(fig, "homologica-homologia.svg")


def circulo_q_sobre_z():
    fig, ax = lienzo(7.4, 3.9)
    R = 1.35
    for (cx, cy), titulo, puntos in [
        ((1.95, 1.95), r"$\mathbb{Q}/\mathbb{Z}$", [(n, k) for n in (2, 3, 4, 6) for k in range(1, n) if math.gcd(n, k) == 1]),
        ((5.45, 1.95), r"$\mathbb{Z}(2^\infty)$", [(2 ** j, k) for j in (1, 2, 3, 4) for k in range(1, 2 ** j, 2)]),
    ]:
        ax.add_patch(Circle((cx, cy), R, fc="none", ec=LINEA, lw=1.4, zorder=1))
        ax.add_patch(Circle((cx + R, cy), 0.08, fc=TINTA, zorder=4))
        ax.text(cx + R + 0.14, cy, r"$0$", fontsize=13, color=TINTA, ha="left", va="center")
        colores = {2: TURQUESA, 3: NARANJA, 4: AZUL, 6: GRIS, 8: NARANJA, 16: GRIS}
        tam = {2: 0.11, 3: 0.09, 4: 0.08, 6: 0.065, 8: 0.065, 16: 0.05}
        for n, k in puntos:
            t = 2 * math.pi * k / n
            ax.add_patch(Circle((cx + R * math.cos(t), cy + R * math.sin(t)), tam[n], fc=colores[n],
                                ec=LINEA, lw=0.6, zorder=3))
        ax.text(cx, cy, titulo, fontsize=16, color=TINTA, ha="center", va="center")
    ax.text(1.95 - R - 0.16, 1.95, r"$\frac{1}{2}$", fontsize=13, color=TINTA, ha="right", va="center")
    ax.text(5.45 - R - 0.16, 1.95, r"$\frac{1}{2}$", fontsize=13, color=TINTA, ha="right", va="center")
    ax.text(5.45, 1.95 + R + 0.14, r"$\frac{1}{4}$", fontsize=13, color=TINTA, ha="center", va="bottom")
    guardar(fig, "homologica-q-sobre-z.svg")


def _flecha(ax, p, q, color=LINEA, lw=1.4, rad=0.0, ms=13):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms, color=color,
                                 lw=lw, shrinkA=0, shrinkB=0,
                                 connectionstyle=f"arc3,rad={rad}"))


def serpiente():
    from matplotlib.path import Path
    from matplotlib.patches import PathPatch
    fig, ax = lienzo(9.4, 6.0)
    xs = [2.2, 4.6, 7.0]
    ys = [5.2, 3.9, 2.1, 0.8]
    filas = [
        [r"$\ker\alpha$", r"$\ker\beta$", r"$\ker\gamma$"],
        ["$A$", "$B$", "$C$"],
        ["$A'$", "$B'$", "$C'$"],
        [r"$\mathrm{coker}\,\alpha$", r"$\mathrm{coker}\,\beta$", r"$\mathrm{coker}\,\gamma$"],
    ]
    colores = [TURQUESA, TINTA, TINTA, AZUL]
    for j, fila in enumerate(filas):
        for i, t in enumerate(fila):
            ax.text(xs[i], ys[j], t, ha="center", va="center", fontsize=16, color=colores[j])
    # flechas horizontales
    for j in range(4):
        col = LINEA if j in (1, 2) else GRIS
        for i in range(2):
            _flecha(ax, (xs[i] + 0.65, ys[j]), (xs[i + 1] - 0.65, ys[j]), color=col)
    # 0 a la izquierda abajo y a la derecha arriba
    ax.text(0.55, ys[2], "$0$", ha="center", va="center", fontsize=15, color=TINTA)
    _flecha(ax, (0.8, ys[2]), (xs[0] - 0.45, ys[2]))
    ax.text(8.75, ys[1], "$0$", ha="center", va="center", fontsize=15, color=TINTA)
    _flecha(ax, (xs[2] + 0.4, ys[1]), (8.5, ys[1]))
    # verticales
    for i, nom in enumerate([r"\alpha", r"\beta", r"\gamma"]):
        _flecha(ax, (xs[i], ys[0] - 0.35), (xs[i], ys[1] + 0.3), color=GRIS)
        _flecha(ax, (xs[i], ys[1] - 0.3), (xs[i], ys[2] + 0.3))
        ax.text(xs[i] + 0.22, 3.35, f"${nom}$", ha="left", va="center",
                fontsize=14, color=TINTA)
        _flecha(ax, (xs[i], ys[2] - 0.3), (xs[i], ys[3] + 0.35), color=GRIS)
    # la serpiente: de ker gamma a coker alpha
    yd = 2.95
    M, L, Q = Path.MOVETO, Path.LINETO, Path.CURVE3
    verts = [(xs[2] + 0.9, ys[0]), (9.2, ys[0]), (9.2, ys[0] - 0.5), (9.2, yd + 0.5),
             (9.2, yd), (8.7, yd), (0.7, yd), (0.2, yd), (0.2, yd - 0.5), (0.2, ys[3] + 0.5),
             (0.2, ys[3]), (0.7, ys[3])]
    codes = [M, Q, Q, L, Q, Q, L, Q, Q, L, Q, Q]
    ax.add_patch(PathPatch(Path(verts, codes), fc="none", ec=NARANJA, lw=2.4, zorder=0))
    _flecha(ax, (0.68, ys[3]), (xs[0] - 0.95, ys[3]), color=NARANJA, lw=2.4, ms=16)
    ax.text(3.4, yd, r"$\delta$", ha="center", va="center", fontsize=17, color=NARANJA,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))
    guardar(fig, "homologica-serpiente.svg")


def sucesion_larga():
    fig, ax = lienzo(8.4, 4.6)
    xs = [1.6, 4.2, 6.8]
    ys = [3.7, 2.3, 0.9]
    idx = ["n", "n-1", "n-2"]
    for j, k in enumerate(idx):
        for i, l in enumerate("ABC"):
            ax.text(xs[i], ys[j], f"$H_{{{k}}}({l})$", ha="center", va="center", fontsize=16,
                    color=TINTA)
        for i in range(2):
            _flecha(ax, (xs[i] + 0.78, ys[j]), (xs[i + 1] - 0.78, ys[j]), color=GRIS)
        if j < 2:
            _flecha(ax, (xs[2] - 0.2, ys[j] - 0.3), (xs[0] + 0.2, ys[j + 1] + 0.3),
                    color=NARANJA, lw=1.8, ms=15)
            ax.text((xs[0] + xs[2]) / 2 + 0.35, (ys[j] + ys[j + 1]) / 2 + 0.22, r"$\partial$",
                    ha="center", va="center", fontsize=16, color=NARANJA)
    ax.text(0.45, ys[0], r"$\cdots$", ha="center", va="center", fontsize=16, color=GRIS)
    ax.text(7.95, ys[2], r"$\cdots$", ha="center", va="center", fontsize=16, color=GRIS)
    guardar(fig, "homologica-sucesion-larga.svg")


if __name__ == "__main__":
    circulo_q_sobre_z()
    homologia()
    levantamiento()
    exactitud()
    z4_y_klein()
    serpiente()
    sucesion_larga()
