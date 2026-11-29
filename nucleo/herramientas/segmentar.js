// Divide el guion en frases y aplica la pronunciación EXACTAMENTE como motor/reproductor.html
// (splitSents, splitLong, speakable, fnv). Si cambia esa lógica en el motor, cámbiela aquí también:
// la voz grabada se busca por fnv(texto hablado) y un desajuste deja la frase sin audio.
'use strict';
const WB = '(?:(?<![\\p{L}\\p{N}_])(?=[\\p{L}\\p{N}_])|(?<=[\\p{L}\\p{N}_])(?![\\p{L}\\p{N}_]))';
const fnv = s => { let h = 0x811c9dc5; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; } return h.toString(16).padStart(8, '0'); };
function hablador(lexicon) {
  const LEX = (lexicon || []).map(([p, r, f]) => { f = f || 'g'; if (!f.includes('u')) f += 'u'; return [new RegExp(p.split('\\b').join(WB), f), r]; });
  return s => { for (const [re, r] of LEX) s = s.replace(re, r); return s.replace(/\s+/g, ' ').trim(); };
}
function splitSents(text) {
  const out = []; let start = 0;
  const push = (a, b) => { while (a < b && /\s/.test(text[a])) a++; while (b > a && /\s/.test(text[b - 1])) b--; if (b > a) out.push([a, b]); };
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (c === '\n') { push(start, i); start = i + 1; continue; }
    if ('.!?…'.includes(c)) {
      let j = i + 1; while (j < text.length && '»"”)'.includes(text[j])) j++;
      if (j >= text.length || /\s/.test(text[j])) { push(start, j); start = j; i = j - 1; }
    }
  }
  push(start, text.length);
  return out;
}
function splitLong(text, a, b, max) {
  if (b - a <= max) return [[a, b]];
  const mid = (a + b) / 2; let best = -1, bd = 1e9; const re = /[;:,]\s/g; re.lastIndex = a; let m;
  while ((m = re.exec(text)) && m.index < b - 12) { if (m.index < a + 30) continue; const d = Math.abs(m.index - mid); if (d < bd) { bd = d; best = m.index + 1; } }
  if (best < 0) return [[a, b]];
  let c = best; while (c < b && /\s/.test(text[c])) c++;
  return [...splitLong(text, a, best, max), ...splitLong(text, c, b, max)];
}
// say: guion con marcas [[mN]]; devuelve las frases habladas de la diapositiva
function frases(say, lexicon, maxChars) {
  const clean = (say || '').replace(/\[\[[\w.-]+\]\]/g, '');
  const sp = hablador(lexicon), out = [];
  for (const r of splitSents(clean)) for (const [a, b] of splitLong(clean, r[0], r[1], maxChars || 190)) {
    const t = sp(clean.slice(a, b)); if (t) out.push(t);
  }
  return out;
}
module.exports = { fnv, frases, hablador };
