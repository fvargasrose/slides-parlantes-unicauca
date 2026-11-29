#!/usr/bin/env python3
"""Comprueba en un navegador sin ventana que cada marca del puntero encuentre su objetivo.
Uso: python verificar.py presentacion.html"""
import html, os, re, sys
import navegador as nav


def main():
    nav.consola_utf8()
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with nav.temporal() as tmp:
        dom = nav.ejecutar(nav.uri(sys.argv[1]) + '#verificar', ['--virtual-time-budget=40000', '--dump-dom'], os.path.join(tmp, 'p'))
    m = re.search(r'<pre id="verificacion">(.*?)</pre>', dom, re.S)
    if not m:
        print('SIN RESULTADO: la página no terminó la verificación (¿error de script?)'); sys.exit(1)
    lineas = html.unescape(m.group(1)).split('\n')
    mal = [l for l in lineas if not l.startswith('ok ')]
    print('\n'.join(lineas))
    print(f'\n{len(lineas) - len(mal)} diapositivas ok, {len(mal)} problemas')
    sys.exit(1 if mal else 0)


main()
