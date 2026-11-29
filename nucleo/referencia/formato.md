# Formato del proyecto, acciones y objetivos

> Con `construir_curso.py`, `proyecto.js` se genera solo: las marcas se escriben en `semanaN/guion.py` como `(frase, "acciones en texto")`. Las acciones y objetivos son los de esta página.

## proyecto.js (formato simple)

```js
const { CLEAR, NOSPOT, HIDE, UNZOOM, NOLABEL, COL, sp, spot, cu, la, zo, E, at, rg, pa, px, tr, fn, foto, zona, trazo, fpx, zpx, tpx, et } = global.parlante;
module.exports = {
  titulo: 'Nombre de la clase',
  descripcion: 'Una frase para la portada de inicio.',
  idioma: 'es-ES',                       // idioma de la voz
  vocesPreferidas: ['es-CO','es-MX','es-US','es-419','es-ES'],
  pausaAutomatica: 1600,                 // ms entre diapositivas en modo automático
  salida: '../Mi_clase_parlante.html',   // relativa a clase/: queda en la raíz de proyecto_<nombre>/
  salidaArtifact: 'artifact.html',       // opcional, solo si se va a publicar
  exigirFondo: true,                     // falla si una <section> no tiene data-fondo (plantilla oficial)
  orden: ['portada', 'lazo', ...],       // ids = slides/<id>.html
  marcas: { lazo: [ ['frase exacta', acción, acción], ... ] },
};
```

Cada `<section>` lleva `data-fondo="<nombre>"`: el constructor busca el fondo en `clase/fondos/` y luego en `nucleo/unicauca/fondos/`, y lo incrusta una vez como CSS (ver `diseno.md`).

El constructor inserta `[[mN]]` antes de cada frase ancla. Las frases se buscan **en orden**: cada una después de la anterior. Si no está, falla con el nombre de la diapositiva y la frase.

Formato completo (`slides:[{id,title,html,say,marks}]` + `figuras`): también lo acepta `construir.js`; úselo solo si las diapositivas vienen de otra fuente.

### Curvas desde datos guardados
Si las curvas salen de simulaciones o mediciones guardadas en `data.json` (como en `ejemplo/ejemplo_1_v2/clase/proyecto.js`):
```js
const D = require('./data.json');
const trD = (fig, ax, run, v, t0, t1, o) => tr(fig, ax, D[run].t, D[run][v], t0, t1, o);
// ['Con Kc = 5 (rojo)', la(trD('p_kc', 0, 'p5', 'pv', 0, 9))]
```

## Acciones

| Ayuda | Objeto | Efecto |
|---|---|---|
| `cu(obj)` | `{fx:'cursor'}` | Flecha que viaja al punto (o centro de la región/elemento) y hace clic. `{click:false}` sin clic |
| `la(obj)` | `{fx:'laser'}` | Punto rojo con estela; con trayectoria la recorre. `{dur:ms}` |
| `sp(selector)` / `spot(obj)` | `{fx:'spot'}` | Foco: marco amarillo y el resto oscurecido. Punto → círculo de radio `r`; región/elemento → rectángulo |
| `zo(obj)` | `{fx:'zoom'}` | Acerca la cámara. `{scale:2}` limita el aumento (máx. 2,4) |
| `et(texto, obj, {side})` | `{fx:'label'}` | Etiqueta: punto + línea guía + texto. Se acumulan (para nombrar partes) hasta `NOLABEL` o `CLEAR`. `side`: auto, right, left, up, down, up-right, up-left; `dist` px |
| `NOSPOT` `HIDE` `UNZOOM` `NOLABEL` | | Quita foco / puntero / zoom / etiquetas |
| `CLEAR` | | Quita todo |

Varias acciones en la misma marca se ejecutan a la vez. El foco y el puntero se mueven suavemente de un objetivo al siguiente; se apagan solos al cambiar de diapositiva.

## Objetivos

| Ayuda | Significa |
|---|---|
| `at(fig, ax, x, y, {r})` | Punto en unidades de la gráfica (eje `ax`: 0 = primero creado, normalmente arriba) |
| `rg(fig, ax, [x0,x1], [y0,y1])` | Región rectangular en unidades de la gráfica |
| `pa(fig, ax, [[x,y],...])` | Trayectoria |
| `tr(fig, ax, xs, ys, x0, x1, {clip:[ymin,ymax]})` | Trayectoria desde datos (arreglos) entre x0 y x1 |
| `fn(fig, ax, f, x0, x1, n)` | Trayectoria de una función y = f(x) |
| `foto(fig, u, v, {r})` | Punto en una **fotografía o imagen externa**: u, v en fracción de la imagen (0–1, origen arriba a la izquierda) |
| `zona(fig, [u0,u1], [v0,v1], {round})` | Región en la foto; `round:true` la convierte en elipse |
| `trazo(fig, [[u,v],...])` | Trayectoria en la foto (recorrido de un flujo, un cable, un contorno) |
| `fpx(fig, x, y)` / `zpx(fig, x0,y0,x1,y1)` / `tpx(fig, [[x,y],...])` | Lo mismo en píxeles de la imagen preparada en `fig/` |
| `E(selector)` | Elemento de la diapositiva (`:scope >` = hijos directos de la `<section>`) |
| `px(x, y)` | Punto en píxeles del lienzo 1920×1080 |

Opciones comunes: `pad` (margen en px del foco), `r` (radio del foco circular, px).

### Selectores útiles (plantillas de `diseno.md`)
- Columna de texto de la plantilla figura: `COL` → sus hijos: `COL + ' > p:nth-of-type(2)'`, `COL + ' > div'`.
- Tarjeta k de una cuadrícula: `':scope > div:nth-of-type(1) > div:nth-child(k)'`.
- Fila k de tabla (la 1 es el encabezado): `':scope > table tr:nth-child(k)'`.
- `nth-of-type` cuenta solo elementos del mismo tipo; `nth-child` cuenta todos. El pie de página también es un `<p>`.

## Fotografías e imágenes externas

1. Prepárelas: `python nucleo/herramientas/preparar_fotos.py proyectos/<curso>/semanaN foto.jpg --nombre valvula` y luego mueva `fig/valvula.jpg` a `semanaN/fotos/`
   aplica y elimina la rotación EXIF de la cámara (si no, la foto se vería girada respecto a sus coordenadas), reduce a 1800 px, comprime y deja `fig/valvula.jpg` y `rejillas/valvula.png`.
2. Ubique las coordenadas:
   - **El agente**: abra `rejillas/<nombre>.png` con Read (la imagen trae rejilla u/v cada 0,05 rotulada cada 0,1, y píxeles) y lea dónde está cada parte. Anote rangos (actuador u 0,34–0,66, v 0,09–0,31) antes de escribir marcas.
   - **El usuario**: `herramientas/marcador.html` en el navegador: abre la foto, clic = punto, arrastrar = región, trayectoria = clics + Enter; elige acción y frase; copia las líneas listas para `marcas`.
3. En la diapositiva: `<img src="fig:valvula">` con `object-fit:contain` (foto completa) o `cover` (llena la caja, recorta bordes). Las coordenadas siempre se refieren a la foto completa; `verificar.py` avisa si una marca cae en una parte recortada.
4. Compruebe con la vista de depuración (abajo) que cada marca cae sobre su parte.

Patrón típico para nombrar partes: `['Arriba está el actuador', spot(zona(...)), et('Actuador', foto(...))]`, una etiqueta por parte, y `CLEAR` al terminar la explicación.

## Sincronización

El motor divide el guion en frases (y las de más de ~190 caracteres en comas). Cada marca se ejecuta cuando la voz llega a su posición: con eventos de palabra si la voz los da, si no por tiempo estimado (se calibra con la velocidad real de la voz). Si la voz no arranca, reintenta la frase; si falla tres veces, esa frase va con subtítulos y la siguiente vuelve a intentar.

## Probar marcas

- **Vista de depuración**: abra `clase.html#ver-<id>`; dibuja todos los objetivos de esa diapositiva con su clave (`m3 label: Actuador`). Con Chrome sin ventana: `google-chrome --headless=new --window-size=1600,1000 --virtual-time-budget=5000 --screenshot=x.png "file:///ruta/clase.html#ver-foto"` y mire la captura.

- Todo el proyecto: `python nucleo/herramientas/verificar.py clase.html` (o abrir el HTML con `#verificar`).
- Una marca en vivo: consola del navegador → `parlante.marca('id','m3')` (las claves `mN` se numeran en orden por diapositiva).
- Captura con marcas activas, sin ventana: `python nucleo/herramientas/captura_marca.py clase.html <id> m3 x.png [espera_ms]`, o inyecte antes de `</html>`
  `<script>setTimeout(()=>{document.getElementById('start').hidden=true;parlante.go(parlante.slides.findIndex(s=>s.id=='ID')).then(()=>parlante.marca('ID','m3'))},300)</script>`
  y ejecute `google-chrome --headless=new --window-size=1600,1000 --virtual-time-budget=6000 --screenshot=x.png file:///ruta/prueba.html`.
- Abrir en una diapositiva: `clase.html#id`.
