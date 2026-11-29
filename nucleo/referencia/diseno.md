# Diseño de diapositivas · Universidad del Cauca

Cada diapositiva es un archivo con **una** `<section id="..." data-fondo="...">` sobre un lienzo de 1920×1080. El motor le da `position:absolute`, quita márgenes y oculta el `<aside>`. Se escribe con estilos en línea, en px, con `display:flex/grid` y `gap`.

## Fondos oficiales (`nucleo/unicauca/fondos/`)

Son las imágenes de 1920×1080 de la plantilla `PeMV_…_UNICAUCA_V4_2026_2.pptx`, **sin modificar**. El constructor las incrusta una sola vez. No se pone nada encima del logo ni de su área de protección, ni sobre la franja de colores.

| `data-fondo` | Uso | Zonas ocupadas (no escribir encima) | Zona libre |
|---|---|---|---|
| `portada_acreditacion` | portada 1: escudo + "Acreditada en Alta Calidad, Resolución 6218 de junio de 2019" | toda | ninguna: solo narración |
| `portada_curso` | portada 2: escudo + línea vertical | escudo x 200–560; línea x ≈ 660, y 320–740; franja y > 1010 | x 740–1800, y 280–980 |
| `contenido_rojo` (recomendado) · `contenido_cian` · `_verde` · `_naranja` · `_morado` · `_ambar` | contenido | barra x 0–75, y 34–256; logo x 1784–1875, y 53–193 (protección hasta x 1720, y 260) | padding `60px 200px 110px 128px` |
| `contenido_franja` | contenido con franja inferior de colores | logo como arriba; franja y > 1010 | padding inferior ≥ 140 px |
| `cierre` | cierre oficial "UNICAUCA #PatrimonioDeTodos" | toda | ninguna: solo una despedida corta |

Las portadas y el cierre llevan un `<h1 data-aux style="position:absolute;left:-4000px;font-size:24px">Universidad del Cauca</h1>` invisible: da el título a la barra del reproductor sin tocar la imagen.

## Sistema visual

| Rol | Valor |
|---|---|
| Tipografía | **Open Sans** en todo (`font-family:'Open Sans', Arial, sans-serif`). Ecuaciones: `'IBM Plex Mono', monospace` |
| Títulos (h2) | 60 px, 700, `#001282` (azul Unicauca). Mínimo 56 px (28 pt) |
| Cuerpo | 36 px, interlineado 1.3, `#222222`. **Mínimo 36 px** (18 pt en proyección 16:9) |
| Ceja (eyebrow) | 26 px, 700, mayúsculas, `letter-spacing:3px`, `#AD0000` (rojo Unicauca), `data-aux` |
| Pie | 24 px, `#555555`, `data-aux`: `Curso · Tema · n` |
| Crédito de figura | `<figcaption data-aux>` 24 px `#555555`: `Elaboración propia.` o `Fuente: autor, licencia.` |
| Cajas | fondo `#F2F2F2`, borde izquierdo o superior de 8–10 px en un color de la paleta |
| Paleta | institucionales `#001282` `#AD0000`; complementarios `#002A9E` `#0051C6` `#E52724` `#4C19AF` `#04B2B5` `#16A8E1` `#EC6C1F` `#F8AE15` `#249337` `#8CBD22`; neutros (blanco, negro, grises) |

`data-aux` marca texto auxiliar (ceja, pie, créditos, referencias): queda exento del tamaño mínimo y del conteo de palabras en `verificar_unicauca.py`. **No lo use para esconder texto de contenido pequeño.**

Reglas: una idea por diapositiva; título que afirma la idea ("El PI regresa exactamente al SP"), no un rótulo ("Control PI"); máximo 40 palabras visibles y unas 6 líneas; lo demás va en el guion. No transmita información solo con color: nombre la curva ("Kc = 5") además de colorearla. El ámbar `#F8AE15` lo usa el foco del puntero: evítelo como fondo de cajas.

## Plantillas (ver `nucleo/plantilla/slides/` y `ejemplos/ejemplo_PID/clase/slides/`)

**Figura o diagrama** (la más usada; sus selectores coinciden con `COL`):
```html
<section id="ID" data-fondo="contenido_rojo" style="font-family:'Open Sans', Arial, sans-serif;color:#222222;padding:60px 200px 110px 128px;display:flex;flex-direction:column;gap:26px">
<p data-aux style="font-size:26px;letter-spacing:3px;text-transform:uppercase;color:#AD0000;font-weight:700">Bloque</p>
<h2 style="font-size:60px;font-weight:700;line-height:1.1;color:#001282">Título que afirma</h2>
<div style="display:flex;gap:48px;align-items:center;flex:1;min-height:0">
  <div style="width:560px;display:flex;flex-direction:column;gap:26px">
    <p style="font-size:36px;line-height:1.3">Idea <b>clave</b>.</p> …
  </div>
  <figure style="display:flex;flex-direction:column;gap:10px">
    <img src="fig:NOMBRE" alt="descripción completa de la figura" style="width:984px;height:553px;object-fit:contain;background:#FFFFFF;border:1px solid #DDDDDD;border-radius:12px">
    <figcaption data-aux style="font-size:24px;color:#555555">Elaboración propia.</figcaption>
  </figure>
</div>
<p data-aux style="position:absolute;left:128px;bottom:40px;width:1500px;font-size:24px;color:#555555">Curso · Tema · n</p>
<aside>guion</aside>
</section>
```
Alto de imagen con ancho 984: 553 (6.4×3.6), 615 (6.4×4, dos paneles), 400 (6.4×2.6, diagrama). Foto 4:3: 928×696 `object-fit:contain`.

**Ecuación** (dentro de la columna; ≥ 36 px, parta en dos líneas si no cabe en 560 px):
`<div style="background:#F2F2F2;border-left:8px solid #001282;border-radius:8px;padding:16px 22px"><p style="font-family:'IBM Plex Mono', monospace;font-size:36px;line-height:1.3">EC = Kc·E + b</p></div>`

**Tarjeta con valor** (comparaciones dentro de la columna): `<div style="background:#F2F2F2;border-left:10px solid #0051C6;border-radius:10px;padding:14px 22px;display:flex;flex-direction:column;gap:2px"><p style="font-family:'IBM Plex Mono', monospace;font-size:36px;font-weight:600">Kc = 1</p><p style="font-size:36px;line-height:1.3">Lenta y suave</p></div>`

**Diagrama de bloques en HTML** (síntesis, secuencias cortas): fila `display:flex;align-items:stretch` con cajas `width:420px;background:#F2F2F2;border-top:10px solid <color>;border-radius:12px;padding:30px` y entre ellas `<x-connector style="width:70px;color:#001282;border-width:4px"></x-connector>`. Para diagramas con más de 4 bloques, ramas o realimentación, use matplotlib (señalable con coordenadas).

**Portada 2** (`portada_curso`): bloque `position:absolute;left:740px;top:290px;width:1060px`, texto blanco: Facultad (36 px, 700) · título h1 (104–108 px, 700) · curso y unidad (44 px, 300) · docente(s) (36 px) · periodo (36 px, 600). Encabezado de marca de dos niveles: Universidad (el escudo del fondo) + Facultad. El departamento, el curso y el docente van en el cuerpo, no como marca.

**Referencias y créditos** (antes del cierre oficial): `<ol data-aux>` 28 px con las referencias en IEEE o APA; bloque `data-aux` con `© año Docente, Universidad del Cauca. Licencia`, crédito de figuras y nota de IA si el docente la quiere.

**Prohibido**: logos de grupos, dependencias o gobierno; "Vigilada Mineducación"; redibujar o insertar el escudo encima de un fondo que ya lo trae; texto sobre el logo o la franja; fuentes distintas de Open Sans (salvo ecuaciones); colores fuera de la paleta.
