// PLANTILLA de proyecto parlante · Universidad del Cauca (formato simple).
// Construir:  node nucleo/construir.js <esta carpeta>
// Diapositivas en slides/<id>.html (lienzo 1920×1080, guion en <aside>), figuras en fig/, geometría en geom.json.
// Cada <section> lleva data-fondo="..." con un fondo oficial de nucleo/unicauca/fondos/ (no se modifican).
// Los [COMPLETAR: ...] se reemplazan con los datos que dé el docente en las rondas de preguntas.
const { CLEAR, NOSPOT, HIDE, UNZOOM, NOLABEL, COL, sp, spot, cu, la, zo, at, rg, pa, fn, foto, zona, trazo, fpx, et } = global.parlante;

// Modelo de la figura primer_orden (mismos valores que figuras.py), para recorrer la curva con el láser
const K = 2, tau = 3, th = 1;
const y = t => (t < th ? 0 : K * (1 - Math.exp(-(t - th) / tau)));
const P_ = k => `${COL} > p:nth-of-type(${k})`;
const BX = k => `:scope > div:nth-of-type(1) > div:nth-of-type(${k})`;

module.exports = {
  titulo: 'Respuesta de primer orden · Universidad del Cauca',
  descripcion: 'Plantilla: ocho diapositivas narradas sobre la plantilla oficial Unicauca, con diagrama de bloques, gráfica y fotografía señaladas por el puntero.',
  idioma: 'es-ES',
  vocesPreferidas: ['es-CO', 'es-MX', 'es-US', 'es-419', 'es-ES'],
  salida: 'presentacion_parlante.html',
  exigirFondo: true,

  orden: ['portada-acreditacion', 'portada-curso', 'diagrama', 'figura', 'foto', 'sintesis', 'creditos', 'cierre'],

  // Marcas: [frase EXACTA del guion, ...acciones]. Deben aparecer en el mismo orden que en el guion.
  marcas: {
    'portada-curso': [
      ['Hoy vamos a ver', sp(':scope > div > h1', { pad: 12 })],
      ['tres parámetros', CLEAR],
    ],
    // Diagrama de bloques en matplotlib (ejes 0–100 × 0–40): cada caja tiene coordenadas
    diagrama: [
      ['A la izquierda está el escalón', spot(rg('bloques', 0, [3, 21], [19, 31]))],
      ['llega al proceso, la caja azul', la(pa('bloques', 0, [[20, 25], [32, 25]])), spot(rg('bloques', 0, [31, 53], [19, 31]))],
      ['pasa por el sensor', la(pa('bloques', 0, [[52, 25], [64, 25]])), spot(rg('bloques', 0, [63, 81], [19, 31]))],
      ['el sensor la envía al registro', la(pa('bloques', 0, [[72, 20], [72, 12]])), spot(rg('bloques', 0, [63, 81], [2, 13]))],
      ['Arriba aparecen las perturbaciones', NOSPOT, HIDE, zo(rg('bloques', 0, [30, 54], [18, 38])), cu(at('bloques', 0, 42, 35.5))],
      ['De esa curva registrada', CLEAR, sp(P_(3))],
    ],
    figura: [
      ['Aplicamos un escalón', cu(at('primer_orden', 0, 0.5, 1))],
      ['Durante el primer segundo', spot(rg('primer_orden', 0, [0, 1.2], [-0.1, 0.6]))],
      ['Luego la salida sube', NOSPOT, la(fn('primer_orden', 0, y, 1, 16))],
      ['llega al 63,2 %', spot(at('primer_orden', 0, 4, 1.264, { r: 40 })), cu(at('primer_orden', 0, 4, 1.264))],
      ['Acerquémonos a ese punto', NOSPOT, zo(rg('primer_orden', 0, [2, 6], [0.8, 1.7]))],
      ['Al final se estabiliza en 2', UNZOOM, HIDE, spot(rg('primer_orden', 0, [14, 20], [1.8, 2.2]))],
      ['Fíjense en el panel de la izquierda', CLEAR, sp(COL)],
    ],
    // Fotografía: coordenadas u, v (0–1) leídas en rejillas/valvula_de_control.png, o píxeles con fpx()
    foto: [
      ['Esta es una válvula de control', spot(zona('valvula_de_control', [0.33, 0.67], [0.08, 0.84]))],
      ['Arriba está el actuador', spot(zona('valvula_de_control', [0.34, 0.66], [0.09, 0.31])), et('Actuador', foto('valvula_de_control', 0.62, 0.17))],
      ['Esa fuerza baja por el vástago', NOSPOT, la(trazo('valvula_de_control', [[0.5, 0.31], [0.5, 0.46]])), et('Vástago', foto('valvula_de_control', 0.505, 0.38), { side: 'left' })],
      ['Abajo, el cuerpo', HIDE, spot(zona('valvula_de_control', [0.38, 0.62], [0.59, 0.83], { round: true })), et('Cuerpo', foto('valvula_de_control', 0.59, 0.78), { side: 'right' })],
      ['El fluido entra por la izquierda', NOSPOT, la(trazo('valvula_de_control', [[0.03, 0.71], [0.39, 0.71], [0.61, 0.71], [0.97, 0.71]]))],
      ['A un lado está el posicionador', HIDE, zo(zona('valvula_de_control', [0.6, 0.86], [0.3, 0.56])), et('Posicionador', fpx('valvula_de_control', 1170, 445), { side: 'up' })],
      ['En resumen', CLEAR, sp(COL)],
    ],
    sintesis: [
      ['El tiempo muerto dice', sp(BX(1))],
      ['La constante de tiempo dice', sp(BX(2))],
      ['Y la ganancia dice', sp(BX(3))],
      ['Ahora la práctica', sp(':scope > div:nth-of-type(2)', { pad: 8 })],
    ],
    creditos: [
      ['el texto de Smith y Corripio', sp(':scope > ol > li:nth-child(1)', { pad: 6 })],
      ['Este material se comparte', sp(':scope > div:nth-of-type(1)', { pad: 10 })],
    ],
  },
};
