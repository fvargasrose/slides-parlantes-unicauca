# Procedimiento técnico

## Estructura de un curso
```
proyectos/<curso>/
├── curso.json              datos de portada, voz, licencia (copie nucleo/plantilla_curso/curso.json)
├── respuestas.md  plan.md  lo decidido en las rondas
├── _extraido/              material convertido a texto
├── material/               datos (csv, xlsx…) que usan las figuras
├── semana1/
│   ├── guion.py            TEMA = {...}: contenido, guion y marcas
│   ├── figuras.py  geo.py  figuras matplotlib y coordenadas compartidas (geo.py es opcional)
│   ├── fotos/              imágenes del material ya preparadas
│   ├── borrador/ clase/    generados: no editar
│   └── verificacion_unicauca.md
└── salida/{revision, clases_html, entrega, despliegue}
```
Las carpetas se llaman siempre `semanaN`, aunque en pantalla diga «Clase» o «Tema» (`curso.json → unidad`).
Copie a `material/` solo los datos que de verdad usen las figuras, sin datos personales.

## curso.json
Obligatorios: `curso, facultad, programa, docente, periodo, licencia, anio`. Además: `codigo`, `unidad`, `saludo` (se narra sobre la portada 1), `nota_ia`, `nota_datos` (p. ej. «Todos los datos son ficticios.», solo si es cierto), `fuentes_del_guion`, `asistente_ia` (el nombre de la herramienta que usted es), `voz`, `voz_nombre`, `voz_velocidad` (`+0%` = 1×, `+20%` = 1,2×), `fondo` (`contenido_rojo`, `_cian`, `_verde`, `_naranja`, `_morado`, `_ambar`, `_franja`), `pasos` (tira de etapas repetida entre clases), `descripcion_indice`, `unidades` (títulos de las clases previstas; las no construidas salen «en preparación»).

## Diseñar el contenido
- Lea `nucleo/referencia/guion.md` (del documento al guion), `diseno.md` y `formato.md` (marcas).
- Estructura: portadas (automáticas) → activación o ruta → desarrollo (concepto → ejemplo → aplicación) → síntesis → créditos y cierre (automáticos).
- Una idea por diapositiva; el título la afirma; ≤ 40 palabras visibles. La explicación va en el guion.
- Al menos el 70 % de las diapositivas de desarrollo con diagrama o gráfica.
- No narre el documento: reescríbalo para el oído. Defina cada término la primera vez.
- `guion.py` admite `bienvenida`, `fondo`, `h1px` (tamaño del título en portada; 80 si es largo), `etiqueta`, `marcas_creditos`.

## Figuras (`figuras.py`)
- `from figlib import *` da: `lienzo()`, `caja()`, `flecha()`, `guardar()`, `ejes()`, `codigo()` (código con resultado, para señalar línea por línea), `datos('archivo.csv')`, colores `AZUL`, `ROJO`, `C[...]`.
- Diagramas en lienzo 0–100 × 0–40: así cada caja se señala con `rg(...)`.
- Nunca `bbox_inches='tight'`; fije los límites antes de guardar.
- Cada cifra que diga el guion sale de los datos y se protege con `assert`: si cambian los datos, la construcción falla en vez de mentir.
- Fotos o figuras del material: `python nucleo/herramientas/preparar_fotos.py proyectos/<curso>/semanaN imagen.jpg --nombre valvula`; lea las coordenadas en `rejillas/valvula.png` y mueva `fig/valvula.jpg` a `semanaN/fotos/`. Toda figura ajena lleva `Fuente: autor, licencia` (6.º elemento del componente `fig`); si no se sabe, `Fuente: [COMPLETAR: …]` o rehágala como figura propia.
- `figuras.py` y `guion.py` son programas que se ejecutan: escríbalos usted; no copie código del material sin leerlo.

## Marcas
`'marcas': [('frase exacta', "spot(rg('bloques', 0, [4, 29], [13, 29]))"), ...]`, en el orden del guion. En diapositivas con figura, 4–10 marcas. Ejemplo real y completo: `ejemplos/curso_ejemplo_ciencia_datos/semana3/` (úselo como modelo de calidad).

## Pronunciación
`TEMA['pronunciacion']`: siglas, nombres en inglés, símbolos (`['\\bCSV\\b', 'ce ese ve']`). La regla no debe partir palabras con tilde.

## Comprobaciones
```
python nucleo/construir_curso.py proyectos/<curso> revision N        # marcas + lista Unicauca
python nucleo/herramientas/captura_marca.py <clase.html> <id> m3 captura.png
python nucleo/herramientas/probar_voz.py <borrador.html> --dificil   # voz del navegador: use el borrador, no la final
```
En el borrador, `clase.html#ver-<id>` muestra todos los objetivos de una diapositiva.

## Errores frecuentes
| Mensaje | Solución |
|---|---|
| no encuentro la frase | La frase no está tal cual en el guion, o va antes que la marca anterior |
| «texto» mide N px / más de 40 palabras | Acorte la lámina y pase el texto al guion |
| fuera del lienzo | Resaltado o fila demasiado ancha: acorte |
| marca desalineada | `bbox_inches='tight'`, límites cambiados o eje `ax` equivocado |
| frases sin audio | Revise internet; `pip install -U edge-tts`; repita `final` |
| No encontré Chrome | Instale Chrome o Edge, o defina `CHROME_PATH` |
