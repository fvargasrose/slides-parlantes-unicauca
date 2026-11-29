#!/usr/bin/env python3
"""Exporta una clase parlante a PowerPoint para revisión manual:
una diapositiva por imagen (captura limpia 1920 × 1080) y el guion completo como notas del orador.

Uso:  python3 exportar_pptx.py <carpeta clase/> <clase.html> <salida.pptx> [--imagenes carpeta]
- <carpeta clase/> tiene proyecto.js (orden) y slides/<id>.html (guion en <aside>).
- <clase.html> es el HTML ya construido (se abre en Chrome sin ventana con #foto-<id>).
Requiere python-pptx y Chrome, Edge o Chromium.
"""
import html, os, re, shutil, sys
import navegador as nav

from pptx import Presentation
from pptx.util import Emu


def guion(src):
    m = re.search(r'<aside>([\s\S]*?)</aside>', src)
    t = m.group(1) if m else ''
    t = re.sub(r'<[^>]+>', ' ', t)
    t = html.unescape(t).replace(' ', ' ')
    pars = [re.sub(r'[ \t]+', ' ', p).strip() for p in re.split(r'\n\s*\n', t)]
    return '\n\n'.join(p for p in pars if p)


def titulo(src, sid):
    m = re.search(r'<h2[^>]*>([\s\S]*?)</h2>', src) or re.search(r'<h1[^>]*>([\s\S]*?)</h1>', src)
    return html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else sid


def main():
    nav.consola_utf8()
    args = sys.argv[1:]
    guardar = None
    if '--imagenes' in args:
        k = args.index('--imagenes'); guardar = args[k + 1]; del args[k:k + 2]
    if len(args) != 3:
        sys.exit(__doc__)
    cdir, page, out = args
    pj = open(os.path.join(cdir, 'proyecto.js'), encoding='utf-8').read()
    orden = re.findall(r'"([^"]+)"', re.search(r'orden:\s*\[(.*?)\]', pj, re.S).group(1))
    url = nav.uri(page)
    prs = Presentation()
    prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)   # 16:9
    blank = prs.slide_layouts[6]
    with nav.temporal() as tmp:
        for i, sid in enumerate(orden, 1):
            png = os.path.join(tmp, f'{i:02d}.png')
            nav.ejecutar(f'{url}#foto-{sid}', ['--hide-scrollbars', '--window-size=1920,1080', '--virtual-time-budget=3500', f'--screenshot={png}'],
                         os.path.join(tmp, 'perfil'))
            if not os.path.exists(png):
                sys.exit(f'No se pudo capturar {sid}')
            if guardar:
                os.makedirs(guardar, exist_ok=True)
                shutil.copy(png, os.path.join(guardar, sid + '.png'))
            src = open(os.path.join(cdir, 'slides', sid + '.html'), encoding='utf-8').read()
            sl = prs.slides.add_slide(blank)
            sl.shapes.add_picture(png, 0, 0, width=prs.slide_width, height=prs.slide_height)
            sl.notes_slide.notes_text_frame.text = f'[{i}. {titulo(src, sid)} · id: {sid}]\n\n{guion(src)}'
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    prs.save(out)
    print(f'{out}: {len(orden)} diapositivas con el guion en las notas')


main()
