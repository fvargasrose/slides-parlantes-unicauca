#!/usr/bin/env python3
"""Prepara fotografías e imágenes externas para una clase parlante.

Uso:  python3 preparar_fotos.py <proyecto> foto1.jpg [foto2.png ...] [--max 1800] [--calidad 85] [--nombre valvula]

Para cada imagen:
  1. Aplica la rotación EXIF de la cámara y la elimina (si no, la foto se vería girada
     respecto a sus coordenadas).
  2. La reduce a --max píxeles en el lado mayor y la guarda en <proyecto>/fig/<nombre>.jpg
     (o .png si tiene transparencia). El nombre se normaliza: minúsculas, sin tildes ni espacios.
  3. Crea <proyecto>/rejillas/<nombre>.png: la misma imagen con una rejilla numerada en
     fracciones (u horizontal, v vertical, 0–1) y en píxeles. Sirve para leer coordenadas
     mirando la imagen; no se incrusta en la clase.
Al final imprime el nombre, tamaño y peso de cada imagen preparada.
"""
import argparse, os, re, sys, unicodedata
from PIL import Image, ImageDraw, ImageFont, ImageOps

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('proyecto'); ap.add_argument('imagenes', nargs='+')
ap.add_argument('--max', type=int, default=1800); ap.add_argument('--calidad', type=int, default=85)
ap.add_argument('--nombre', help='nombre para la figura (solo con una imagen)')
A = ap.parse_args()

def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '_', s).strip('_') or 'foto'

def fuente(n):
    for f in ('DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 'Arial Bold.ttf', 'arialbd.ttf'):
        try: return ImageFont.truetype(f, n)
        except OSError: pass
    return ImageFont.load_default()

def rejilla(im, dst):
    g = im.convert('RGB'); W, H = g.size
    ov = Image.new('RGBA', g.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    fs = max(14, W // 70); F = fuente(fs); Fs = fuente(max(11, fs * 2 // 3))
    for k in range(1, 20):
        f = k / 20; major = k % 2 == 0
        col = (255, 43, 214, 210) if major else (255, 255, 255, 120); w = 2 if major else 1
        d.line([(f * W, 0), (f * W, H)], fill=col, width=w); d.line([(0, f * H), (W, f * H)], fill=col, width=w)
    for k in range(2, 20, 2):
        f = k / 20
        for txt, xy in ((f'u {f:.1f}', (f * W + 4, 4)), (f'v {f:.1f}', (4, f * H + 2))):
            bb = d.textbbox(xy, txt, font=F); d.rectangle(bb, fill=(0, 0, 0, 170)); d.text(xy, txt, font=F, fill=(255, 255, 255, 255))
        for txt, xy in ((f'{round(f * W)}px', (f * W + 4, H - fs - 8)), (f'{round(f * H)}px', (W - 7 * fs // 2, f * H + 2))):
            bb = d.textbbox(xy, txt, font=Fs); d.rectangle(bb, fill=(0, 0, 0, 150)); d.text(xy, txt, font=Fs, fill=(255, 230, 120, 255))
    Image.alpha_composite(g.convert('RGBA'), ov).convert('RGB').save(dst)

fig = os.path.join(A.proyecto, 'fig'); rej = os.path.join(A.proyecto, 'rejillas')
os.makedirs(fig, exist_ok=True); os.makedirs(rej, exist_ok=True)
if A.nombre and len(A.imagenes) > 1: sys.exit('--nombre solo sirve con una imagen')
for src in A.imagenes:
    im = Image.open(src)
    rot = im.getexif().get(0x0112, 1)
    im = ImageOps.exif_transpose(im)
    if max(im.size) > A.max:
        k = A.max / max(im.size); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    name = slug(A.nombre or os.path.splitext(os.path.basename(src))[0])
    alpha = im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info)
    if alpha:
        dst = os.path.join(fig, name + '.png'); im.save(dst, optimize=True)
    else:
        dst = os.path.join(fig, name + '.jpg'); im.convert('RGB').save(dst, quality=A.calidad, optimize=True, progressive=True)
    rejilla(im, os.path.join(rej, name + '.png'))
    print(f"{name}: {im.width}×{im.height} px, {os.path.getsize(dst) / 1024:.0f} KB → {os.path.relpath(dst, A.proyecto)}"
          + (f"  (rotación EXIF {rot} aplicada)" if rot > 1 else '') + f"   rejilla: rejillas/{name}.png")
