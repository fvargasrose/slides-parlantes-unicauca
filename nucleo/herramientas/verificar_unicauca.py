#!/usr/bin/env python3
"""Verifica las diapositivas de un proyecto parlante contra condiciones_material_unicauca.md (§5).

Uso:  python3 verificar_unicauca.py <carpeta-proyecto> [--informe informe.md]

Revisa en slides/*.html (en el orden de proyecto.js si se puede leer):
  - fondo oficial (data-fondo) en cada diapositiva, portada al inicio y cierre oficial al final
  - colores dentro de la paleta institucional (más neutros: blanco, negro, grises)
  - tipografía Open Sans (monoespaciada solo para ecuaciones)
  - tamaños: títulos >= 56 px (28 pt) y cuerpo >= 36 px (18 pt) en el lienzo de 1920 px
  - densidad: <= 40 palabras visibles por diapositiva
  - texto alternativo en todas las imágenes y crédito en las diapositivas con figuras
  - créditos de autoría y licencia, marcadores [COMPLETAR], ausencia de "Vigilada Mineducación"
Los elementos con el atributo data-aux (ceja, pie de página, créditos de figura, referencias)
quedan exentos de tamaño mínimo y del conteo de palabras.
Imprime la lista §5 con lo automático resuelto y lo que debe revisarse a mano.
Sale con código 1 si hay errores.
"""
import json, os, re, subprocess, sys
from html.parser import HTMLParser

PALETA = {'#001282', '#AD0000', '#002A9E', '#0051C6', '#E52724', '#4C19AF', '#04B2B5',
          '#16A8E1', '#EC6C1F', '#F8AE15', '#249337', '#8CBD22'}
FONDOS_PORTADA = {'portada_acreditacion', 'portada_curso'}
FUENTES_OK = ('open sans', 'ibm plex mono', 'arial', 'helvetica', 'sans-serif', 'monospace')
MIN_CUERPO, MIN_TITULO, MAX_PALABRAS = 36, 56, 40
VOID = {'img', 'br', 'hr', 'input', 'meta', 'link', 'source', 'wbr'}


def hex6(c):
    c = c.upper()
    return '#' + ''.join(ch * 2 for ch in c[1:]) if len(c) == 4 else c


def neutro(c):
    r, g, b = int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)
    return max(r, g, b) - min(r, g, b) <= 6


class Lamina(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pila = []          # (tag, aux, font_px)
        self.textos = []        # (texto, aux, font_px, dentro_de_titulo)
        self.imgs = []
        self.fondo = None
        self.estilos = []
        self.en_aside = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        st = a.get('style', '') or ''
        self.estilos.append(st)
        if tag == 'section':
            self.fondo = a.get('data-fondo')
        if tag == 'aside':
            self.en_aside = True
        if tag == 'img':
            self.imgs.append(a)
        padre_aux = self.pila[-1][1] if self.pila else False
        padre_px = self.pila[-1][2] if self.pila else None
        m = re.search(r'font-size:\s*([\d.]+)px', st)
        px = float(m.group(1)) if m else padre_px
        aux = padre_aux or ('data-aux' in a) or 'left:-4000px' in st
        if tag not in VOID:
            self.pila.append((tag, aux, px))

    def handle_endtag(self, tag):
        if tag == 'aside':
            self.en_aside = False
        for i in range(len(self.pila) - 1, -1, -1):
            if self.pila[i][0] == tag:
                del self.pila[i:]
                break

    def handle_data(self, data):
        t = data.strip()
        if not t or self.en_aside or not self.pila:
            return
        titulo = any(x[0] in ('h1', 'h2') for x in self.pila)
        self.textos.append((t, self.pila[-1][1], self.pila[-1][2], titulo))


def orden_proyecto(d):
    try:
        out = subprocess.run(['node', '-e', "global.parlante=require(process.argv[2]);console.log(JSON.stringify(require(process.argv[1]).orden||null))",
                              os.path.join(d, 'proyecto.js'), os.path.join(os.path.dirname(os.path.abspath(__file__)), 'marcas.js')],
                             capture_output=True, text=True, encoding='utf-8', timeout=30)
        o = json.loads(out.stdout.strip() or 'null')
        if o:
            return o
    except Exception:
        pass
    return sorted(f[:-5] for f in os.listdir(os.path.join(d, 'slides')) if f.endswith('.html'))


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding='utf-8', errors='replace')
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    d = os.path.abspath(sys.argv[1])
    informe = sys.argv[sys.argv.index('--informe') + 1] if '--informe' in sys.argv else None
    ids = orden_proyecto(d)
    errores, avisos, todo_texto, completar = [], [], [], []
    hay_licencia = hay_ia = hay_facultad = False

    for n, sid in enumerate(ids, 1):
        f = os.path.join(d, 'slides', sid + '.html')
        if not os.path.exists(f):
            errores.append(f'{sid}: falta slides/{sid}.html'); continue
        src = open(f, encoding='utf8').read()
        L = Lamina(); L.feed(src)
        visibles = ' '.join(t for t, aux, px, ti in L.textos)
        todo_texto.append(visibles)
        # Fondo oficial
        if not L.fondo:
            errores.append(f'{sid}: sin data-fondo (debe usar un fondo de la plantilla oficial)')
        if n == 1 and L.fondo not in FONDOS_PORTADA:
            errores.append(f'{sid}: la primera diapositiva debe ser una portada oficial ({", ".join(sorted(FONDOS_PORTADA))})')
        if n == len(ids) and L.fondo != 'cierre':
            errores.append(f'{sid}: la última diapositiva debe ser el cierre oficial (data-fondo="cierre")')
        # Colores
        for st in L.estilos:
            for c in re.findall(r'#[0-9A-Fa-f]{6}\b|#[0-9A-Fa-f]{3}\b', st):
                c6 = hex6(c)
                if c6 not in PALETA and not neutro(c6):
                    errores.append(f'{sid}: color {c6} fuera de la paleta institucional')
        # Tipografía
        for st in L.estilos:
            for fam in re.findall(r'font-family:\s*([^;]+)', st):
                for parte in fam.split(','):
                    p = parte.strip().strip('\'"').lower()
                    if p and p not in FUENTES_OK:
                        errores.append(f'{sid}: fuente «{parte.strip()}» (use Open Sans; IBM Plex Mono solo en ecuaciones)')
        # Tamaños y densidad
        palabras = 0
        for t, aux, px, titulo in L.textos:
            if aux:
                continue
            palabras += len(t.split())
            minimo = MIN_TITULO if titulo else MIN_CUERPO
            if px is None:
                avisos.append(f'{sid}: texto sin tamaño explícito: «{t[:40]}»')
            elif px < minimo:
                errores.append(f'{sid}: «{t[:40]}» mide {px:g} px (mínimo {minimo} px; márquelo data-aux solo si es pie, ceja, crédito o referencia)')
        if palabras > MAX_PALABRAS:
            errores.append(f'{sid}: {palabras} palabras visibles (máximo {MAX_PALABRAS}; pase el resto al guion)')
        # Imágenes
        figs = [i for i in L.imgs if (i.get('src') or '').startswith('fig:')]
        for i in L.imgs:
            if not (i.get('alt') or '').strip():
                errores.append(f'{sid}: imagen {i.get("src", "")[:30]} sin texto alternativo')
        if figs and not re.search(r'Elaboración propia|Fuente:|©|CC BY|Tomado de|Adaptado de', src):
            errores.append(f'{sid}: tiene figuras pero no hay crédito (Elaboración propia / Fuente: autor, licencia)')
        # Otros
        completar += [f'{sid}: {m}' for m in re.findall(r'\[COMPLETAR[^\]]*\]', src)]
        if re.search(r'Vigilada\s+Mineducaci', src, re.I):
            errores.append(f'{sid}: "Vigilada Mineducación" no se usa en material de clase')
        hay_licencia |= bool(re.search(r'CC BY|©', visibles))
        hay_ia |= bool(re.search(r'\bIA\b|inteligencia artificial', visibles, re.I))
        hay_facultad |= bool(re.search(r'Facultad de ', visibles))

    if not hay_licencia:
        errores.append('ningún crédito de autoría y licencia (p. ej. © 2026 Docente, Universidad del Cauca. CC BY-NC-SA 4.0)')
    if not hay_facultad:
        avisos.append('no aparece "Facultad de ..." en ninguna diapositiva (encabezado de dos niveles)')
    if not hay_ia:
        avisos.append('no hay nota de transparencia sobre el uso de IA (opcional, según el docente)')

    errores, avisos = list(dict.fromkeys(errores)), list(dict.fromkeys(avisos))
    def marca(ok): return '[x]' if ok else '[ ]'
    err_txt = '\n'.join(errores)
    lista = [
        '## Lista de verificación §5 (condiciones_material_unicauca.md)', '',
        '**Marca**',
        f'- {marca(not re.search("data-fondo|portada|cierre oficial", err_txt))} Plantilla oficial sin modificar (fondos de la plantilla, portada y cierre) — automático',
        '- [ ] Logo: el de los fondos oficiales, sin superponer nada en su área de protección — revisar en capturas',
        f'- {marca(hay_facultad)} Encabezado de dos niveles (Universidad + Facultad) — automático',
        '- [ ] Sin logos de grupos, dependencias ni marcas de gobierno — revisar a mano',
        f'- {marca("fuera de la paleta" not in err_txt)} Colores dentro de la paleta — automático',
        f'- {marca("fuente «" not in err_txt)} Tipografía Open Sans — automático',
        f'- {marca("Vigilada" not in err_txt)} Sin "Vigilada Mineducación" — automático',
        '', '**Pedagogía**',
        '- [ ] RA declarado y alineado (si el docente lo pidió) — revisar a mano',
        '- [ ] Estructura: agenda o activación, desarrollo, síntesis — revisar a mano',
        f'- {marca("palabras visibles" not in err_txt)} Texto breve (<= {MAX_PALABRAS} palabras) y guion completo en <aside> — automático',
        '', '**Académico e inclusión**',
        f'- {marca("sin texto alternativo" not in err_txt and "no hay crédito" not in err_txt)} Imágenes con texto alternativo y crédito — automático',
        f'- {marca(hay_licencia)} Créditos de autoría y licencia — automático',
        f'- {marca("mide" not in err_txt)} Tamaños mínimos (títulos {MIN_TITULO} px, cuerpo {MIN_CUERPO} px) — automático',
        '- [ ] Contraste >= 4.5:1 y no transmitir información solo con color — revisar en capturas',
        f'- {marca(not completar)} Sin datos inventados; pendientes marcados [COMPLETAR] — {len(completar)} pendientes',
    ]
    salida = [f'# Verificación Unicauca · {os.path.basename(d)}', '', f'{len(ids)} diapositivas · {len(errores)} errores · {len(avisos)} avisos', '']
    if errores: salida += ['## Errores', ''] + [f'- {e}' for e in errores] + ['']
    if avisos: salida += ['## Avisos', ''] + [f'- {a}' for a in avisos] + ['']
    if completar: salida += ['## Pendientes [COMPLETAR]', ''] + [f'- {c}' for c in completar] + ['']
    salida += lista
    texto = '\n'.join(salida)
    print(texto)
    if informe:
        open(informe, 'w', encoding='utf8').write(texto + '\n')
        print(f'\nInforme guardado en {informe}')
    sys.exit(1 if errores else 0)


if __name__ == '__main__':
    main()
