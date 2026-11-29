#!/usr/bin/env python3
"""Genera la voz grabada de una clase parlante con Edge TTS (voces neurales de Microsoft).

Uso:  python3 voz_edge.py <carpeta clase/> [--hilos 4]
Lee  <clase>/audio/textos.json (lo escribe construir.js cuando proyecto.js tiene `vozGrabada`)
y crea, para cada frase que falte:
  <clase>/audio/<fnv>.mp3   el audio
  <clase>/audio/<fnv>.json  el tiempo de cada palabra [[inicio_s, fin_s, "palabra"], ...]
                            (lo usa el reproductor para resaltar en los subtítulos la palabra que suena)
Luego vuelva a ejecutar construir.js.
Requiere `pip install edge-tts` e internet (el servicio es de Microsoft; se le envía solo el guion).
"""
import asyncio, json, os, sys

try:
    import edge_tts
except ImportError:
    sys.exit('Falta edge-tts: pip install edge-tts')


async def una(sem, frase, voz, vel, dest):
    async with sem:
        err = 'audio vacío'
        for intento in range(4):
            try:
                audio, palabras = bytearray(), []
                com = edge_tts.Communicate(frase, voz, rate=vel, boundary='WordBoundary')
                async def leer():
                    async for ch in com.stream():
                        if ch['type'] == 'audio':
                            audio.extend(ch['data'])
                        elif ch['type'] == 'WordBoundary':
                            t0 = ch['offset'] / 1e7
                            palabras.append([round(t0, 3), round(t0 + ch['duration'] / 1e7, 3), ch['text']])
                await asyncio.wait_for(leer(), timeout=60)  # una conexión colgada no debe detener todo
                if audio:
                    with open(dest + '.part', 'wb') as f: f.write(audio)
                    os.replace(dest + '.part', dest)
                    with open(dest[:-4] + '.json', 'w', encoding='utf-8') as f: json.dump(palabras, f, ensure_ascii=False)
                    return True
            except Exception as e:  # red o límite del servicio: reintentar
                err = e
            await asyncio.sleep(1.5 * (intento + 1))
        print(f'  no se pudo: {frase[:60]}… ({err})', file=sys.stderr)
        return False


async def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding='utf-8', errors='replace')
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    clase = args[0]
    hilos = int(args[args.index('--hilos') + 1]) if '--hilos' in args else 4
    adir = os.path.join(clase, 'audio')
    T = json.load(open(os.path.join(adir, 'textos.json'), encoding='utf-8'))
    voz, vel = T['voz'], T.get('velocidad', '+0%')
    pend = {}
    for f in T['frases']:
        dest = os.path.join(adir, f['h'] + '.mp3')
        ok = os.path.exists(dest) and os.path.getsize(dest) > 0 and os.path.exists(dest[:-4] + '.json')
        if not ok:
            pend[f['h']] = (f['texto'], dest)
    print(f'{voz}: {len(T["frases"])} frases, faltan {len(pend)}')
    sem = asyncio.Semaphore(hilos)
    res = await asyncio.gather(*(una(sem, t, voz, vel, d) for t, d in pend.values()))
    print(f'generadas {sum(res)}, fallidas {len(res) - sum(res)}')
    sys.exit(1 if not all(res) else 0)


asyncio.run(main())
