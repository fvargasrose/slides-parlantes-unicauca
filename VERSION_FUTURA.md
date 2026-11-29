# Pendientes para una versión futura

Anotado el 29-11-2026. **No está implementado como se describe aquí; se hará en otra versión.**

## 1. Evaluar las imágenes del docente y señalar sobre ellas
Que el sistema:
- evalúe cada imagen que el docente coloque en `documentacion/` (qué muestra, si sirve para alguna clase, calidad y legibilidad, fuente y licencia);
- decida si hace falta usar el puntero para dar indicaciones sobre la imagen y, si es así, marque las partes mientras la voz las explica.

Punto de partida: ya existen `preparar_fotos.py` (rejilla de coordenadas), las marcas sobre fotos (`foto()`, `zona()`, `trazo()`, `et()`) y `marcador.html`. Falta que la evaluación sea un paso obligatorio y sistemático del agente, que se muestre al docente (en las rondas y en el plan) y que se pruebe con material real y con asistentes capaces de ver imágenes.

## 2. Código que se va colocando y explicando línea por línea
Cuando el material tenga código, que la clase **vaya colocando** las líneas en pantalla y explique cada una a medida que aparece.

Punto de partida: ya existe `codigo()` en `figlib.py`, que muestra el código completo con su resultado y permite enfocar línea por línea. Falta la aparición progresiva de las líneas, el manejo de programas largos (partirlos en varias diapositivas), el resaltado de sintaxis y que las salidas se obtengan ejecutando el código de forma segura, con permiso del docente.
