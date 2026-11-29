import sys; sys.path.insert(0, '..'); sys.path.insert(0, '../..')
import numpy as np, pandas as pd
from figlib import *
from semana3.geo import *

D = pd.read_csv(datos('habitos_estudio_limpio.csv'))
cal = pd.read_csv(datos('calificaciones_ejemplo.csv'))['calificacion']
assert list(cal) == [3, 4, 4, 5, 5, 5, 9] and cal.mean() == 5 and cal.median() == 5 and cal.mode()[0] == 5
assert round(cal.std(), 2) == 1.91 and round(cal[cal != 9].std(), 2) == 0.82

# 1) las 7 notas como puntos apilados, con media y desviación
fig, ax = ejes()
cnt = {}
for v in cal:
    cnt[v] = cnt.get(v, 0) + 1
    ax.plot(v, cnt[v], 'o', color=C['azul2'], ms=24, mec='white', mew=1.5, zorder=3)
ax.axvspan(5 - 1.91, 5 + 1.91, color=C['turquesa'], alpha=.18, lw=0)
ax.axvline(5, color=C['rojo2'], lw=2.8, ls='--', zorder=2)
ax.text(5.15, 3.55, 'media = mediana = moda = 5', ha='left', fontsize=13.5, color=C['rojo2'], fontweight='bold')
ax.text(5, 0.12, 'banda: media ± desviación (1,91)', ha='center', fontsize=12, color='#067C7E')
ax.set_xlim(2, 10); ax.set_ylim(0, 4); ax.set_xticks(range(2, 11)); ax.set_yticks([])
ax.set_xlabel('Calificación', fontsize=13); ax.tick_params(labelsize=13); ax.spines['left'].set_visible(False)
fig.tight_layout(pad=0.5); fig.savefig('fig/notas.png'); plt.close(fig)

# 2) desviación estándar paso a paso
fig, ax = lienzo()
pasos = [('1. Restar\nla media', '−2 −1 −1\n0 0 0 4'), ('2. Elevar\nal cuadrado', '4 1 1\n0 0 0 16'), ('3. Sumar', '22'), ('4. Dividir\nentre 6', '3,67'), ('5. Raíz\ncuadrada', '1,91')]
cols = [C['azul2'], C['morado'], C['turquesa'], C['naranja'], C['verde']]
for i, ((t, v), c) in enumerate(zip(pasos, cols)):
    x0, x1 = desv_x(i)
    caja(ax, x0, x1, *DESV_Y, '', c, lw=3)
    ax.text((x0 + x1) / 2, 28, t, ha='center', va='center', fontsize=12.5, fontweight='bold', color=c, linespacing=1.2)
    ax.text((x0 + x1) / 2, 14, v, ha='center', va='center', fontsize=17 if i >= 2 else 13, family=MONO, fontweight='bold', linespacing=1.4)
    if i < 4: flecha(ax, x1 + .4, 20, x1 + DESV_GAP - .4, 20, lw=2)
assert round(22 / 6, 2) == 3.67 and round((22 / 6) ** .5, 2) == 1.91
ax.text(50, 1.8, 'n − 1 = 6, porque son 7 notas', ha='center', va='center', fontsize=12, color=C['gris'])
guardar(fig, 'desviacion')

# 3) con y sin el 9
fig, ax = ejes()
sin = cal[cal != 9]
vals = {'Media': (cal.mean(), sin.mean()), 'Mediana': (cal.median(), sin.median()), 'Desviación': (cal.std(), sin.std())}
xs = np.arange(3)
b1 = ax.bar(xs - .2, [v[0] for v in vals.values()], .38, color=AZUL, label='Con el 9')
b2 = ax.bar(xs + .2, [v[1] for v in vals.values()], .38, color=C['naranja'], label='Sin el 9')
for i, (a, b) in enumerate(vals.values()):
    ax.text(i - .2, a + .12, f'{a:.2f}'.replace('.', ','), ha='center', fontsize=13, fontweight='bold')
    ax.text(i + .2, b + .12, f'{b:.2f}'.replace('.', ','), ha='center', fontsize=13, fontweight='bold')
ax.set_xticks(xs); ax.set_xticklabels(list(vals)); ax.set_ylim(0, 6.2); ax.set_xlim(-.7, 2.7); ax.tick_params(labelsize=13)
ax.legend(fontsize=12.5, frameon=False, loc='upper right')
fig.tight_layout(pad=0.5); fig.savefig('fig/con_sin_9.png'); plt.close(fig)

# 4) código de estadística (resultados reales)
df = pd.read_csv(datos('calificaciones_ejemplo.csv')); c_ = df['calificacion']
codigo('codigo_estadistica', ["df = pd.read_csv('calificaciones_ejemplo.csv')", "cal = df['calificacion']", 'print(cal.mean(), cal.median())',
                              'print(cal.mode()[0], round(cal.std(), 2))', 'print(round(cal[cal != 9].std(), 2))'],
       [(2, f'{c_.mean()} {c_.median()}'), (3, f'{c_.mode()[0]} {round(c_.std(), 2)}'), (4, f'{round(c_[c_ != 9].std(), 2)}')],
       paso=COD_E[0] + .8, y_top=COD_E[1], fs=12, x_split=XS_E)

# 5) cuatro gráficos con los datos del curso
fig, axs = plt.subplots(2, 2, figsize=(7.2, 3.6))
a0, a1, a2, a3 = axs.ravel()
n, e, _ = a0.hist(D['edad'], bins=6, color=C['azul2'], ec='white'); a0.set_title('Histograma: edades', fontsize=11, loc='left'); a0.set_xlim(15.8, 21.2); a0.set_ylim(0, 25)
vc = D['programa_academico'].value_counts()
a1.barh(range(5), vc.values[::-1], color=C['morado']); a1.set_yticks(range(5)); a1.set_yticklabels(['Civil', 'Econ.', 'Diseño', 'Electr.', 'IA y CD'], fontsize=9)
a1.set_title('Barras: estudiantes por programa', fontsize=11, loc='left'); a1.set_xlim(0, 35); a1.set_ylim(-.6, 4.6)
a2.scatter(D['horas_estudio_semana'], D['promedio_parcial'], s=9, color=C['turquesa']); a2.set_title('Dispersión: horas y promedio', fontsize=11, loc='left')
a2.set_xlim(0, 100); a2.set_ylim(0.8, 5.2)
a3.boxplot(D['horas_estudio_semana'], vert=False, widths=.5, flierprops=dict(marker='o', ms=4, mfc=C['rojo2'], mec=C['rojo2']), medianprops=dict(color=C['rojo2'], lw=2))
a3.set_title('Caja: horas de estudio', fontsize=11, loc='left'); a3.set_xlim(0, 100); a3.set_ylim(.4, 1.6); a3.set_yticks([])
for a in axs.ravel(): a.tick_params(labelsize=9); a.grid(True, alpha=.2)
fig.tight_layout(pad=0.6); fig.savefig('fig/cuatro_graficos.png'); plt.close(fig)
print('HIST', n.tolist())

# 6) histograma de edades (6 barras que se dibujan)
fig, ax = ejes()
n, e, _ = ax.hist(D['edad'], bins=6, color=C['azul2'], ec='white', lw=2)
for i, v in enumerate(n): ax.text((e[i] + e[i + 1]) / 2, v + .5, f'{int(v)}', ha='center', fontsize=15, fontweight='bold')
ax.set_xlim(15.8, 21.2); ax.set_ylim(0, 26); ax.set_xlabel('Edad (años)', fontsize=13); ax.set_ylabel('Estudiantes', fontsize=13); ax.tick_params(labelsize=13)
fig.tight_layout(pad=0.5); fig.savefig('fig/histograma.png'); plt.close(fig)
EDGES = e.tolist(); COUNTS = n.tolist()

# 7) diagrama de caja de las horas de estudio con valores atípicos
h = D['horas_estudio_semana']; q1, q3 = h.quantile([.25, .75]); iqr = q3 - q1; lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
assert round(q1, 1) == 9.2 and round(q3, 1) == 14.7 and round(iqr, 1) == 5.5 and round(lo, 1) == 0.9 and round(hi, 1) == 23.0
fig, ax = ejes()
ax.boxplot(h, vert=False, widths=.5, whis=1.5, flierprops=dict(marker='o', ms=9, mfc=C['rojo2'], mec=C['rojo2']),
           boxprops=dict(lw=2.4, color=AZUL), medianprops=dict(color=C['rojo2'], lw=3), whiskerprops=dict(lw=2.4, color=AZUL), capprops=dict(lw=2.4, color=AZUL))
ax.axvline(lo, color=C['gris'], ls=':', lw=2); ax.axvline(hi, color=C['gris'], ls=':', lw=2)
ax.text(hi + 1, 1.42, 'límite superior 23,0', fontsize=12.5, color=C['gris'], va='center')
ax.text(lo + 1, 1.42, 'límite inferior 0,9', fontsize=12.5, color=C['gris'], va='center')
ax.text(95, 0.62, 'E008\n95 h', ha='center', fontsize=12.5, color=C['rojo2'], fontweight='bold', va='center')
ax.text(30, 0.8, 'E050\n24,6 h', ha='center', fontsize=11, color=C['rojo2'], fontweight='bold', va='center')
ax.set_xlim(-2, 102); ax.set_ylim(.4, 1.6); ax.set_yticks([]); ax.set_xlabel('Horas de estudio por semana', fontsize=13); ax.tick_params(labelsize=13)
ax.spines['left'].set_visible(False)
fig.tight_layout(pad=0.5); fig.savefig('fig/caja.png'); plt.close(fig)

# 8) dispersión horas vs promedio: con y sin E008
k = D.id_estudiante != 'E008'
r_all = h.corr(D['promedio_parcial']); r_sin = h[k].corr(D['promedio_parcial'][k]); assert round(r_all, 2) == 0.18 and round(r_sin, 2) == 0.31
fig, axs = plt.subplots(1, 2, figsize=ANCHA, gridspec_kw={'width_ratios': [1, 1]})
a, b = axs
a.scatter(h[k], D['promedio_parcial'][k], s=26, color=C['azul2'], alpha=.8); a.scatter([95], [3.4], s=90, color=C['rojo2'], zorder=3)
a.text(95, 3.9, 'E008', ha='center', fontsize=12.5, color=C['rojo2'], fontweight='bold')
a.set_xlim(0, 100); a.set_ylim(0.8, 5.4); a.set_title('Con E008: correlación 0,18', fontsize=13, loc='left', fontweight='bold')
b.scatter(h[k], D['promedio_parcial'][k], s=26, color=C['azul2'], alpha=.8)
m, c0 = np.polyfit(h[k], D['promedio_parcial'][k], 1); xx = np.array([2, 25]); b.plot(xx, m * xx + c0, color=C['rojo2'], lw=2.6)
b.scatter([2.0], [4.9], s=110, facecolors='none', edgecolors=C['naranja'], lw=3, zorder=3); b.text(3.2, 5.1, 'E042', fontsize=12.5, color=C['naranja'], fontweight='bold')
b.set_xlim(0, 28); b.set_ylim(0.8, 5.4); b.set_title('Sin E008: correlación 0,31', fontsize=13, loc='left', fontweight='bold')
for ax in axs: ax.set_xlabel('Horas de estudio por semana', fontsize=12.5); ax.tick_params(labelsize=12); ax.grid(True, alpha=.25)
a.set_ylabel('Promedio parcial', fontsize=12.5)
fig.tight_layout(pad=0.5); fig.savefig('fig/dispersion.png'); plt.close(fig)
print('TREND', m, c0)
