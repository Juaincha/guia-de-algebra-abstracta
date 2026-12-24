"""Figuras agregadas en la revisión de «Lógica proposicional», «Relaciones» y «Aritmética de los enteros»."""
from matplotlib.patches import Rectangle

from estilo import (AZUL, GRIS, LINEA, NARANJA, TINTA, TURQUESA, VERDE, guardar, lienzo)


def orden_de_cuantificadores():
    """Dos tablas de verdad de P(x, y): a la izquierda cada fila tiene una casilla
    verdadera pero ninguna columna es completa; a la derecha hay una columna completa."""
    fig, ax = lienzo(9.6, 4.9)
    n, c = 5, 0.56
    izquierda = {(0, 1), (1, 3), (2, 0), (3, 4), (4, 2)}
    derecha = {(i, 2) for i in range(n)} | {(0, 0), (3, 4), (1, 1)}
    for x0, verdes, columna in [(1.05, izquierda, None), (5.95, derecha, 2)]:
        y0 = 4.15
        for j in range(n):
            ax.text(x0 + c * (j + 0.5), y0 + 0.25, rf"$y_{{{j + 1}}}$", ha="center",
                    va="center", fontsize=13, color=TINTA)
        for i in range(n):
            ax.text(x0 - 0.3, y0 - c * (i + 0.5), rf"$x_{{{i + 1}}}$", ha="center",
                    va="center", fontsize=13, color=TINTA)
            for j in range(n):
                x, y = x0 + c * j, y0 - c * (i + 1)
                fc, alpha = (VERDE, 0.55) if (i, j) in verdes else ("#e9e9e9", 1)
                ax.add_patch(Rectangle((x + 0.03, y + 0.03), c - 0.06, c - 0.06, fc=fc,
                                       alpha=alpha, ec="none"))
        if columna is not None:
            ax.add_patch(Rectangle((x0 + c * columna, y0 - c * n), c, c * n, fc="none",
                                   ec=NARANJA, lw=2.6))
        yb = y0 - c * n - 0.42
        ok = r"$\checkmark$"
        no = r"$\times$"
        ax.text(x0 + c * n / 2, yb, r"$\forall x\ \exists y$", ha="right", va="center",
                fontsize=14, color=TINTA)
        ax.text(x0 + c * n / 2 + 0.25, yb, ok, ha="center", va="center", fontsize=14,
                color=VERDE)
        ax.text(x0 + c * n / 2, yb - 0.45, r"$\exists y\ \forall x$", ha="right",
                va="center", fontsize=14, color=TINTA)
        ax.text(x0 + c * n / 2 + 0.25, yb - 0.45, ok if columna is not None else no,
                ha="center", va="center", fontsize=14 if columna is not None else 17,
                color=VERDE if columna is not None else "#e05a5a")
    guardar(fig, "logica-orden-de-cuantificadores.svg")


def diagonal_de_cantor():
    """Una lista de decimales con la diagonal resaltada y el número y construido
    cambiando cada dígito de la diagonal."""
    filas = ["3141592", "5500000", "7182818", "1414213", "6666666", "2500000", "9999990"]
    filas = filas[:6]
    n = len(filas)
    diag = [int(f[i]) for i, f in enumerate(filas)]
    nuevos = [4 if d == 5 else 5 for d in diag]
    fig, ax = lienzo(7.4, 5.9)
    c = 0.62
    x0, y0 = 2.0, 5.45
    for i, f in enumerate(filas):
        y = y0 - c * (i + 0.5)
        ax.text(0.85, y, rf"$x_{{{i}}}$", ha="center", va="center", fontsize=15, color=TINTA)
        ax.text(x0 - 0.38, y, r"$0.$", ha="center", va="center", fontsize=15, color=TINTA)
        for j, d in enumerate(f):
            x = x0 + c * j
            if i == j:
                ax.add_patch(Rectangle((x + 0.04, y - c / 2 + 0.04), c - 0.08, c - 0.08,
                                       fc=NARANJA, alpha=0.45, ec="none"))
            ax.text(x + c / 2, y, rf"${d}$", ha="center", va="center", fontsize=15,
                    color=TINTA)
        ax.text(x0 + c * len(f) + 0.3, y, r"$\cdots$", ha="center", va="center",
                fontsize=15, color=GRIS)
    yv = y0 - c * (n + 0.5)
    ax.text(x0 + c * n / 2, yv, r"$\vdots$", ha="center", va="center", fontsize=15,
            color=GRIS)
    ylin = y0 - c * (n + 1) - 0.05
    ax.plot([0.5, x0 + c * 7 + 0.55], [ylin, ylin], color=LINEA, lw=1.3)
    y = ylin - c * 0.65
    ax.text(0.85, y, r"$y$", ha="center", va="center", fontsize=15, color=TINTA)
    ax.text(x0 - 0.38, y, r"$0.$", ha="center", va="center", fontsize=15, color=TINTA)
    for j, e in enumerate(nuevos):
        x = x0 + c * j
        ax.add_patch(Rectangle((x + 0.04, y - c / 2 + 0.04), c - 0.08, c - 0.08,
                               fc=TURQUESA, alpha=0.6, ec="none"))
        ax.text(x + c / 2, y, rf"${e}$", ha="center", va="center", fontsize=15, color=TINTA)
    ax.text(x0 + c * n + 0.3, y, r"$\cdots$", ha="center", va="center", fontsize=15,
            color=GRIS)
    guardar(fig, "relaciones-diagonal-de-cantor.svg")


def chino_4_y_6():
    """Los números del 0 al 11 ubicados según su resto módulo 4 (fila) y módulo 6
    (columna): solo la mitad de las casillas se ocupa."""
    fig, ax = lienzo(8.0, 4.35)
    c = 0.88
    x0, y0 = 1.75, 3.42
    colores = [TURQUESA, AZUL, VERDE, NARANJA]
    for b in range(6):
        ax.text(x0 + c * (b + 0.5), y0 + 0.3, f"${b}$", ha="center", va="center",
                fontsize=14, color=TINTA)
    for a in range(4):
        ax.text(x0 - 0.35, y0 - c * (a + 0.5) * 0.85, f"${a}$", ha="center",
                va="center", fontsize=14, color=TINTA)
    ax.text(x0 + c * 3, y0 + 0.62, r"$k \ \mathrm{mod}\ 6$", ha="center", va="center",
            fontsize=12, color=GRIS)
    ax.text(x0 - 0.75, y0 - c * 2 * 0.85, r"$k \ \mathrm{mod}\ 4$", ha="center", va="center",
            rotation=90, fontsize=12, color=GRIS)
    ocupadas = {(k % 4, k % 6): k for k in range(12)}
    for a in range(4):
        for b in range(6):
            x, yy = x0 + c * b, y0 - c * (a + 1) * 0.85
            if (a, b) in ocupadas:
                ax.add_patch(Rectangle((x + 0.03, yy + 0.03), c - 0.06, c * 0.85 - 0.06,
                                       fc=colores[a], alpha=0.3, ec="none"))
                ax.text(x + c / 2, yy + c * 0.85 / 2, f"${ocupadas[(a, b)]}$", ha="center",
                        va="center", fontsize=15, color=TINTA)
            else:
                ax.add_patch(Rectangle((x + 0.03, yy + 0.03), c - 0.06, c * 0.85 - 0.06,
                                       fc="#efefef", ec="none"))
    guardar(fig, "aritmetica-chino-4-y-6.svg")


if __name__ == "__main__":
    orden_de_cuantificadores()
    diagonal_de_cantor()
    chino_4_y_6()
