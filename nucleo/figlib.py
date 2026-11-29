"""Biblioteca de figuras para las clases parlantes (paleta Unicauca).

Todas las figuras: matplotlib, fondo blanco, tight_layout (nunca bbox_inches='tight').
Tamaños: ANCHA 8 x 3.2 in (se muestra a 1500 x 600 px), MEDIA 6.4 x 3.6 in (984 x 553 px).
Los diagramas usan ejes 0-100 x 0-40 sin marco: así cada caja tiene coordenadas señalables.
"""
import os
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch, Rectangle

AZUL, ROJO = '#001282', '#AD0000'
C = {'azul2': '#0051C6', 'rojo2': '#E52724', 'morado': '#4C19AF', 'turquesa': '#04B2B5', 'cian': '#16A8E1',
     'naranja': '#EC6C1F', 'ambar': '#F8AE15', 'verde': '#249337', 'lima': '#8CBD22', 'gris': '#6E6E6E',
     'azul': AZUL, 'rojo': ROJO}
TXT = '#222222'
FUENTE = 'Open Sans' if any('Open Sans' in f.name for f in font_manager.fontManager.ttflist) else 'DejaVu Sans'
plt.rcParams.update({'font.family': FUENTE, 'font.size': 13, 'axes.grid': False,
                     'axes.spines.top': False, 'axes.spines.right': False, 'figure.dpi': 170,
                     'axes.titlecolor': AZUL, 'axes.labelcolor': TXT, 'text.color': TXT,
                     'xtick.color': TXT, 'ytick.color': TXT})

ANCHA, MEDIA = (8, 3.2), (6.4, 3.6)


def datos(nombre):
    """Ruta de un archivo de datos del curso: construir_curso.py pone en SP_DATOS las carpetas donde buscar
    (semanaN/material y luego material/ del curso)."""
    for d in os.environ.get('SP_DATOS', '').split(os.pathsep):
        if d and os.path.exists(os.path.join(d, nombre)):
            return os.path.join(d, nombre)
    raise FileNotFoundError(f'No encuentro el archivo de datos «{nombre}» en material/ del curso')


def lienzo(size=ANCHA):
    fig, ax = plt.subplots(figsize=size)
    ax.set_xlim(0, 100); ax.set_ylim(0, 40); ax.axis('off')
    return fig, ax


def caja(ax, x0, x1, y0, y1, texto='', color=AZUL, fs=14, fc='white', lw=2.2, bold=False, tcolor=TXT, ls='-', va='center'):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle='round,pad=0.3,rounding_size=1.2',
                                fc=fc, ec=color, lw=lw, ls=ls))
    if texto:
        ax.text((x0 + x1) / 2, (y0 + y1) / 2, texto, ha='center', va=va, fontsize=fs, color=tcolor,
                fontweight='bold' if bold else 'normal', linespacing=1.25)


def flecha(ax, x0, y0, x1, y1, color=AZUL, lw=2.4, texto=None, dy=2.2, fs=13, rad=0.0, ls='-'):
    ax.annotate('', (x1, y1), (x0, y0), arrowprops=dict(arrowstyle='-|>', color=color, lw=lw, ls=ls,
                                                         connectionstyle=f'arc3,rad={rad}', mutation_scale=18))
    if texto:
        ax.text((x0 + x1) / 2, (y0 + y1) / 2 + dy, texto, ha='center', fontsize=fs, color=color)


def guardar(fig, nombre):
    fig.tight_layout(pad=0.4)
    fig.savefig(f'fig/{nombre}.png')
    plt.close(fig)


def ejes(size=ANCHA):
    """Gráfica de datos: ejes normales con marco mínimo."""
    fig, ax = plt.subplots(figsize=size)
    ax.grid(True, alpha=.25)
    return fig, ax


# ---------- Código con resultado (focos línea por línea) ----------
MONO = 'DejaVu Sans Mono'


def codigo(nombre, lineas, salida=None, size=ANCHA, fs=12.5, titulo_salida='Resultado', x_split=72, paso=None, y_top=None):
    """Panel de código (izquierda) y resultado (derecha). Devuelve el centro y de cada línea (para señalar).
    Cada línea i queda en el rectángulo x[1, x_split-1] y [yc-paso/2, yc+paso/2]."""
    fig, ax = lienzo(size)
    n = len(lineas)
    paso = paso or min(6.2, 34 / max(n, 1))
    y_top = y_top if y_top is not None else 37
    ax.add_patch(Rectangle((0.5, 1), x_split - 1.5, 38, fc='#F2F2F2', ec='#CCCCCC', lw=1.2))
    ys = []
    for i, l in enumerate(lineas):
        y = y_top - paso * (i + .5)
        ys.append(y)
        ax.text(2.5, y, l, ha='left', va='center', fontsize=fs, family=MONO, color=TXT)
    if salida:
        ax.add_patch(Rectangle((x_split + 1, 1), 99.5 - x_split - 1, 38, fc='white', ec=AZUL, lw=2))
        ax.text(x_split + 3, 36.5, titulo_salida, ha='left', va='center', fontsize=12.5, color=ROJO, fontweight='bold')
        for i, l in salida:   # (índice de la línea de código, texto): queda a la altura de su línea
            ax.text(x_split + 3, ys[i], l, ha='left', va='center', fontsize=fs, family=MONO, color=TXT)
    guardar(fig, nombre)
    return ys, paso
