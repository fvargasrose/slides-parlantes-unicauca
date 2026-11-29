// Ayudas para escribir marcas de puntero. En proyecto.js: const P = global.parlante;
// Una marca = [frase exacta del guion, ...acciones]. Cuando la voz llega a la frase, se ejecutan las acciones.

const CLEAR = { fx: 'clear' }, UNZOOM = { fx: 'unzoom' }, NOSPOT = { fx: 'nospot' }, HIDE = { fx: 'hide' };

// Selector de la columna de texto en la plantilla "figura" (fila = primer div de la sección; columna = su primer div)
const COL = ':scope > div:nth-of-type(1) > div';

// Acciones
const sp = (el, o) => ({ fx: 'spot', el, ...o });     // foco sobre un elemento de la diapositiva (selector CSS)
const spot = (t, o) => ({ fx: 'spot', ...t, ...o });  // foco sobre un objetivo de figura (punto con r, o región)
const cu = (t, o) => ({ fx: 'cursor', ...t, ...o });  // cursor animado con clic
const la = (t, o) => ({ fx: 'laser', ...t, ...o });   // láser con estela; con path recorre una curva
const zo = (t, o) => ({ fx: 'zoom', ...t, ...o });    // acercamiento de cámara

// Objetivos
const E = sel => ({ el: sel });                                   // elemento
const at = (fig, ax, x, y, o) => ({ fig, ax, x, y, ...o });       // punto en unidades de la gráfica
const rg = (fig, ax, x, y, o) => ({ fig, ax, x, y, ...o });       // región: x = [x0, x1], y = [y0, y1]
const pa = (fig, ax, path, o) => ({ fig, ax, path, ...o });       // trayectoria [[x, y], ...]
const px = (x, y, o) => ({ at: [x, y], ...o });                   // punto en píxeles del lienzo 1920×1080

// Fotografías e imágenes externas (no matplotlib)
//   u, v: fracción de la imagen, 0–1, desde la esquina superior izquierda (no dependen del tamaño)
//   píxeles: los de la imagen ya preparada en fig/ (los que muestra cualquier visor o marcador.html)
const foto = (fig, u, v, o) => ({ fig, u, v, ...o });                    // punto
const zona = (fig, u, v, o) => ({ fig, u, v, ...o });                    // región: u = [u0, u1], v = [v0, v1]
const trazo = (fig, uv, o) => ({ fig, uv, ...o });                       // trayectoria [[u, v], ...]
const fpx = (fig, x, y, o) => ({ fig, ipx: [x, y], ...o });              // punto en píxeles
const zpx = (fig, x0, y0, x1, y1, o) => ({ fig, irect: [x0, y0, x1, y1], ...o });  // región en píxeles
const tpx = (fig, pts, o) => ({ fig, ipath: pts, ...o });                // trayectoria en píxeles
// Etiqueta con punto y línea guía: et('Actuador', foto('valvula', .42, .18)). side: auto|right|left|up|down|up-right|up-left
const et = (text, t, o) => ({ fx: 'label', text, ...t, ...o });
const NOLABEL = { fx: 'nolabel' };

// Recorre una curva de datos entre x0 y x1 (máx. ~70 puntos)
function tr(fig, ax, xs, ys, x0, x1, o = {}) {
  let p = [];
  for (let i = 0; i < xs.length; i++) if (xs[i] >= x0 && xs[i] <= x1) {
    let y = ys[i]; if (o.clip) y = Math.max(o.clip[0], Math.min(o.clip[1], y));
    p.push([xs[i], y]);
  }
  const step = Math.max(1, Math.ceil(p.length / 70));
  p = p.filter((_, i) => i % step === 0 || i === p.length - 1);
  const { clip, ...rest } = o;
  return { fig, ax, path: p, ...rest };
}
// Recorre una función y = f(x)
const fn = (fig, ax, f, x0, x1, n = 60, o) => pa(fig, ax, Array.from({ length: n + 1 }, (_, i) => { const x = x0 + (x1 - x0) * i / n; return [x, f(x)]; }), o);

module.exports = { CLEAR, UNZOOM, NOSPOT, HIDE, NOLABEL, COL, sp, spot, cu, la, zo, E, at, rg, pa, px, tr, fn, foto, zona, trazo, fpx, zpx, tpx, et };
