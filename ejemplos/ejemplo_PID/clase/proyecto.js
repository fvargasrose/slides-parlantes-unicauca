// ejemplo_1_v2 · El controlador PID (Instrumentación Industrial, cap. 5) · versión Universidad del Cauca
// 14 diapositivas sobre los fondos oficiales de la plantilla Unicauca (data-fondo), Open Sans y paleta institucional.
// Construir:  node <skill>/construir.js clase
// Figuras: las del ejemplo_1 sin recolorear (decisión del docente), con crédito y texto alternativo.
const { CLEAR, NOSPOT, HIDE, UNZOOM, COL, sp, spot, cu, la, zo, at, rg, pa, tr } = global.parlante;
const D = require('./data.json');

// Recorre una corrida simulada de data.json: figura, eje, corrida, variable, intervalo de tiempo
const trD = (fig, ax, run, v, t0, t1, o) => tr(fig, ax, D[run].t, D[run][v], t0, t1, o);
const valor = (run, v, t) => D[run][v][D[run].t.findIndex(x => x >= t)];

// Error simulado de la figura pd_pred: E(t) = 12·e^(−t/3,5)·cos(1,25 t), tangente en t0 = 1 con Td = 0,6
const Ef = t => 12 * Math.exp(-t / 3.5) * Math.cos(1.25 * t);
const e0 = Ef(1), de = (Ef(1 + 1e-4) - Ef(1 - 1e-4)) / 2e-4;
const curvaE = []; for (let t = 0; t <= 6; t += 0.12) curvaE.push([t, Ef(t)]);

// Dos picos consecutivos de la oscilación sostenida (periodo último)
const kuPk = (() => { const d = D.ku, pk = []; for (let i = 1; i < d.t.length - 1; i++) if (d.t[i] > 8 && d.pv[i] > d.pv[i - 1] && d.pv[i] >= d.pv[i + 1]) pk.push([d.t[i], d.pv[i]]); return pk.slice(0, 2); })();

// Picos de las curvas de windup
const pico = run => { const d = D[run]; let k = 0; for (let i = 0; i < d.t.length; i++) if (d.t[i] > 12 && d.pv[i] > d.pv[k]) k = i; return [d.t[k], d.pv[k]]; };
const [tw0, pw0] = pico('wind0'), [tw1, pw1] = pico('wind1');

const P_ = k => `${COL} > p:nth-of-type(${k})`;
const DV = k => `${COL} > div:nth-of-type(${k})`;
const BX = k => `:scope > div:nth-of-type(1) > div:nth-of-type(${k})`;

module.exports = {
  titulo: 'El controlador PID · Universidad del Cauca',
  descripcion: 'Instrumentación Industrial, capítulo 5. Facultad de Ingeniería Electrónica y Telecomunicaciones. Clase narrada de 14 diapositivas con puntero sincronizado sobre las gráficas.',
  idioma: 'es-ES',
  vocesPreferidas: ['es-CO', 'es-MX', 'es-US', 'es-419', 'es-ES'],
  pausaAutomatica: 1600,
  salida: '../El_controlador_PID_unicauca.html',
  exigirFondo: true,   // toda diapositiva debe usar un fondo oficial de la plantilla

  orden: ['portada-acreditacion', 'portada-curso', 'activacion', 'onoff', 'p-kc', 'pi-ess', 'pi-ti',
    'pd-pred', 'pid-accion', 'windup', 'sint-zn', 'sintesis', 'creditos', 'cierre'],

  marcas: {
    'portada-curso': [
      ['Hoy estudiamos el controlador PID', sp(':scope > div > h1', { pad: 12 })],
      ['Es parte del capítulo cinco', sp(':scope > div > p:nth-of-type(2)', { pad: 10 })],
      ['en la Facultad de Ingeniería', sp(':scope > div > p:nth-of-type(1)', { pad: 10 })],
      ['El recorrido es corto', CLEAR],
    ],
    activacion: [
      ['Entra el punto de consigna', la(at('lazo', 0, 4, 26))],
      ['El comparador, el círculo', spot(at('lazo', 0, 14, 26, { r: 46 })), la(at('lazo', 0, 14, 26))],
      ['El error entra a la ley de control PID', spot(rg('lazo', 0, [23, 42], [21, 31]))],
      ['El EC mueve la válvula de vapor', spot(rg('lazo', 0, [48, 62], [21, 31]))],
      ['la válvula calienta el intercambiador', spot(rg('lazo', 0, [67, 85], [21, 31]))],
      ['La temperatura de salida la mide el transmisor TT-101', spot(rg('lazo', 0, [48, 62], [3, 13]))],
      ['y la devuelve al comparador', NOSPOT, la(pa('lazo', 0, [[90, 26], [90, 8], [61.5, 8], [48.5, 8], [14, 8], [14, 23.4]]))],
      ['Arriba aparecen los disturbios', cu(at('lazo', 0, 76, 37))],
      ['Ahora una pregunta para pensar', CLEAR, sp(P_(4))],
      ['Supongan que el transmisor se daña', NOSPOT, zo(rg('lazo', 0, [42, 68], [0, 17]), { scale: 2 })],
      ['El controlador cree que falta calor', UNZOOM, spot(rg('lazo', 0, [48, 62], [21, 31]))],
      ['El lazo solo es tan bueno', CLEAR, sp(COL)],
    ],
    onoff: [
      ['La válvula solo tiene dos posiciones', sp(DV(1))],
      ['Miren el panel de arriba', NOSPOT, la(trD('onoff', 0, 'onoff1', 'pv', 0, 7))],
      ['Resultado: la VP oscila', spot(rg('onoff', 0, [3, 20.5], [62, 84]))],
      ['se agrega una banda de histéresis', NOSPOT, HIDE, sp(DV(1))],
      ['Con BH de 1 % (rojo)', NOSPOT, la(trD('onoff', 0, 'onoff1', 'pv', 6, 13))],
      ['Con BH de 8 % (café)', la(trD('onoff', 0, 'onoff8', 'pv', 6, 16))],
      ['Ahora acerquémonos al panel de abajo', HIDE, zo(rg('onoff', 1, [-1, 21], [-5, 105]))],
      ['Es un compromiso', CLEAR, sp(P_(2))],
    ],
    'p-kc': [
      ['El intercambiador arranca en frío', cu(at('p_kc', 0, 0.3, 25))],
      ['Con Kc = 1 (azul)', sp(DV(1), { pad: 6 }), la(trD('p_kc', 0, 'p1', 'pv', 0.05, 9))],
      ['Con Kc = 5 (rojo)', sp(DV(2), { pad: 6 }), la(trD('p_kc', 0, 'p5', 'pv', 0.05, 9))],
      ['Con Kc = 50 (gris)', sp(DV(3), { pad: 6 }), HIDE],
      ['Acerquémonos al panel de abajo', NOSPOT, zo(rg('p_kc', 1, [-0.9, 12], [-5, 105])), la(trD('p_kc', 1, 'p50', 'ec', 0.05, 8))],
      ['La razón es que existe una ganancia última', CLEAR],
      ['Conclusión: Kc pequeño', sp(COL)],
    ],
    'pi-ess': [
      ['Comparemos, con la misma ganancia', cu(at('p_vs_pi', 0, 1, 75))],
      ['En t = 2 subimos el SP', cu(at('p_vs_pi', 0, 2, 85))],
      ['El P se queda en 83', la(trD('p_vs_pi', 0, 'essP', 'pv', 2, 14))],
      ['El PI pasa el SP', la(trD('p_vs_pi', 0, 'essPI', 'pv', 2, 14))],
      ['En t = 15 aumentamos el caudal', spot(rg('p_vs_pi', 0, [14.5, 31], [70, 92])), cu(at('p_vs_pi', 0, 15, 85))],
      ['El P se recupera solo en parte', la(trD('p_vs_pi', 0, 'essP', 'pv', 15, 30))],
      ['El PI vuelve al SP', la(trD('p_vs_pi', 0, 'essPI', 'pv', 15, 30))],
      ['¿Por qué? El integral cambia', CLEAR, sp(P_(1))],
      ['Si el lazo está quieto', sp(P_(2))],
      ['Miren el panel de abajo', NOSPOT, zo(rg('p_vs_pi', 1, [0, 31], [30, 100])), la(trD('p_vs_pi', 1, 'essPI', 'ec', 14, 30))],
      ['Ese valor nuevo lo guarda el integral', UNZOOM, HIDE, sp(P_(3))],
    ],
    'pi-ti': [
      ['Con Ti = 4 minutos (azul)', la(trD('pi_ti', 0, 'ti4', 'pv', 0, 20))],
      ['Con Ti = 2 (rojo)', la(trD('pi_ti', 0, 'ti2', 'pv', 0, 12))],
      ['Con Ti = 1 (café)', la(trD('pi_ti', 0, 'ti1', 'pv', 0, 12))],
      ['Con Ti = 0,6 (gris)', la(trD('pi_ti', 0, 'ti0.6', 'pv', 0, 24))],
      ['Acerquémonos al primer pico de la curva gris', HIDE, zo(rg('pi_ti', 0, [1.5, 7.5], [80, 96])), cu(at('pi_ti', 0, 4.1, valor('ti0.6', 'pv', 4.1)))],
      ['La regla práctica', CLEAR, sp(P_(2))],
      ['Ti grande es estable pero lento', sp(P_(1))],
      ['Por eso el PI es', CLEAR],
    ],
    'pd-pred': [
      ['La ley PD suma', sp(DV(1))],
      ['La curva roja es el error', NOSPOT, la(pa('pd_pred', 0, curvaE))],
      ['En el instante t0 trazamos la tangente', la(pa('pd_pred', 0, [[0.5, e0 - 0.5 * de], [2.0, e0 + 1.0 * de]]))],
      ['El punto verde azulado es el error predicho', spot(at('pd_pred', 0, 1.6, e0 + 0.6 * de, { r: 34 }))],
      ['El círculo vacío es el error', cu(at('pd_pred', 0, 1.6, Ef(1.6)))],
      ['En t0 el error está bajando rápido', NOSPOT, zo(rg('pd_pred', 0, [0, 3], [-4, 10])), cu(at('pd_pred', 0, 1, e0))],
      ['Así se reduce el sobrepico', UNZOOM, HIDE, sp(P_(2))],
      ['Si la VP baja', CLEAR],
    ],
    'pid-accion': [
      ['Arriba, la temperatura', la(trD('pid_comp', 0, 'pid', 'pv', 0, 25))],
      ['Fíjense en el escalón de SP', zo(rg('pid_comp', 1, [0, 11], [-30, 40])), la(trD('pid_comp', 1, 'pid', 'p', 0.6, 6))],
      ['El D (verde azulado)', la(trD('pid_comp', 1, 'pid', 'd', 0.8, 4, { clip: [-30, 30] }))],
      ['el I (morado) crece poco a poco', la(trD('pid_comp', 1, 'pid', 'i', 0.8, 10))],
      ['pero el I se queda en un valor nuevo', cu(at('pid_comp', 1, 10, valor('pid', 'i', 10)))],
      ['En el disturbio de caudal pasa lo mismo', UNZOOM, HIDE, spot(rg('pid_comp', 0, [11.5, 25.5], [70, 92]))],
      ['y el I termina el trabajo', NOSPOT, zo(rg('pid_comp', 1, [11, 26], [-30, 40])), la(trD('pid_comp', 1, 'pid', 'i', 11.5, 25))],
      ['El P y el D son la reacción rápida', CLEAR, sp(COL)],
    ],
    windup: [
      ['En t = 2 el caudal sube', cu(at('windup', 0, 2, 75))],
      ['la temperatura se queda en unos 68 grados', la(trD('windup', 0, 'wind0', 'pv', 2, 12))],
      ['en el panel de abajo la válvula está saturada', spot(rg('windup', 1, [3, 12.3], [88, 104]))],
      ['En t = 12 la carga vuelve', NOSPOT, cu(at('windup', 0, 12, 70))],
      ['Resultado, curva gris', zo(rg('windup', 0, [10, 22], [62, 110])), la(trD('windup', 0, 'wind0', 'pv', 12, 20))],
      ['hasta unos 107 grados', cu(at('windup', 0, tw0, pw0))],
      ['La solución es el anti-windup', UNZOOM, HIDE, sp(P_(3))],
      ['Curva roja: el sobrepico baja', NOSPOT, la(trD('windup', 0, 'wind1', 'pv', 12, 20)), spot(at('windup', 0, tw1, pw1, { r: 46 }))],
    ],
    'sint-zn': [
      ['se deja solo la acción proporcional', sp(P_(1))],
      ['En la gráfica está nuestro intercambiador', NOSPOT, la(trD('ku', 0, 'ku', 'pv', 4, 25))],
      ['Midamos el periodo entre dos picos', zo(rg('ku', 0, [kuPk[0][0] - 1.5, kuPk[1][0] + 1.5], [70, 82])),
        la(pa('ku', 0, [[kuPk[0][0], kuPk[0][1] + 0.4], [kuPk[1][0], kuPk[1][1] + 0.4]]))],
      ['Con la tabla del método', UNZOOM, HIDE, sp(DV(1))],
      ['Una advertencia', CLEAR],
    ],
    sintesis: [
      ['El P mira el presente', sp(BX(1))],
      ['El I mira el pasado', sp(BX(2))],
      ['El D mira el futuro', sp(BX(3))],
      ['Juntos forman el PID', sp(':scope > div:nth-of-type(1)', { pad: 12 })],
      ['Ahora la práctica', sp(':scope > div:nth-of-type(2)', { pad: 8 })],
      ['Tercero, ajusten', cu({ el: ':scope > div:nth-of-type(2) > p' })],
    ],
    creditos: [
      ['el libro de Åström y Hägglund', sp(':scope > ol > li:nth-child(1)', { pad: 6 })],
      ['el artículo original de Ziegler y Nichols', sp(':scope > ol > li:nth-child(2)', { pad: 6 })],
      ['el texto de Smith y Corripio', sp(':scope > ol > li:nth-child(3)', { pad: 6 })],
      ['Las gráficas salen del Laboratorio PID', sp(':scope > ol > li:nth-child(4)', { pad: 6 })],
      ['Este material es de los profesores', sp(':scope > div:nth-of-type(1)', { pad: 10 })],
    ],
  },
};
