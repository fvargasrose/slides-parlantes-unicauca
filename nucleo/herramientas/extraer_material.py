#!/usr/bin/env python3
"""Extrae todo el material de una carpeta proyecto_<nombre>/ para planear la clase.

Uso:  python3 extraer_material.py <proyecto_nombre> [--salida _extraido]

Recorre la carpeta (sin entrar en clase/, _extraido/ ni carpetas ocultas) y, por cada archivo:
  .pdf            texto por página (pdftotext -layout) e imágenes incrustadas (pdfimages -png)
  .docx           párrafos con su estilo (títulos como #), tablas e imágenes de word/media
  .pptx           texto de cada diapositiva, notas del orador e imágenes de ppt/media
  .md .txt .tex   copia del texto
  .csv .xlsx      primeras filas (para ver qué datos hay)
  imágenes        se listan (para preparar_fotos.py o para usarlas como figura)
Deja <proyecto>/_extraido/<archivo>.md, las imágenes en _extraido/img/<archivo>/ y un INDICE.md
con páginas, palabras e imágenes de cada fuente. Los PDF escaneados (sin texto) quedan señalados.
"""
import os, re, shutil, subprocess, sys, zipfile

IGNORAR = {'clase', '_extraido', 'fondos', 'node_modules', 'salida', '__pycache__'}
IMG = ('.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg', '.bmp', '.tif', '.tiff')


def slug(s):
    return re.sub(r'[^\w.-]+', '_', s, flags=re.U).strip('_')[:80]


def palabras(t):
    return len(re.findall(r'\w+', t, flags=re.U))


def media_zip(path, prefijo, destino):
    n = 0
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if name.startswith(prefijo) and name.lower().endswith(IMG):
                os.makedirs(destino, exist_ok=True)
                with z.open(name) as src, open(os.path.join(destino, os.path.basename(name)), 'wb') as dst:
                    shutil.copyfileobj(src, dst)
                n += 1
    return n


def pdf_pypdf(path, img_dir):
    """Respaldo cuando no hay poppler (Windows, Mac): texto e imágenes con pypdf."""
    from pypdf import PdfReader
    r = PdfReader(path)
    paginas, k = [], 0
    for pg in r.pages:
        paginas.append(pg.extract_text() or '')
        try:
            for im in pg.images:
                os.makedirs(img_dir, exist_ok=True)
                k += 1
                with open(os.path.join(img_dir, f'img-{k:03d}{os.path.splitext(im.name)[1] or ".png"}'), 'wb') as o:
                    o.write(im.data)
        except Exception as e:
            print(f'  aviso: no pude extraer una imagen de {os.path.basename(path)}: {e}', file=sys.stderr)
    return paginas, k


def pdf(path, img_dir):
    n_img_pypdf = None
    if shutil.which('pdftotext'):
        out = subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True).stdout.decode('utf-8', 'replace')
        paginas = out.split('\f')
    else:
        paginas, n_img_pypdf = pdf_pypdf(path, img_dir)
    md = []
    for i, p in enumerate(paginas, 1):
        if p.strip():
            md.append(f'\n## Página {i}\n\n{p.rstrip()}\n')
    n_img = n_img_pypdf or 0
    if n_img_pypdf is None and shutil.which('pdfimages'):
        os.makedirs(img_dir, exist_ok=True)
        subprocess.run(['pdfimages', '-png', path, os.path.join(img_dir, 'img')], capture_output=True)
        n_img = len(os.listdir(img_dir))
        if not n_img:
            os.rmdir(img_dir)
    texto = '\n'.join(md)
    nota = ''
    if palabras(texto) < 30 * max(1, len(paginas) - 1):
        nota = '⚠ Poco texto por página: puede ser un PDF escaneado. Revise las imágenes o pida al usuario una versión con texto.'
    return texto, len([p for p in paginas if p.strip()]), n_img, nota


def docx(path, img_dir):
    import docx as dx
    d = dx.Document(path)
    md = []
    for par in d.paragraphs:
        t = par.text.strip()
        if not t:
            continue
        est = (par.style.name or '').lower()
        m = re.search(r'(heading|título|titulo)\s*(\d)', est)
        md.append(('#' * (int(m.group(2)) + 1) + ' ' + t) if m else t)
    for k, tab in enumerate(d.tables, 1):
        md.append(f'\n**Tabla {k}**\n')
        for r in tab.rows:
            md.append('| ' + ' | '.join(c.text.strip().replace('\n', ' ') for c in r.cells) + ' |')
    return '\n\n'.join(md), None, media_zip(path, 'word/media/', img_dir), ''


def pptx(path, img_dir):
    from pptx import Presentation
    p = Presentation(path)
    md = []
    for i, s in enumerate(p.slides, 1):
        textos = []
        for sh in s.shapes:
            if sh.has_text_frame and sh.text_frame.text.strip():
                textos.append(sh.text_frame.text.strip())
            if getattr(sh, 'has_table', False) and sh.has_table:
                for r in sh.table.rows:
                    textos.append('| ' + ' | '.join(c.text.strip() for c in r.cells) + ' |')
        md.append(f'\n## Diapositiva {i}\n\n' + '\n\n'.join(textos))
        if s.has_notes_slide and s.notes_slide.notes_text_frame.text.strip():
            md.append('\n**Notas del orador:** ' + s.notes_slide.notes_text_frame.text.strip())
    return '\n'.join(md), len(p.slides), media_zip(path, 'ppt/media/', img_dir), ''


def tabla(path):
    if path.lower().endswith('.csv'):
        with open(path, encoding='utf8', errors='replace') as f:
            filas = [next(f, '') for _ in range(15)]
        return '```\n' + ''.join(filas) + '```', None, 0, 'Datos: úselos para graficar con matplotlib en figuras.py.'
    try:
        import openpyxl
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        md = []
        for ws in wb.worksheets:
            md.append(f'\n## Hoja {ws.title}\n')
            for k, r in enumerate(ws.iter_rows(values_only=True)):
                if k >= 15:
                    break
                md.append('| ' + ' | '.join('' if v is None else str(v) for v in r) + ' |')
        return '\n'.join(md), None, 0, 'Datos: úselos para graficar con matplotlib en figuras.py.'
    except Exception as e:
        return '', None, 0, f'No pude leer la hoja de cálculo: {e}'


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding='utf-8', errors='replace')
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    raiz = os.path.abspath(sys.argv[1])
    # --salida admite ruta absoluta, para extraer documentacion/<curso> dentro de proyectos/<curso>/
    sal = os.path.abspath(sys.argv[sys.argv.index('--salida') + 1]) if '--salida' in sys.argv else os.path.join(raiz, '_extraido')
    if not os.path.isdir(raiz):
        sys.exit(f'No existe la carpeta {raiz}')
    os.makedirs(sal, exist_ok=True)
    filas, imagenes_sueltas = [], []
    for d, dirs, files in os.walk(raiz):
        dirs[:] = sorted(x for x in dirs if x not in IGNORAR and not x.startswith('.'))
        for f in sorted(files):
            path = os.path.join(d, f)
            rel = os.path.relpath(path, raiz)
            ext = os.path.splitext(f)[1].lower()
            base = slug(os.path.splitext(rel)[0])
            img_dir = os.path.join(sal, 'img', base)
            try:
                if ext == '.pdf':
                    texto, pags, n_img, nota = pdf(path, img_dir)
                elif ext == '.docx':
                    texto, pags, n_img, nota = docx(path, img_dir)
                elif ext == '.pptx':
                    texto, pags, n_img, nota = pptx(path, img_dir)
                elif f in ('LEEME.md', '.gitkeep') and d == raiz:
                    continue
                elif ext in ('.md', '.txt', '.tex', '.rst', '.html', '.htm', '.json', '.ipynb', '.py'):
                    texto, pags, n_img, nota = open(path, encoding='utf8', errors='replace').read(), None, 0, ''
                elif ext in ('.csv', '.xlsx'):
                    texto, pags, n_img, nota = tabla(path)
                elif ext in IMG:
                    imagenes_sueltas.append(rel); continue
                elif ext in ('.doc', '.ppt', '.odt', '.odp', '.rtf'):
                    filas.append((rel, '—', '—', '—', 'Formato no leído: guárdelo como ' + ('.pptx' if ext in ('.ppt', '.odp') else '.docx') + ' y repita'))
                    continue
                else:
                    filas.append((rel, '—', '—', '—', 'NO LEÍDO: tipo de archivo no admitido'))
                    continue
            except Exception as e:
                filas.append((rel, '—', '—', '—', f'Error al leer: {e}')); continue
            with open(os.path.join(sal, base + '.md'), 'w', encoding='utf8') as o:
                o.write(f'# {rel}\n\n{texto}\n')
            filas.append((rel, pags or '—', palabras(texto), n_img, nota))
    with open(os.path.join(sal, 'INDICE.md'), 'w', encoding='utf8') as o:
        o.write(f'# Material extraído de {os.path.basename(raiz)}\n\n')
        o.write('| Fuente | Páginas/diapositivas | Palabras | Imágenes | Nota |\n|---|---|---|---|---|\n')
        for r in filas:
            o.write('| ' + ' | '.join(str(x) for x in r) + ' |\n')
        if imagenes_sueltas:
            o.write('\n## Imágenes sueltas\n\n' + '\n'.join(f'- {x}' for x in imagenes_sueltas) + '\n')
        total = sum(r[2] for r in filas if isinstance(r[2], int))
        o.write(f'\nTotal: {total} palabras ≈ {round(total / 130)} min si se narrara todo (la clase debe resumir, no leer).\n')
    print(open(os.path.join(sal, 'INDICE.md'), encoding='utf8').read())


if __name__ == '__main__':
    main()
