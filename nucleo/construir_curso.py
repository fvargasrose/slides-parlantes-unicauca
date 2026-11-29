#!/usr/bin/env python3
"""Construye las clases parlantes de un curso (cualquier asignatura) en proyectos/<curso>/.

  python construir_curso.py <proyectos/curso> revision [N…]    diapositivas (PPTX) y guion (Word) para revisar, SIN voz
  python construir_curso.py <proyectos/curso> leer-guion N     muestra lo que el docente cambió o comentó en el Word
  python construir_curso.py <proyectos/curso> aprobar N…       registra la aprobación del docente
  python construir_curso.py <proyectos/curso> final [N…]       clases parlantes con voz (exige aprobación) + índice
  python construir_curso.py <proyectos/curso> indice           solo el índice
Opciones: --paquete (con final: PPTX y guion Word de la versión final) · --forzar (reemplazar un Word ya editado)
N es el número de semana o clase. Sin N, se toman todas las carpetas semanaN/ que tengan guion.py.

Cada curso tiene: curso.json, material/ (datos comunes), semanaN/{guion.py, figuras.py, geo.py, material/, fotos/}.
Resultados: salida/revision/ y salida/clases_html/.
"""
import difflib, hashlib, html, importlib.util, json, os, re, shutil, subprocess, sys, time

NUCLEO = os.path.dirname(os.path.abspath(__file__))
HERR = os.path.join(NUCLEO, 'herramientas')
sys.path.insert(0, HERR)
import navegador as nav

CURSO_DIR = None   # carpeta del curso
C = {}             # curso.json
OBLIGATORIOS = ['curso', 'facultad', 'programa', 'docente', 'periodo', 'licencia', 'anio']
DEFECTO = {'codigo': '', 'unidad': 'Semana', 'saludo': '', 'nota_ia': 'Generado por IA bajo supervisión del profesor',
           'nota_datos': '', 'fuentes_del_guion': 'del material entregado por el docente', 'asistente_ia': 'un asistente de IA',
           'voz': 'es-CO-SalomeNeural', 'voz_nombre': 'Salomé · Colombia', 'voz_velocidad': '+0%', 'idioma': 'es-CO',
           'fondo': 'contenido_rojo', 'pasos': [], 'descripcion_indice': '', 'unidades': []}
COLORES = {'azul': '#001282', 'rojo': '#AD0000', 'azul2': '#0051C6', 'rojo2': '#E52724', 'morado': '#4C19AF',
           'turquesa': '#04B2B5', 'cian': '#16A8E1', 'naranja': '#EC6C1F', 'verde': '#249337', 'lima': '#8CBD22',
           'azul3': '#002A9E', 'gris': '#6E6E6E'}
SEC = ("font-family:'Open Sans', Arial, sans-serif;color:#222222;padding:60px 200px 110px 128px;"
       "display:flex;flex-direction:column;gap:22px")
ANCHO = 1592


def esc(s): return html.escape(str(s), quote=False)


def col(c): return COLORES.get(c, c)


def rich(t):
    """**negrita**, {id|texto resaltado}, saltos de línea con \\n."""
    t = html.escape(t, quote=False).replace(' %', ' %')
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'\{(\w+)\|(.+?)\}', lambda m: f'<span id="{m.group(1)}" style="background:#FFFFFF;border-bottom:6px solid #E52724;font-weight:700;padding:0 4px">{m.group(2)}</span>', t)
    return t.replace('\n', '<br>')


def caja(id_, label, texto, color, borde='top', label_px=44, extra='', texto_px=38):
    b = f'border-{borde}:10px solid {col(color)}'
    lab = f'<p style="font-size:{label_px}px;font-weight:700;line-height:1.15;color:#001282">{rich(label)}</p>' if label else ''
    txt = f'<p style="font-size:{texto_px}px;line-height:1.3">{rich(texto)}</p>' if texto else ''
    return (f'<div id="{id_}" style="background:#F2F2F2;{b};border-radius:14px;padding:30px 32px;min-height:200px;box-sizing:border-box;'
            f'display:flex;flex-direction:column;gap:14px;{extra}">{lab}{txt}</div>')


def mini_ciclo(paso):
    """Tira de pasos del curso (curso.json → "pasos") con el actual resaltado (1..n; admite una lista)."""
    chips = []
    for i, n in enumerate(C['pasos'], 1):
        on = (i == paso) or (isinstance(paso, (tuple, list)) and i in paso)
        st = ('background:#001282;color:#FFFFFF;border:4px solid #001282' if on else 'background:#F2F2F2;color:#555555;border:4px solid #CCCCCC')
        chips.append(f'<div id="p{i}" style="{st};border-radius:999px;padding:12px 26px;font-size:36px;font-weight:700">{i}. {esc(n)}</div>')
    return f'<div style="display:flex;gap:16px;flex-wrap:wrap">{"".join(chips)}</div>'


def comp(c):
    k = c[0]
    if k == 'lead':
        return f'<p id="{c[2] if len(c) > 2 else "p1"}" style="font-size:44px;line-height:1.3">{rich(c[1])}</p>'
    if k == 'fig':   # ('fig', nombre, ancho_px, alto_px, alt, credito)
        _, nombre, w, h, alt = c[:5]
        cred = c[5] if len(c) > 5 else 'Elaboración propia.'
        return (f'<figure style="display:flex;flex-direction:column;gap:8px;align-items:center;margin:0"><img src="fig:{nombre}" alt="{html.escape(alt)}" '
                f'style="width:{w}px;height:{h}px;object-fit:contain;background:#FFFFFF;border:1px solid #DDDDDD;border-radius:12px">'
                f'<figcaption data-aux style="font-size:24px;color:#555555">{html.escape(cred)}</figcaption></figure>')
    if k == 'cards':
        _, ncols, items = c[:3]
        pref = c[3] if len(c) > 3 else 'c'
        inner = ''.join(caja(f'{pref}{i}', l, t, co) for i, (l, t, co) in enumerate(items, 1))
        return f'<div style="display:grid;grid-template-columns:repeat({ncols},1fr);gap:32px;align-items:stretch">{inner}</div>'
    if k == 'chain':
        items = c[1]; n = len(items); w = int((ANCHO - (n - 1) * 70) / n)
        out = []
        for i, (l, t, co) in enumerate(items, 1):
            if i > 1: out.append('<x-connector style="width:70px;color:#001282;border-width:4px"></x-connector>')
            out.append(caja(f'b{i}', l, t, co, label_px=40 if n >= 4 else 44, extra=f'width:{w}px;box-sizing:border-box'))
        return f'<div style="display:flex;align-items:stretch">{"".join(out)}</div>'
    if k == 'quote':
        fuente = f'<p data-aux style="font-size:26px;color:#555555;margin-top:12px">{rich(c[2])}</p>' if len(c) > 2 and c[2] else ''
        return (f'<div id="q" style="background:#F2F2F2;border-left:12px solid #001282;border-radius:12px;padding:40px 52px">'
                f'<p style="font-size:52px;line-height:1.35;font-style:italic;color:#222222">«{rich(c[1])}»</p>{fuente}</div>')
    if k == 'compare':
        a, b = c[1], c[2]
        return (f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:stretch">'
                f'{caja("izq", a[0], a[1], a[2], label_px=44)}{caja("der", b[0], b[1], b[2], label_px=44)}</div>')
    if k == 'ciclo':   # tira de pasos con el actual resaltado
        return mini_ciclo(c[1])
    raise ValueError(k)


CSS = r'''<style>
:root { --azul:#001282; --rojo:#AD0000; --bg:#FFFFFF; --surface:#F2F2F2; --line:#D9D9D9; --muted:#555555; --txt:#222222 }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bg:#0E1230; --surface:#1A1F45; --line:#33396B; --muted:#B5B9D6; --txt:#F2F2F8; --azul:#9DB4FF; --rojo:#FF8A8A } }
body { margin:0; background:var(--bg); color:var(--txt); font-family:'Open Sans', Arial, sans-serif; line-height:1.5 }
header.cab { background:var(--azul); color:#fff; padding:28px 0 }
.in { max-width:1040px; margin:0 auto; padding:0 20px }
.ceja { font-size:13px; letter-spacing:.12em; text-transform:uppercase; font-weight:700; opacity:.9 }
h1 { margin:6px 0 8px; font-size:34px; line-height:1.15 }
main { max-width:1040px; margin:0 auto; padding:24px 20px 56px; display:flex; flex-direction:column; gap:18px }
.uso { background:var(--surface); border-left:6px solid var(--rojo); border-radius:8px; padding:14px 18px; margin:0 }
ul.lista { list-style:none; margin:0; padding:0; display:flex; flex-direction:column; gap:14px }
a.clase { display:flex; gap:18px; align-items:center; text-decoration:none; color:inherit; background:var(--surface); border:1px solid var(--line); border-radius:14px; padding:18px 20px }
a.clase:hover { border-color:var(--azul) } a.clase:focus-visible { outline:3px solid #F8AE15; outline-offset:2px }
.num { flex:none; width:52px; height:52px; border-radius:50%; background:var(--azul); color:#fff; font-weight:800; font-size:24px; display:grid; place-items:center }
.txt h3 { margin:0 0 4px; font-size:20px; color:var(--azul) } .txt p { margin:0; color:var(--muted) }
.pie { display:flex; flex-direction:column; gap:4px; font-size:13px; color:var(--muted); border-top:1px solid var(--line); padding-top:14px }
</style>
'''


def etiqueta(T):
    return T.get('etiqueta', f'{C["unidad"]} {T["num"]}')


def curso_con_codigo():
    return C['curso'] + (f' ({C["codigo"]})' if C['codigo'] else '')


def pie(T, n):
    return (f'<p data-aux style="position:absolute;left:128px;bottom:40px;width:1500px;font-size:24px;color:#555555">'
            f'{esc(C["curso"])} · {esc(etiqueta(T))} · {n}</p>\n')


def ceja(t):
    return f'<p data-aux style="font-size:26px;letter-spacing:3px;text-transform:uppercase;color:#AD0000;font-weight:700">{esc(t)}</p>\n'


H2 = '<h2 style="font-size:60px;font-weight:700;line-height:1.1;color:#001282">'


def contenido(T, n, s):
    body = ('<div style="flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center;align-items:stretch;gap:30px;padding-bottom:24px">'
            + ''.join(comp(c) for c in s['cuerpo']) + '</div>')
    return (f'<section id="{s["id"]}" data-fondo="{T.get("fondo", C["fondo"])}" style="{SEC}">\n' + ceja(s['ceja'])
            + f'{H2}{rich(s["titulo"])}</h2>\n{body}\n' + pie(T, n) + f'<aside>{s["guion"].strip()}</aside>\n</section>\n')


def portadas(T):
    saludo = (T.get('bienvenida') or C['saludo']).strip() or 'Bienvenidos a la Universidad del Cauca.'
    pa = ('<section id="portada-acreditacion" data-fondo="portada_acreditacion" style="font-family:\'Open Sans\', Arial, sans-serif">\n'
          '<h1 data-aux style="position:absolute;left:-4000px;font-size:24px">Universidad del Cauca</h1>\n'
          f'<aside>{saludo}</aside>\n</section>\n')
    tam = T.get('h1px', 96)
    pc = ('<section id="portada-curso" data-fondo="portada_curso" style="font-family:\'Open Sans\', Arial, sans-serif;color:#FFFFFF">\n'
          '<div style="position:absolute;left:740px;top:290px;width:1060px;display:flex;flex-direction:column;gap:22px">\n'
          f'<p style="font-size:36px;font-weight:700;line-height:1.25">{esc(C["facultad"])}</p>\n'
          f'<h1 style="font-size:{tam}px;font-weight:700;line-height:1.02">{esc(T["titulo"])}</h1>\n'
          f'<p style="font-size:44px;font-weight:300;line-height:1.2">{esc(curso_con_codigo())} · {esc(etiqueta(T))}</p>\n'
          f'<p style="font-size:36px;line-height:1.2">{esc(C["docente"])}</p>\n'
          f'<p style="font-size:36px;font-weight:600;line-height:1.2">Periodo {esc(C["periodo"])}</p>\n'
          f'</div>\n<aside>{T["portada"].strip()}</aside>\n</section>\n')
    return pa, pc


def creditos(T, n):
    lis = ''.join(f'<li>{rich(r)}</li>' for r in T.get('referencias', []))
    nota = ' '.join(x for x in [
        C['nota_datos'],
        f'Guion y diapositivas generados por IA ({C["asistente_ia"]}) a partir {C["fuentes_del_guion"]}, bajo supervisión del profesor {C["docente"]}.',
        'Voz sintética: Microsoft Edge TTS.'] if x)
    return (f'<section id="creditos" data-fondo="{T.get("fondo", C["fondo"])}" style="{SEC}">\n' + ceja('Créditos')
            + f'{H2}Referencias y créditos</h2>\n'
            f'<ol data-aux style="font-size:26px;line-height:1.35;color:#222222;padding-left:40px">{lis}</ol>\n'
            '<div data-aux style="border-top:2px solid #DDDDDD;padding-top:18px;display:flex;flex-direction:column;gap:8px">\n'
            f'<p style="font-size:28px;font-weight:700;color:#001282">© {C["anio"]} {esc(C["docente"])}, Universidad del Cauca. {esc(C["licencia"].rstrip("."))}.</p>\n'
            f'<p style="font-size:26px;color:#444444">{esc(C["programa"])} · {esc(C["facultad"])}.</p>\n'
            f'<p style="font-size:26px;color:#444444">{esc(nota)}</p>\n'
            '</div>\n' + pie(T, n) + f'<aside>{T["guion_creditos"].strip()}</aside>\n</section>\n')


def cierre(T):
    return ('<section id="cierre" data-fondo="cierre" style="font-family:\'Open Sans\', Arial, sans-serif">\n'
            '<h1 data-aux style="position:absolute;left:-4000px;font-size:24px">Universidad del Cauca</h1>\n'
            '<p data-aux style="position:absolute;left:0;width:1920px;bottom:22px;text-align:center;font-size:28px;font-weight:600;color:#FFFFFF;'
            f'text-shadow:0 2px 8px rgba(0,0,0,.45)">{esc(C["nota_ia"])} {esc(C["docente"])}.</p>\n'
            f'<aside>{T["guion_cierre"].strip()}</aside>\n</section>\n')


def js_str(s): return json.dumps(s, ensure_ascii=False)


def carpeta(n): return os.path.join(CURSO_DIR, f'semana{n}')


def numeros():
    out = []
    for d in os.listdir(CURSO_DIR):
        m = re.fullmatch(r'semana(\d+)', d)
        if m and os.path.exists(os.path.join(CURSO_DIR, d, 'guion.py')):
            out.append(int(m.group(1)))
    return sorted(out)


def cargar(n):
    f = os.path.join(carpeta(n), 'guion.py')
    if not os.path.exists(f):
        sys.exit(f'No existe {f}')
    for p in (NUCLEO, CURSO_DIR):
        if p not in sys.path:
            sys.path.insert(0, p)
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location(f'guion{n}', f)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    T = m.TEMA
    T['num'] = n
    T.setdefault('archivo', f'{C["unidad"]}{n}.html')
    T.setdefault('descripcion', '')
    return T


def temas():
    """Clases hechas y, según curso.json → "unidades", las que aún faltan."""
    hechas = {n: cargar(n) for n in numeros()}
    for u in C['unidades']:
        if u['num'] not in hechas:
            hechas[u['num']] = {'num': u['num'], 'titulo': u['titulo'], 'descripcion': '', 'archivo': '', 'pendiente': True}
    return [hechas[n] for n in sorted(hechas)]


def vecinos(n):
    listos = [t for t in temas() if not t.get('pendiente')]
    k = [t['num'] for t in listos].index(n)
    indice_ = {'url': f'index.html#clase-{n}', 'titulo': 'Índice', 'clase': False}
    def liga(t): return {'url': t['archivo'], 'titulo': f'{etiqueta(t)} · {t["titulo"]}', 'clase': True}
    return (liga(listos[k - 1]) if k > 0 else indice_), (liga(listos[k + 1]) if k + 1 < len(listos) else indice_)


def correr(args, cwd=None, extra_env=None, captura=True):
    env = {**os.environ, 'PYTHONUTF8': '1', 'PYTHONIOENCODING': 'utf-8', 'PYTHONDONTWRITEBYTECODE': '1', **(extra_env or {})}
    return subprocess.run(args, cwd=cwd, env=env, capture_output=captura, text=True, encoding='utf-8', errors='replace')


def generar(n, voz):
    """voz=False: borrador mudo para revisión. voz=True: clase parlante final."""
    if not shutil.which('node'):
        sys.exit('No encontré Node.js (ejecute: python nucleo/herramientas/diagnostico.py)')
    T = cargar(n)
    sem = carpeta(n)
    cdir = os.path.join(sem, 'clase' if voz else 'borrador')
    sdir = os.path.join(cdir, 'slides'); fdir = os.path.join(cdir, 'fig')
    shutil.rmtree(sdir, ignore_errors=True); shutil.rmtree(fdir, ignore_errors=True)
    os.makedirs(sdir); os.makedirs(fdir)
    if os.path.exists(os.path.join(cdir, 'geom.json')):
        os.remove(os.path.join(cdir, 'geom.json'))
    # fotos e imágenes del material, ya preparadas con herramientas/preparar_fotos.py
    fotos = os.path.join(sem, 'fotos')
    if os.path.isdir(fotos):
        for f in os.listdir(fotos):
            if f.lower().endswith(('.png', '.jpg', '.jpeg', '.svg', '.webp', '.gif')):
                shutil.copy(os.path.join(fotos, f), fdir)
    figs = os.path.join(sem, 'figuras.py')
    if os.path.exists(figs):
        shutil.copy(figs, os.path.join(cdir, 'figuras.py'))
        datos_dirs = [os.path.join(sem, 'material'), os.path.join(CURSO_DIR, 'material')]
        r = correr([sys.executable, os.path.join(HERR, 'geom.py'), 'figuras.py', 'geom.json'], cwd=cdir,
                   extra_env={'PYTHONPATH': os.pathsep.join([NUCLEO, CURSO_DIR]), 'SP_DATOS': os.pathsep.join(datos_dirs)})
        if r.returncode:
            sys.exit('FIGURAS: ' + r.stdout + r.stderr)
        for l in (r.stdout + r.stderr).splitlines():
            if 'AVISO' in l or 'Warning' in l:
                print('  ' + l)
    pa, pc = portadas(T)
    files = {'portada-acreditacion': pa, 'portada-curso': pc}
    orden = ['portada-acreditacion', 'portada-curso']
    marcas = {'portada-curso': T.get('marcas_portada', [])}
    for s in T['slides']:
        if s['id'] in files or s['id'] in ('creditos', 'cierre'):
            sys.exit(f'id de diapositiva repetido o reservado: {s["id"]}')
        orden.append(s['id'])
        files[s['id']] = contenido(T, len(orden), s)
        marcas[s['id']] = s.get('marcas', [])
    orden.append('creditos'); files['creditos'] = creditos(T, len(orden))
    marcas['creditos'] = T.get('marcas_creditos', [])
    orden.append('cierre'); files['cierre'] = cierre(T)
    for k, v in files.items():
        with open(os.path.join(sdir, k + '.html'), 'w', encoding='utf-8') as f:
            f.write(v)
    mk = []
    for sid in orden:
        ms = marcas.get(sid) or []
        if ms:
            rows = ',\n'.join(f'    [{js_str(fr)}, {acc}]' for fr, acc in ms)
            mk.append(f'  {js_str(sid)}: [\n{rows}\n  ]')
    destino = os.path.join(CURSO_DIR, 'salida', 'clases_html') if voz else os.path.join(CURSO_DIR, 'salida', 'revision', '_borrador')
    os.makedirs(destino, exist_ok=True)
    salida = os.path.join(destino, T['archivo'])
    ant, sig = vecinos(n)
    vozjs = ''
    if voz:
        v = {'voz': C['voz'], 'nombre': C['voz_nombre'], 'velocidad': C['voz_velocidad']}
        vozjs = f'  vozGrabada: {json.dumps(v, ensure_ascii=False)},\n'
        # el nombre de cada audio depende solo del texto: si cambia la voz o la velocidad, hay que rehacerlos
        adir = os.path.join(cdir, 'audio'); marca_voz = os.path.join(adir, 'voz.txt')
        firma = f'{C["voz"]} {C["voz_velocidad"]}'
        if os.path.isdir(adir):
            previa = open(marca_voz, encoding='utf-8').read() if os.path.exists(marca_voz) else ''
            if previa != firma:
                shutil.rmtree(adir)
        os.makedirs(adir, exist_ok=True)
        with open(marca_voz, 'w', encoding='utf-8') as f:
            f.write(firma)
    pj = (f"// Generado por construir_curso.py desde semana{n}/guion.py. No editar a mano.\n"
          "const { CLEAR, NOSPOT, HIDE, UNZOOM, NOLABEL, COL, sp, spot, cu, la, zo, E, at, rg, pa, px, tr, fn, foto, zona, trazo, fpx, zpx, tpx, et } = global.parlante;\n"
          "const D = require('./datos.json');\n"
          "module.exports = {\n"
          f"  titulo: {js_str(T['titulo'] + ' · ' + C['curso'])},\n"
          f"  descripcion: {js_str(T['descripcion'])},\n"
          f"  idioma: {js_str(C['idioma'])},\n  vocesPreferidas: ['es-CO', 'es-MX', 'es-US', 'es-419', 'es-ES'],\n" + vozjs +
          "  pausaAutomatica: 1400,\n  velocidad: 1,\n"
          f"  indice: {{ url: {js_str(f'index.html#clase-{n}')}, texto: 'Índice' }},\n"
          f"  anterior: {json.dumps(ant, ensure_ascii=False)},\n  siguiente: {json.dumps(sig, ensure_ascii=False)},\n"
          f"  salida: {js_str(os.path.relpath(salida, cdir).replace(os.sep, '/'))},\n  exigirFondo: true,\n"
          f"  orden: {json.dumps(orden)},\n"
          "  marcas: {\n" + ',\n'.join(mk) + "\n  },\n};\n")
    with open(os.path.join(cdir, 'proyecto.js'), 'w', encoding='utf-8') as f:
        f.write(pj)
    with open(os.path.join(cdir, 'datos.json'), 'w', encoding='utf-8') as f:
        json.dump(T.get('datos', {}), f)
    lex = [["«|»", " "], ["\\bIA\\b", "inteligencia artificial"]] + T.get('pronunciacion', []) + [["(\\d),(\\d)", "$1 coma $2"]]
    with open(os.path.join(cdir, 'pronunciacion.json'), 'w', encoding='utf-8') as f:
        json.dump(lex, f, ensure_ascii=False, indent=1)

    def construir():
        r = correr(['node', os.path.join(NUCLEO, 'construir.js'), cdir])
        if r.returncode:
            sys.exit(r.stdout + r.stderr)
        return r
    r = construir()
    if voz:
        g = correr([sys.executable, os.path.join(HERR, 'voz_edge.py'), cdir, '--hilos', '6'], captura=False)
        r = construir()
        if g.returncode:
            sys.exit(f'ERROR: quedaron frases sin audio en la clase {n}. Revise la conexión a internet y repita «final {n}».')
    print(f'{etiqueta(T)}: ' + (r.stdout.strip().splitlines() or [''])[-1])
    for l in r.stderr.strip().splitlines():
        print('  ' + l)
    return T, cdir, salida


def revisar_calidad(n, cdir, pagina):
    """Marcas en el navegador + lista Unicauca. Devuelve True si no hay errores."""
    m = correr([sys.executable, os.path.join(HERR, 'verificar.py'), pagina])
    print('  Marcas: ' + (m.stdout.strip().splitlines() or [m.stderr])[-1])
    if m.returncode:
        print('\n'.join('    ' + l for l in m.stdout.splitlines() if not l.startswith('ok ')))
    informe = os.path.join(carpeta(n), 'verificacion_unicauca.md')
    u = correr([sys.executable, os.path.join(HERR, 'verificar_unicauca.py'), cdir, '--informe', informe])
    res = re.search(r'\d+ diapositivas · \d+ errores · \d+ avisos', u.stdout)
    print(f'  Unicauca: {res.group(0) if res else u.stderr} → {os.path.relpath(informe, CURSO_DIR)}')
    return not m.returncode and not u.returncode


# ---------- Guion en Word para revisión ----------
def texto_guion(slide_html):
    m = re.search(r'<aside>([\s\S]*?)</aside>', slide_html)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1) if m else '')).replace('\xa0', ' ')
    return [p for p in (re.sub(r'\s+', ' ', p).strip() for p in re.split(r'\n\s*\n', t)) if p]


def guiones_de(cdir):
    with open(os.path.join(cdir, 'proyecto.js'), encoding='utf-8') as f:
        pj = f.read()
    orden = re.findall(r'"([^"]+)"', re.search(r'orden:\s*\[(.*?)\]', pj, re.S).group(1))
    out = []
    for sid in orden:
        with open(os.path.join(cdir, 'slides', sid + '.html'), encoding='utf-8') as f:
            src = f.read()
        m = re.search(r'<h[12][^>]*>([\s\S]*?)</h[12]>', src)
        titulo = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else sid
        out.append((sid, titulo, texto_guion(src)))
    return out


def word_guion(T, cdir, imagenes, destino):
    import docx
    from docx.enum.style import WD_STYLE_TYPE
    from docx.shared import Inches, Pt, RGBColor
    d = docx.Document()
    sec = d.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    for lado in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
        setattr(sec, lado, Inches(0.9))
    d.styles['Normal'].font.name = 'Open Sans'; d.styles['Normal'].font.size = Pt(11)
    for nombre, tam, color, cursiva in (('Guion', 12, '222222', False), ('Comentario', 11, 'AD0000', True), ('Etiqueta', 9, '555555', False)):
        st = d.styles.add_style(nombre, WD_STYLE_TYPE.PARAGRAPH)
        st.base_style = d.styles['Normal']; st.font.size = Pt(tam); st.font.italic = cursiva
        st.font.color.rgb = RGBColor.from_string(color); st.paragraph_format.space_after = Pt(8)
        st.next_paragraph_style = st
    guiones = guiones_de(cdir)
    palabras = sum(len(' '.join(p).split()) for _, _, p in guiones)
    d.add_heading(f'Guion para revisar · {etiqueta(T)}: {T["titulo"]}', 0)
    d.add_paragraph(f'{C["curso"]} · {C["docente"]} · {len(guiones)} diapositivas · {palabras} palabras ≈ {max(1, round(palabras / 130))} min')
    d.add_paragraph('Cómo revisar: edite directamente el texto narrado (en negro). Para pedir cambios en la imagen o el diseño, '
                    'escriba debajo de «Comentarios del docente». No cambie los títulos ni lo que está entre corchetes [id: …]. '
                    'Guarde el archivo con el mismo nombre y avise en el chat.')
    for k, (sid, titulo, pars) in enumerate(guiones, 1):
        d.add_heading(f'{k}. {titulo}  [id: {sid}]', 2)
        png = os.path.join(imagenes, sid + '.png')
        if os.path.exists(png):
            d.add_picture(png, width=Inches(5.2))
        d.add_paragraph('Texto narrado:', style='Etiqueta')
        for p in pars:
            d.add_paragraph(p, style='Guion')
        d.add_paragraph('Comentarios del docente (escriba debajo):', style='Etiqueta')
        d.add_paragraph('', style='Comentario')
    d.save(destino)


def leer_word(ruta):
    """{id: (párrafos del guion, comentarios)}. Incluye texto insertado con control de cambios y excluye el borrado."""
    import docx
    from docx.oxml.ns import qn
    d = docx.Document(ruta)
    out, sid, zona_com = {}, None, False
    for p in d.paragraphs:
        t = ''.join((el.text or '') if el.tag == qn('w:t') else ' ' for el in p._p.iter(qn('w:t'), qn('w:br'), qn('w:tab')))
        t = re.sub(r'\s+', ' ', t).strip()
        est = p.style.name
        m = re.search(r'\[id:\s*([\w.-]+)\s*\]', t)
        if m:
            sid, zona_com = m.group(1), False
            out[sid] = ([], [])
            continue
        if sid is None or not t:
            continue
        if t.startswith('Comentarios del docente'):
            zona_com = True
            resto = t.split(':', 1)[1].strip() if ':' in t else ''
            if resto:
                out[sid][1].append(resto)
        elif t == 'Texto narrado:':
            zona_com = False
        elif zona_com or est == 'Comentario':
            out[sid][1].append(t)
        else:
            out[sid][0].append(t)
    return out


def ruta_revision(n, ext):
    nombre = 'diapositivas' if ext == 'pptx' else 'guion'
    return os.path.join(CURSO_DIR, 'salida', 'revision', f'{C["unidad"]}{n}_{nombre}.{ext}')


def exportar(T, cdir, pagina, pptx_path, docx_path):
    with nav.temporal() as tmp:
        r = correr([sys.executable, os.path.join(HERR, 'exportar_pptx.py'), cdir, pagina, pptx_path, '--imagenes', tmp])
        if r.returncode:
            sys.exit(r.stdout + r.stderr)
        word_guion(T, cdir, tmp, docx_path)
    print(f'  Diapositivas: {pptx_path}\n  Guion:        {docx_path}')


def sha(ruta):
    with open(ruta, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def leer_json(ruta):
    with open(ruta, encoding='utf-8') as f:
        return json.load(f)


def revision(ns, forzar):
    os.makedirs(os.path.join(CURSO_DIR, 'salida', 'revision'), exist_ok=True)
    bien = True
    for n in ns:
        docx_path = ruta_revision(n, 'docx')
        estado = os.path.join(carpeta(n), 'revision_enviada.json')
        if os.path.exists(docx_path) and os.path.exists(estado) and not forzar and sha(docx_path) != leer_json(estado)['docx_sha']:
            copia = docx_path[:-5] + time.strftime('_docente_%Y%m%d_%H%M%S.docx')
            shutil.copy(docx_path, copia)
            print(f'AVISO: el docente había editado el Word; guardé una copia en {copia}')
        T, cdir, pagina = generar(n, voz=False)
        bien &= revisar_calidad(n, cdir, pagina)
        exportar(T, cdir, pagina, ruta_revision(n, 'pptx'), docx_path)
        with open(estado, 'w', encoding='utf-8') as f:
            json.dump({'docx_sha': sha(docx_path), 'huella': huella_fuentes(n),
                       'guion': {sid: pars for sid, _, pars in guiones_de(cdir)}}, f, ensure_ascii=False, indent=1)
    if not bien:
        sys.exit('Hay errores de verificación (ver arriba): corríjalos antes de enviar la revisión al docente.')


def leer_guion(n):
    ruta = ruta_revision(n, 'docx')
    estado = os.path.join(carpeta(n), 'revision_enviada.json')
    if not os.path.exists(ruta) or not os.path.exists(estado):
        sys.exit('Primero ejecute «revision» para esa clase.')
    antes = leer_json(estado)['guion']
    ahora = leer_word(ruta)
    cambios = 0
    for sid, pars in antes.items():
        if sid not in ahora:
            print(f'\n[{sid}] ¡No está en el Word! ¿Se borró el título? Pregunte al docente si quiere quitar la diapositiva.')
            cambios += 1
            continue
        nuevo, com = ahora[sid]
        if nuevo != pars:
            cambios += 1
            print(f'\n[{sid}] TEXTO CAMBIADO')
            for l in difflib.unified_diff(pars, nuevo, lineterm='', n=0):
                if not l.startswith(('---', '+++', '@@')):
                    print('  ' + l)
        if com:
            cambios += 1
            print(f'\n[{sid}] COMENTARIOS: ' + ' / '.join(com))
    print(f'\n{cambios} cambios o comentarios.' if cambios else 'El docente no cambió el texto ni escribió comentarios en el Word.')
    if cambios:
        print('Aplíquelos en guion.py (las frases de las marcas deben seguir existiendo) y vuelva a ejecutar «revision».')
    print('Los globos de comentario de Word no se leen: deben ir en «Comentarios del docente» o en el chat.')


def huella_fuentes(n):
    """Todo lo que, si cambia, obliga a aprobar otra vez."""
    h = hashlib.sha256()
    rutas = [os.path.join(CURSO_DIR, 'curso.json')] + [os.path.join(carpeta(n), f) for f in ('guion.py', 'figuras.py', 'geo.py')]
    for base in (os.path.join(carpeta(n), 'material'), os.path.join(carpeta(n), 'fotos'), os.path.join(CURSO_DIR, 'material')):
        for d, dirs, fs in os.walk(base):
            dirs.sort()
            rutas += [os.path.join(d, f) for f in sorted(fs)]
    for r in rutas:
        if os.path.exists(r):
            with open(r, 'rb') as f:
                # fin de línea normalizado: git en Windows puede convertir LF en CRLF
                h.update(os.path.relpath(r, CURSO_DIR).replace(os.sep, '/').encode() + f.read().replace(b'\r\n', b'\n'))
    return h.hexdigest()


def aprobar(ns):
    for n in ns:
        estado = os.path.join(carpeta(n), 'revision_enviada.json')
        if not os.path.exists(estado):
            sys.exit(f'No se puede aprobar la clase {n}: todavía no se ha generado su revisión.')
        E = leer_json(estado)
        if E['huella'] != huella_fuentes(n):
            sys.exit(f'La clase {n} cambió después de la última revisión. Ejecute «revision {n}» para que el docente vea la versión actual.')
        ruta = ruta_revision(n, 'docx')
        if os.path.exists(ruta):
            leido = leer_word(ruta)
            if any(leido.get(s, (None,))[0] != p for s, p in E['guion'].items()):
                sys.exit(f'El Word de la clase {n} tiene cambios sin aplicar. Ejecute «leer-guion {n}», aplíquelos y repita «revision {n}».')
        with open(os.path.join(carpeta(n), 'APROBADO.json'), 'w', encoding='utf-8') as f:
            json.dump({'fecha': time.strftime('%Y-%m-%d %H:%M'), 'huella': E['huella']}, f)
        print(f'Clase {n} aprobada.')


def final(ns, paquete):
    for n in ns:   # se comprueban todas antes de gastar tiempo en la voz
        a = os.path.join(carpeta(n), 'APROBADO.json')
        if not os.path.exists(a):
            sys.exit(f'La clase {n} no está aprobada. Genere la revisión, espere el visto bueno del docente y ejecute «aprobar {n}».')
        if leer_json(a)['huella'] != huella_fuentes(n):
            sys.exit(f'La clase {n} cambió después de aprobarse. Genere de nuevo la revisión y pida aprobación.')
    bien = True
    for n in ns:
        T, cdir, pagina = generar(n, voz=True)
        bien &= revisar_calidad(n, cdir, pagina)
        if paquete:
            ent = os.path.join(CURSO_DIR, 'salida', 'entrega'); os.makedirs(ent, exist_ok=True)
            exportar(T, cdir, pagina, os.path.join(ent, f'{C["unidad"]}{n}_diapositivas.pptx'), os.path.join(ent, f'{C["unidad"]}{n}_guion.docx'))
    indice()
    if not bien:
        sys.exit('Hay errores de verificación (ver arriba): corríjalos antes de entregar.')


def indice():
    destino = os.path.join(CURSO_DIR, 'salida', 'clases_html'); os.makedirs(destino, exist_ok=True)
    items, total = [], 0
    for T in temas():
        n = T['num']
        listo = bool(T['archivo']) and os.path.exists(os.path.join(destino, T['archivo']))
        total += listo
        cuerpo = (f'<span class="num">{n}</span><span class="txt"><h3>{esc(etiqueta(T))} · {esc(T["titulo"])}</h3>'
                  f'<p>{esc(T["descripcion"]) if listo else "(en preparación)"}</p></span>')
        items.append(f'<li><a class="clase" href="{html.escape(T["archivo"])}" id="clase-{n}">{cuerpo}</a></li>' if listo
                     else f'<li><div class="clase" id="clase-{n}">{cuerpo}</div></li>')
    desc = C['descripcion_indice'] or 'Cada clase se narra sola con voz, subtítulos y un puntero que señala lo que se explica.'
    pag = (f'<title>{esc(C["curso"])} · Clases parlantes</title>\n' + CSS +
           f'<header class="cab"><div class="in"><span class="ceja">Universidad del Cauca · {esc(C["programa"])}</span>\n'
           f'<h1>{esc(C["curso"])} · Clases parlantes</h1>\n<p style="margin:0">{esc(desc)}</p></div></header>\n<main>\n'
           '<p class="uso">Abra una clase y pulse <b>▶</b> en la barra inferior; avanza sola y al terminar pasa a la siguiente. Elija <b>Manual</b> para ir a su ritmo. '
           'Barra espaciadora: pausa · flechas: cambiar de diapositiva · R: repetir · C: subtítulos. El botón <b>☰ Índice</b> vuelve a esta página.</p>\n'
           f'<ul class="lista">{"".join(items)}</ul>\n'
           f'<div class="pie"><span>{esc(C["facultad"])} · Docente: {esc(C["docente"])} · Periodo {esc(C["periodo"])}</span>\n'
           f'<span>{esc(C["nota_ia"])} {esc(C["docente"])}. Voz sintética Edge TTS.</span>\n'
           f'<span>© {C["anio"]} {esc(C["docente"])}, Universidad del Cauca. {esc(C["licencia"])}</span></div>\n</main>\n')
    ruta = os.path.join(destino, 'index.html')
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write('<!doctype html>\n<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">\n' + pag + '</html>\n')
    print(f'Índice: {ruta} ({total} clases)')


def main():
    global CURSO_DIR, C
    nav.consola_utf8()
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) < 2 or args[1] not in ('revision', 'leer-guion', 'aprobar', 'final', 'indice'):
        sys.exit(__doc__)
    CURSO_DIR = os.path.abspath(args[0])
    cj = os.path.join(CURSO_DIR, 'curso.json')
    if not os.path.exists(cj):
        sys.exit(f'Falta {cj} (copie nucleo/plantilla_curso/curso.json)')
    C = {**DEFECTO, **leer_json(cj)}
    faltan = [k for k in OBLIGATORIOS if not str(C.get(k, '')).strip()]
    if faltan:
        sys.exit('curso.json: faltan ' + ', '.join(faltan) + ' (si no se sabe, escriba [COMPLETAR: …])')
    modo, ns = args[1], [int(a) for a in args[2:]]
    if modo in ('leer-guion', 'aprobar') and not ns:
        sys.exit(f'Indique el número de clase: {modo} N')
    ns = ns or numeros()
    if not ns and modo != 'indice':
        sys.exit('No hay carpetas semanaN/ con guion.py')
    if modo == 'indice':
        indice()
    elif modo == 'revision':
        revision(ns, '--forzar' in sys.argv)
    elif modo == 'leer-guion':
        for n in ns:
            leer_guion(n)
    elif modo == 'aprobar':
        aprobar(ns)
    else:
        final(ns, '--paquete' in sys.argv)


if __name__ == '__main__':
    main()
