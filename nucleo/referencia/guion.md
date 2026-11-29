# Escribir el guion tipo video y anclar las marcas

## Del documento al guion narrado

El material de partida (un capítulo, unos apuntes, un artículo, unas diapositivas llenas de texto) **no se lee en voz alta**. Se reescribe como la narración de un video explicativo en el que la imagen hace la mitad del trabajo.

1. **Extraiga las ideas, no las frases.** Por cada sección del material, escriba en una línea qué debe entender el estudiante. Esa línea es el título que afirma de la diapositiva.
2. **Decida qué se ve.** Pregúntese qué visual explica esa idea mejor que el texto:
   - proceso, secuencia, flujo de información, arquitectura, causa → efecto → **diagrama de bloques** (matplotlib, ejes 0–100 × 0–40);
   - datos, tendencias, efecto de un parámetro, comparación → **gráfica** (matplotlib, con los datos del material o una simulación verificada);
   - equipo físico, montaje, pantalla → **foto** con etiquetas;
   - definiciones o tres conceptos paralelos → **tarjetas** o diagrama HTML.
3. **En la lámina, solo lo significativo**: el título que afirma, 2–4 frases cortas (≤ 40 palabras en total) y la figura. Definiciones largas, ejemplos, historia, matices y advertencias van al guion.
4. **El guion recorre la figura.** Estructura de cada diapositiva:
   qué estamos viendo → recorrido de la figura con el puntero → por qué ocurre → ejemplo numérico o caso → pregunta o puente a la siguiente.
5. **Escriba para el oído**: frases de menos de 25 palabras, una idea por frase, voz activa, segunda persona del plural ("miren", "fíjense", "ahora acerquémonos"). Sin paréntesis largos, sin viñetas, sin "como se ve en la figura 3.2".
6. **Defina cada término técnico la primera vez que suena** (condiciones §2.3), con palabras simples.
7. **Conserve la exactitud**: números, unidades y nombres del material; si simplifica, que siga siendo cierto. Cada valor que diga el guion debe coincidir con la figura.

Ejemplo. Texto del material: *"El modo integral, al acumular el error en el tiempo, garantiza la eliminación del error en estado estacionario ante perturbaciones de carga tipo escalón, a costa de reducir el margen de fase del lazo."*
- Lámina: título "El PI regresa exactamente al SP"; frases "El integral cambia mientras haya error." / "En equilibrio no cambia: E = 0."; gráfica P vs PI ante un disturbio.
- Guion: "En t = 15 aumentamos el caudal. Los dos lazos caen. El P se recupera solo en parte. El PI vuelve al SP. ¿Por qué? El integral cambia mientras exista error. Si el lazo está quieto, el integral también lo está, y eso solo es posible con error cero."

## Formato
- Va en `<aside>` al final de la `<section>`. Párrafos separados por línea en blanco.
- 100–200 palabras por diapositiva de contenido (≈ 1–1,5 min); portadas y cierre, 30–80.
- **Nombre lo que se ve**: "la curva roja", "el panel de abajo", "en t = 15 minutos", "la caja azul", "la segunda tarjeta". Esas frases son las anclas del puntero.
- Escriba los números como se leen: "0,6 minutos", "75 °C", "Kc = 4". Las siglas se resuelven en `pronunciacion.json`, no en el texto (el texto también es el subtítulo).
- Una pregunta a la clase cada 3–4 diapositivas, seguida de una pausa natural ("Piénsenlo un momento.") y de la respuesta.
- Portada 1: bienvenida institucional y cómo usar el reproductor. Cierre oficial: una despedida corta; no describa la imagen.

## Las anclas
- `['Con Kc = 5 (rojo)', la(...)]`: la frase debe copiarse **exacta** (mayúsculas, tildes, espacios) y ser la primera aparición después de la marca anterior.
- Ancle al comienzo de lo que se señala, no al final: la acción tarda ~0,5–4 s en completarse.
- Prefiera anclar al inicio de una oración; una frase partida por una marca suena con una pausa breve.
- Densidad: una marca cada 1–2 oraciones en diapositivas con figura; en diapositivas de texto, una por elemento que se lee.
- **Zoom con intención**: frases como "acerquémonos al primer pico" o "miren de cerca el panel de abajo" anuncian un `zo()`; después, "volvamos a la gráfica completa" con `UNZOOM`.

## Ritmo
- ~130 palabras por minuto a velocidad 1. 14 diapositivas × 140 palabras ≈ 15 min.
- En modo automático, entre diapositivas hay `pausaAutomatica` ms (1600 por defecto).

## Guion imprimible (si se pidió)
Genérelo desde los `<aside>` (mismo texto que la narración), con una sección por diapositiva y su duración estimada.
