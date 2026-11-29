#!/usr/bin/env python3
"""Reúne las clases finales en <curso>/salida/despliegue/ y avisa de problemas antes de publicar. NO publica nada.
Uso: python nucleo/herramientas/preparar_despliegue.py proyectos/<curso>"""
import glob, os, re, shutil, sys
import navegador as nav


def main():
    nav.consola_utf8()
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    curso = os.path.abspath(sys.argv[1])
    origen = os.path.join(curso, 'salida', 'clases_html'); destino = os.path.join(curso, 'salida', 'despliegue')
    paginas = sorted(glob.glob(os.path.join(origen, '*.html')))
    if not os.path.exists(os.path.join(origen, 'index.html')):
        sys.exit('No hay index.html en salida/clases_html: genere primero las clases con «final».')
    os.makedirs(destino, exist_ok=True)
    for f in glob.glob(os.path.join(destino, '*.html')):
        os.remove(f)
    total, avisos = 0, []
    for p in paginas:
        shutil.copy(p, destino)
        peso = os.path.getsize(p); total += peso
        if peso > 25 * 1024 * 1024:
            avisos.append(f'{os.path.basename(p)} pesa {peso / 1048576:.1f} MB y supera los 25 MB por archivo de Cloudflare Pages: divida la clase.')
        with open(p, encoding='utf-8') as f:
            n = len(set(re.findall(r'\[COMPLETAR[^\]"\\<]*\]', f.read())))
        if n:
            avisos.append(f'{os.path.basename(p)} muestra {n} marcador(es) [COMPLETAR].')
    print(f'{len(paginas)} páginas, {total / 1048576:.1f} MB en {destino}')
    for a in avisos:
        print('AVISO: ' + a)
    print('Opciones para publicar: nucleo/DESPLIEGUE.md. Publicar requiere el permiso del docente.')


main()
