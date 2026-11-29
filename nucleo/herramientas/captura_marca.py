#!/usr/bin/env python3
"""Captura una diapositiva con una marca activa (zoom, foco, láser, cursor), sin ventana.
Uso: python captura_marca.py presentacion.html <id-diapositiva> <mN> salida.png [espera_ms]
Mire la imagen: el puntero o el foco deben caer sobre lo que dice el guion."""
import os, sys
import navegador as nav


def main():
    nav.consola_utf8()
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    src, sid, marca, salida = sys.argv[1:5]
    espera = int(sys.argv[5]) if len(sys.argv) > 5 else 2500
    salida = os.path.abspath(salida)
    inj = ("<script>setTimeout(()=>{document.getElementById('start').hidden=true;"
           f"parlante.go(parlante.slides.findIndex(s=>s.id=='{sid}')).then(()=>parlante.marca('{sid}','{marca}'))}},300)</script></html>")
    with nav.temporal() as tmp:
        t = os.path.join(tmp, 't.html')
        with open(src, encoding='utf-8') as f:
            pagina = f.read().replace('</html>', inj)
        with open(t, 'w', encoding='utf-8') as f:
            f.write(pagina)
        nav.ejecutar(nav.uri(t), ['--window-size=1600,1000', f'--virtual-time-budget={espera + 3000}', f'--screenshot={salida}'], os.path.join(tmp, 'p'))
    if os.path.exists(salida) and os.path.getsize(salida):
        print('Captura:', salida)
    else:
        sys.exit('No se generó la captura')


main()
