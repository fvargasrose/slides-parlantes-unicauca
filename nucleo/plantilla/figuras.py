# Figuras de la plantilla Unicauca. Generar figuras + geometría:
#   python3 nucleo/herramientas/geom.py figuras.py geom.json
# Reglas: tamaño fijo, tight_layout (nunca bbox_inches='tight'), límites fijados, fondo blanco.
# Colores: paleta institucional Unicauca (condiciones_material_unicauca.md §1.6).
# Tipografía: Open Sans si está instalada; si no, DejaVu Sans (avise al usuario del respaldo).
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch, Circle

AZUL, ROJO = '#001282', '#AD0000'                       # institucionales
C = {'azul2': '#0051C6', 'rojo2': '#E52724', 'morado': '#4C19AF', 'turquesa': '#04B2B5', 'cian': '#16A8E1',
     'naranja': '#EC6C1F', 'ambar': '#F8AE15', 'verde': '#249337', 'lima': '#8CBD22', 'gris': '#6E6E6E'}
FUENTE = 'Open Sans' if any('Open Sans' in f.name for f in font_manager.fontManager.ttflist) else 'DejaVu Sans'
plt.rcParams.update({'font.family': FUENTE, 'font.size': 9, 'axes.grid': True, 'grid.alpha': .3,
                     'axes.spines.top': False, 'axes.spines.right': False, 'figure.dpi': 170,
                     'axes.titlecolor': AZUL, 'axes.labelcolor': '#222222'})

# 1) Gráfica de datos: respuesta de primer orden con tiempo muerto
K, tau, th = 2.0, 3.0, 1.0
t = np.linspace(0, 20, 600)
y = np.where(t < th, 0, K * (1 - np.exp(-(t - th) / tau)))
fig, ax = plt.subplots(figsize=(6.4, 3.6))
ax.plot(t, np.where(t < 0.5, 0, 1), '--', color=C['gris'], lw=1.2, label='Entrada: escalón de 1')
ax.plot(t, y, color=C['rojo2'], lw=2.2, label='Salida y(t)')
ax.axhline(K, color=C['verde'], ls=':', lw=1.4); ax.text(19.8, K + .06, 'K = 2', ha='right', color=C['verde'])
ax.plot(th + tau, K * .632, 'o', color=C['azul2']); ax.text(th + tau + .3, K * .632 - .2, '63,2 %', color=C['azul2'])
ax.set_xlim(0, 20); ax.set_ylim(-0.1, 2.4); ax.set_xlabel('t [s]'); ax.set_ylabel('y'); ax.legend(loc='lower right', fontsize=8)
ax.set_title('Respuesta de primer orden con tiempo muerto', fontsize=10, loc='left')
fig.tight_layout(); fig.savefig('fig/primer_orden.png'); plt.close(fig)

# 2) Diagrama de bloques: ejes 0–100 × 0–40 sin marco, así cada caja tiene coordenadas señalables
fig, ax = plt.subplots(figsize=(6.4, 2.6))
ax.set_xlim(0, 100); ax.set_ylim(0, 40); ax.axis('off')
def caja(x0, x1, y0, y1, texto, color):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle='round,pad=0.4,rounding_size=1.6',
                                fc='white', ec=color, lw=1.8))
    ax.text((x0 + x1) / 2, (y0 + y1) / 2, texto, ha='center', va='center', fontsize=9, color='#222222')
def flecha(x0, y0, x1, y1, color=AZUL, texto=None, dy=2.2):
    ax.annotate('', (x1, y1), (x0, y0), arrowprops=dict(arrowstyle='-|>', color=color, lw=1.6))
    if texto: ax.text((x0 + x1) / 2, (y0 + y1) / 2 + dy, texto, ha='center', fontsize=8.5, color=color)
caja(4, 20, 20, 30, 'Escalón\nen la entrada', C['gris'])
caja(32, 52, 20, 30, 'Proceso\nK, τ, θ', AZUL)
caja(64, 80, 20, 30, 'Sensor', C['azul2'])
caja(64, 80, 3, 12, 'Registro\ny(t)', C['verde'])
flecha(20, 25, 32, 25, texto='u')
flecha(52, 25, 64, 25, texto='y')
flecha(72, 20, 72, 12, color=C['verde'])
ax.text(42, 35.5, 'Perturbaciones', ha='center', fontsize=8.5, color=ROJO)
flecha(42, 34, 42, 30.6, color=ROJO)
fig.tight_layout(); fig.savefig('fig/bloques.png'); plt.close(fig)
