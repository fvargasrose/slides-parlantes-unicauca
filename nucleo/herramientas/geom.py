#!/usr/bin/env python3
"""Ejecuta un script de figuras matplotlib y guarda la geometría de cada eje.

Uso:  python3 geom.py figuras.py geom.json

Para cada savefig('fig/NOMBRE.png') registra el tamaño de la figura y, por eje,
su posición (fracción de figura) y sus límites x/y. Con eso el reproductor
convierte coordenadas de datos (t = 5 min, T = 80 °C) en píxeles de la diapositiva.

Reglas para el script de figuras:
  - NO usar bbox_inches='tight' (recorta la imagen y desalinea las marcas); usar fig.tight_layout().
  - Fijar los límites (set_xlim/set_ylim) antes de guardar si se van a señalar puntos.
  - Usar escala lineal en los ejes que se vayan a señalar.
"""
import json, os, runpy, sys
import matplotlib
matplotlib.use('Agg')
from matplotlib.figure import Figure

if len(sys.argv) < 3:
    sys.exit(__doc__)
script, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
G, orig = {}, Figure.savefig

def savefig(self, fname, *a, **k):
    name = os.path.splitext(os.path.basename(str(fname)))[0]
    if k.get('bbox_inches') == 'tight':
        print(f"AVISO {name}: bbox_inches='tight' desalinea las marcas; lo ignoro al guardar.")
        k.pop('bbox_inches')
    for ax in self.axes:
        if ax.get_xscale() != 'linear' or ax.get_yscale() != 'linear':
            print(f'AVISO {name}: un eje no es lineal; las marcas en ese eje no serán exactas.')
    G[name] = {'w': self.get_figwidth(), 'h': self.get_figheight(),
               'axes': [{'pos': [round(v, 5) for v in ax.get_position().bounds],
                         'xlim': [round(v, 6) for v in ax.get_xlim()],
                         'ylim': [round(v, 6) for v in ax.get_ylim()]} for ax in self.axes]}
    return orig(self, fname, *a, **k)

Figure.savefig = savefig
cwd = os.getcwd()
os.chdir(os.path.dirname(script))
try:
    runpy.run_path(script, run_name='__main__')
finally:
    os.chdir(cwd)
for s in (sys.stdout, sys.stderr):
    s.reconfigure(encoding='utf-8', errors='replace')
json.dump(G, open(out, 'w', encoding='utf-8'), indent=1)
print(f'geom.json: {len(G)} figuras → {out}')
for n, g in G.items():
    print(f"  {n}: {len(g['axes'])} eje(s) " + ' | '.join(f"ax{i} x{a['xlim']} y{a['ylim']}" for i, a in enumerate(g['axes'])))
