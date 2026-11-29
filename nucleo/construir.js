#!/usr/bin/env node
// Construye una presentación parlante a partir de una carpeta de proyecto.
// Uso:  node construir.js <carpeta-proyecto>
//
// proyecto.js puede exportar uno de dos formatos:
//  A) Simple (recomendado):  { titulo, descripcion, orden:[ids], marcas:{id:[[frase, ...acciones]]}, salida, ... }
//     Las diapositivas se leen de slides/<id>.html, el guion del <aside>, las figuras de fig/ y geom.json.
//  B) Completo:  { titulo, slides:[{id,title,html,say,marks}], figuras:{nombre:{archivo,aspecto,ejes}}, ... }
const fs = require('fs'), path = require('path');

global.parlante = require('./herramientas/marcas.js');
const dir = path.resolve(process.argv[2] || '.');
const P = require(path.join(dir, 'proyecto.js'));
const tpl = fs.readFileSync(path.join(__dirname, 'motor', 'reproductor.html'), 'utf8');
const fail = m => { console.error('ERROR: ' + m); process.exit(1); };

const strip = s => s.replace(/<[^>]+>/g, '').replace(/&gt;/g, '>').replace(/&lt;/g, '<').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
// Tamaño en píxeles de PNG, JPEG, GIF, WebP o SVG (sin dependencias)
function imgSize(file) {
  const b = fs.readFileSync(file);
  if (b.toString('ascii', 1, 4) === 'PNG') return [b.readUInt32BE(16), b.readUInt32BE(20)];
  if (b.toString('ascii', 0, 3) === 'GIF') return [b.readUInt16LE(6), b.readUInt16LE(8)];
  if (b[0] === 0xFF && b[1] === 0xD8) {
    for (let i = 2; i < b.length - 9;) {
      if (b[i] !== 0xFF) { i++; continue; }
      const m = b[i + 1], len = b.readUInt16BE(i + 2);
      if (m >= 0xC0 && m <= 0xCF && ![0xC4, 0xC8, 0xCC].includes(m)) return [b.readUInt16BE(i + 7), b.readUInt16BE(i + 5)];
      i += 2 + len;
    }
  }
  if (b.toString('ascii', 0, 4) === 'RIFF' && b.toString('ascii', 8, 12) === 'WEBP') {
    const k = b.toString('ascii', 12, 16);
    if (k === 'VP8X') return [1 + b.readUIntLE(24, 3), 1 + b.readUIntLE(27, 3)];
    if (k === 'VP8 ') return [b.readUInt16LE(26) & 0x3fff, b.readUInt16LE(28) & 0x3fff];
    if (k === 'VP8L') { const n = b.readUInt32LE(21); return [1 + (n & 0x3fff), 1 + ((n >> 14) & 0x3fff)]; }
  }
  const t = b.toString('utf8', 0, 4000), vb = t.match(/viewBox="[\d.\s-]+?\s([\d.]+)\s+([\d.]+)"/);
  if (/<svg/.test(t) && vb) return [+vb[1], +vb[2]];
  return null;
}
// Una foto de cámara con rotación EXIF se vería girada respecto a sus coordenadas: hay que prepararla
function exifRotated(file) {
  const b = fs.readFileSync(file); if (!(b[0] === 0xFF && b[1] === 0xD8)) return false;
  const i = b.indexOf(Buffer.from('Exif\0\0')); if (i < 0) return false;
  const t = i + 6, le = b.toString('ascii', t, t + 2) === 'II', r16 = o => le ? b.readUInt16LE(o) : b.readUInt16BE(o), r32 = o => le ? b.readUInt32LE(o) : b.readUInt32BE(o);
  const ifd = t + r32(t + 4), n = r16(ifd);
  for (let k = 0; k < n; k++) { const e = ifd + 2 + k * 12; if (r16(e) === 0x0112) return r16(e + 8) > 1; }
  return false;
}

/* ---- Formato A: arma slides y figuras desde la carpeta ---- */
let slidesIn = P.slides, figurasIn = P.figuras;
if (!slidesIn) {
  if (!P.orden) fail('proyecto.js debe exportar "orden" (formato simple) o "slides" (formato completo)');
  slidesIn = P.orden.map(id => {
    const f = path.join(dir, 'slides', id + '.html');
    if (!fs.existsSync(f)) fail(`falta slides/${id}.html`);
    let html = fs.readFileSync(f, 'utf8');
    const say0 = ((html.match(/<aside>([\s\S]*?)<\/aside>/) || [, ''])[1]).trim();
    if (!say0) console.warn(`AVISO: ${id} no tiene guion (<aside>)`);
    html = html.replace(/<aside>[\s\S]*?<\/aside>\s*/, '');
    const title = strip((html.match(/<h[12][^>]*>([\s\S]*?)<\/h[12]>/) || [, id])[1]);
    const marks = {}; let say = say0, from = 0, n = 0;
    for (const [phrase, ...acts] of ((P.marcas || {})[id] || [])) {
      const pos = say.indexOf(phrase, from);
      if (pos < 0) fail(`${id}: no encuentro la frase «${phrase}» en el guion (después de la marca anterior)`);
      const key = 'm' + (++n);
      say = say.slice(0, pos) + `[[${key}]]` + say.slice(pos);
      marks[key] = acts; from = pos + key.length + 4 + phrase.length;
    }
    return { id, title, html, say, marks };
  });
}
if (!figurasIn) {
  figurasIn = {};
  const gfile = path.join(dir, 'geom.json'), G = fs.existsSync(gfile) ? JSON.parse(fs.readFileSync(gfile, 'utf8')) : {};
  const fdir = path.join(dir, 'fig');
  if (fs.existsSync(fdir)) for (const f of fs.readdirSync(fdir)) {
    const name = path.parse(f).name, g = G[name];
    if (!/\.(png|jpe?g|gif|webp|svg)$/i.test(f)) continue;
    let aspecto = g ? g.w / g.h : null;
    if (!aspecto) { const s = imgSize(path.join(fdir, f)); aspecto = s ? s[0] / s[1] : 16 / 9; }
    figurasIn[name] = { archivo: 'fig/' + f, aspecto, ejes: g ? g.axes : [] };
  }
}

/* ---- Incrusta figuras y valida ---- */
const mime = { '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.gif': 'image/gif' };
const figs = {}, used = new Set();
const slides = slidesIn.map(s => {
  const html = s.html.replace(/src="fig:([\w.-]+)"/g, (m, name) => {
    const f = figurasIn[name];
    if (!f) fail(`${s.id}: la figura "${name}" no existe (fig/${name}.png)`);
    used.add(name);
    const file = path.resolve(dir, f.archivo);
    const sz = imgSize(file);
    if (exifRotated(file)) fail(`fig/${path.basename(file)} tiene rotación EXIF de cámara; prepárela con herramientas/preparar_fotos.py`);
    figs[name] = { aspect: f.aspecto || (sz ? sz[0] / sz[1] : 16 / 9), axes: f.ejes || [], px: sz || undefined };
    if (fs.statSync(file).size > 1.5e6) console.warn(`AVISO: fig/${path.basename(file)} pesa ${(fs.statSync(file).size / 1e6).toFixed(1)} MB; redúzcala con preparar_fotos.py`);
    return `src="data:${mime[path.extname(file).toLowerCase()] || 'image/png'};base64,${fs.readFileSync(file).toString('base64')}" data-fig="${name}"`;
  });
  for (const k of [...(s.say || '').matchAll(/\[\[([\w.-]+)\]\]/g)].map(m => m[1]))
    if (!s.marks || !s.marks[k]) fail(`${s.id}: la marca [[${k}]] no tiene acciones`);
  for (const acts of Object.values(s.marks || {})) for (const a of acts) {
    if (a.fig && !figs[a.fig] && !figurasIn[a.fig]) fail(`${s.id}: una marca apunta a la figura "${a.fig}", que no existe`);
    if (a.fig && !(html.includes(`data-fig="${a.fig}"`))) fail(`${s.id}: una marca apunta a "${a.fig}", pero esa figura no está en esta diapositiva`);
    const foto = a.u != null || a.uv || a.ipx || a.irect || a.ipath;
    if (a.fig && !foto && figurasIn[a.fig] && !(figurasIn[a.fig].ejes || [])[a.ax || 0]) fail(`${s.id}: la figura "${a.fig}" no tiene el eje ${a.ax || 0} en geom.json (si es una foto, use foto()/zona()/trazo()/fpx())`);
  }
  return { id: s.id, title: s.title, html, say: s.say, marks: s.marks || {} };
});

/* ---- Fondos oficiales (data-fondo="nombre" en la <section>) ----
   Se buscan en <proyecto>/fondos/ y luego en nucleo/unicauca/fondos/ (extraídos de la plantilla oficial,
   sin modificar). Cada fondo se incrusta una sola vez como regla CSS. */
const fondosUsados = new Set();
for (const s of slides) {
  const m = s.html.match(/<section\b[^>]*\bdata-fondo="([\w.-]+)"/);
  if (m) fondosUsados.add(m[1]);
  else if (P.exigirFondo) fail(`${s.id}: la <section> no tiene data-fondo (plantilla oficial)`);
}
let fondosCss = '';
for (const name of fondosUsados) {
  const dirs = [path.join(dir, 'fondos'), path.join(__dirname, 'unicauca', 'fondos')];
  let file = null;
  for (const d of dirs) if (fs.existsSync(d)) { const f = fs.readdirSync(d).find(f => path.parse(f).name === name); if (f) { file = path.join(d, f); break; } }
  if (!file) fail(`el fondo "${name}" no existe en fondos/ ni en ${path.join(__dirname, 'unicauca', 'fondos')}`);
  const uri = `data:${mime[path.extname(file).toLowerCase()] || 'image/png'};base64,${fs.readFileSync(file).toString('base64')}`;
  fondosCss += `#slide section[data-fondo="${name}"]{background-image:url(${uri})!important;background-size:1920px 1080px!important;background-repeat:no-repeat!important}\n`;
}

const data = {
  title: P.titulo, description: P.descripcion || '', lang: P.idioma || 'es-ES', langPref: P.vocesPreferidas || [],
  autoDelay: P.pausaAutomatica || 1600, rate: P.velocidad || 1, indice: P.indice || null, anterior: P.anterior || null, siguiente: P.siguiente || null, maxChars: P.maxCaracteresFrase || 190,
  lexicon: P.pronunciacion || (fs.existsSync(path.join(dir, 'pronunciacion.json')) ? JSON.parse(fs.readFileSync(path.join(dir, 'pronunciacion.json'), 'utf8')) : []),
  figs, slides
};
/* ---- Voz grabada opcional (P.vozGrabada = { voz: 'es-CO-SalomeNeural', nombre: 'Salomé · Colombia', velocidad: '+0%' }) ----
   Cada frase hablada se busca en <proyecto>/audio/<fnv>.mp3. audio/textos.json lista todas las frases;
   herramientas/voz_edge.py genera las que falten. Después se vuelve a construir. */
let audioInfo = '';
if (P.vozGrabada) {
  const { fnv, frases } = require('./herramientas/segmentar.js');
  const adir = path.join(dir, 'audio'); fs.mkdirSync(adir, { recursive: true });
  const lista = [], clips = {}, words = {}; let falta = 0;
  for (const s of slides) for (const t of frases(s.say, data.lexicon, data.maxChars)) {
    const h = fnv(t), f = path.join(adir, h + '.mp3'), ok = fs.existsSync(f) && fs.statSync(f).size > 0;
    lista.push({ id: s.id, h, texto: t, ok });
    if (ok) clips[h] = 'data:audio/mpeg;base64,' + fs.readFileSync(f).toString('base64'); else falta++;
    const wj = f.replace(/\.mp3$/, '.json');   // tiempos por palabra (resaltado de subtítulos)
    if (ok && fs.existsSync(wj)) words[h] = JSON.parse(fs.readFileSync(wj, 'utf8')).map(([a, , w]) => [a, w]);
    else if (ok) falta++;
  }
  fs.writeFileSync(path.join(adir, 'textos.json'), JSON.stringify({ voz: P.vozGrabada.voz, velocidad: P.vozGrabada.velocidad || '+0%', frases: lista }, null, 1));
  const usados = new Set(lista.map(x => x.h));
  for (const f of fs.readdirSync(adir)) if (/^[0-9a-f]{8}\.(mp3|json)$/.test(f) && !usados.has(f.slice(0, 8))) fs.unlinkSync(path.join(adir, f));   // audios de guiones viejos
  data.audio = { name: P.vozGrabada.nombre || P.vozGrabada.voz, clips, words };
  audioInfo = `, voz grabada ${lista.length - falta}/${lista.length} frases`;
  if (falta) console.warn(`AVISO: faltan ${falta} audios o tiempos por palabra: python3 ${path.join(__dirname, 'herramientas', 'voz_edge.py')} ${dir} y vuelva a construir`);
}
const json = JSON.stringify(data).replace(/</g, '\\u003c');
const page = tpl.replace('__TITULO__', P.titulo.replace(/</g, '&lt;')).replace('__DATOS__', () => json).replace('/*__FONDOS__*/', () => fondosCss);

const out = path.resolve(dir, P.salida || 'presentacion_parlante.html');
fs.writeFileSync(out, `<!doctype html>\n<html lang="${(P.idioma || 'es').slice(0, 2)}">\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n${page}\n</html>\n`);
if (P.salidaArtifact) fs.writeFileSync(path.resolve(dir, P.salidaArtifact), page);   // para publicar como artifact de claude.ai

const nMarks = slides.reduce((n, s) => n + Object.keys(s.marks).length, 0);
const words = slides.reduce((n, s) => n + (s.say || '').replace(/\[\[[\w.-]+\]\]/g, '').split(/\s+/).filter(Boolean).length, 0);
console.log(`Listo: ${slides.length} diapositivas, ${nMarks} marcas, ${used.size} figuras, ${fondosUsados.size} fondos oficiales, ~${Math.round(words / 130)} min de narración${audioInfo}, ${(fs.statSync(out).size / 1048576).toFixed(2)} MB → ${out}`);
