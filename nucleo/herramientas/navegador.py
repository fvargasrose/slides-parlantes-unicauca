"""Localiza Chrome, Edge o Chromium en Windows, Linux y Mac, y lo ejecuta sin ventana.
Si no lo encuentra, defina la variable de entorno CHROME_PATH con la ruta del ejecutable."""
import os, shutil, subprocess, sys, tempfile
from pathlib import Path


def consola_utf8():
    """La consola de Windows usa cp1252 y falla con «→» o «⚠»."""
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding='utf-8', errors='replace')
        except Exception:
            pass


def buscar():
    if os.environ.get('CHROME_PATH') and os.path.exists(os.environ['CHROME_PATH']):
        return os.environ['CHROME_PATH']
    for c in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'microsoft-edge', 'chrome', 'msedge'):
        r = shutil.which(c)
        if r:
            return r
    candidatos = []
    for var in ('PROGRAMFILES', 'PROGRAMFILES(X86)', 'LOCALAPPDATA'):
        base = os.environ.get(var)
        if base:
            candidatos += [os.path.join(base, r'Google\Chrome\Application\chrome.exe'),
                           os.path.join(base, r'Microsoft\Edge\Application\msedge.exe')]
    candidatos += ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
                   '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
                   '/Applications/Chromium.app/Contents/MacOS/Chromium']
    return next((c for c in candidatos if os.path.exists(c)), None)


def uri(ruta):
    return Path(ruta).resolve().as_uri()


def ejecutar(url, extra, perfil, timeout=150):
    ch = buscar()
    if not ch:
        sys.exit('No encontré Chrome, Edge ni Chromium. Instale uno o defina CHROME_PATH.')
    args = [ch, '--headless=new', '--disable-gpu', '--no-first-run', '--mute-audio', f'--user-data-dir={perfil}']
    if sys.platform.startswith('linux'):
        args.append('--no-sandbox')
    try:
        r = subprocess.run(args + list(extra) + [url], capture_output=True, timeout=timeout)
        return r.stdout.decode('utf-8', 'replace')
    except subprocess.TimeoutExpired:
        return ''


def temporal():
    # ignore_cleanup_errors: en Windows el navegador puede tardar en soltar el perfil
    if sys.version_info >= (3, 10):
        return tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
    return tempfile.TemporaryDirectory()
