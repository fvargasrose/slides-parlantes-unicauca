#!/usr/bin/env python3
"""Revisa que el equipo tenga lo necesario. Uso: python nucleo/herramientas/diagnostico.py [--voz]
--voz hace además una prueba corta de la voz sintética (necesita internet)."""
import asyncio, importlib, os, shutil, subprocess, sys, tempfile
import navegador as nav


def main():
    nav.consola_utf8()
    falta = []
    def linea(ok, texto, arreglo=''):
        print(('  OK     ' if ok else '  FALTA  ') + texto + ('' if ok or not arreglo else f'  →  {arreglo}'))
        if not ok:
            falta.append(texto)
    print('Requisitos del paquete de slides parlantes\n')
    linea(sys.version_info >= (3, 9), f'Python {sys.version.split()[0]} (se necesita 3.9 o posterior)', 'https://www.python.org/downloads/')
    sinmod = [paq for mod, paq in [('matplotlib', 'matplotlib'), ('numpy', 'numpy'), ('pandas', 'pandas'), ('PIL', 'pillow'), ('docx', 'python-docx'),
                                    ('pptx', 'python-pptx'), ('openpyxl', 'openpyxl'), ('pypdf', 'pypdf'), ('edge_tts', 'edge-tts')]
              if not importable(mod)]
    linea(not sinmod, 'Paquetes de Python' + (f' (faltan: {", ".join(sinmod)})' if sinmod else ''), f'"{sys.executable}" -m pip install -r requirements.txt')
    node = shutil.which('node')
    ver = subprocess.run([node, '--version'], capture_output=True, text=True).stdout.strip() if node else ''
    linea(bool(node), f'Node.js {ver}', 'instale la versión LTS desde https://nodejs.org')
    ch = nav.buscar()
    linea(bool(ch), f'Navegador sin ventana: {ch or "Chrome, Edge o Chromium"}', 'instale Chrome o Edge, o defina CHROME_PATH')
    print(f'  {"OK    " if shutil.which("pdftotext") else "Aviso "} pdftotext ' + ('disponible' if shutil.which('pdftotext') else '(opcional; sin él los PDF se leen con pypdf)'))
    if '--voz' in sys.argv and 'edge-tts' not in sinmod:
        import edge_tts
        async def probar(dest):
            await asyncio.wait_for(edge_tts.Communicate('Prueba de voz.', 'es-CO-SalomeNeural').save(dest), 40)
        try:
            with tempfile.TemporaryDirectory() as t:
                d = os.path.join(t, 'a.mp3'); asyncio.run(probar(d))
                linea(os.path.getsize(d) > 0, 'Voz sintética (Edge TTS)')
        except Exception as e:
            linea(False, f'Voz sintética (Edge TTS): {e}', 'revise internet o el cortafuegos; actualice con pip install -U edge-tts')
    print('\nTodo listo.' if not falta else f'\n{len(falta)} requisito(s) por instalar.')
    sys.exit(1 if falta else 0)


def importable(m):
    try:
        importlib.import_module(m); return True
    except Exception:
        return False


main()
