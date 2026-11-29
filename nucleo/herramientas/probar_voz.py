#!/usr/bin/env python3
"""Prueba la narración con una voz simulada que imita los fallos de Chrome
(descarta frases pedidas justo después de cancelar y, con --dificil, una de cada dos).
Inicia en automático, salta 6 diapositivas seguidas y comprueba que la voz siga hablando.
Uso: python probar_voz.py presentacion.html [--dificil]"""
import html, os, re, sys
import navegador as nav

STUB = """<script>
window.LOG=[];class FakeU{constructor(t){this.text=t}}window.SpeechSynthesisUtterance=FakeU;
const fake={speaking:false,pending:false,paused:false,_last:0,_cur:null,onvoiceschanged:null,
 getVoices(){return[{name:'Voz de prueba',lang:'es-ES',voiceURI:'t',localService:true}]},
 cancel(){this._last=performance.now();if(this._cur){clearTimeout(this._cur.a);clearTimeout(this._cur.b);const u=this._cur.u;this._cur=null;this.speaking=false;setTimeout(()=>u.onerror&&u.onerror({error:'interrupted'}),5)}},
 resume(){},pause(){},
 speak(u){if(!u.text.trim())return;const now=performance.now();
  if(%s){LOG.push('PIERDE '+u.text.slice(0,30));return}
  this.speaking=true;const c={u};this._cur=c;
  c.a=setTimeout(()=>{u.onstart&&u.onstart();LOG.push('HABLA '+u.text.slice(0,30))},40);
  c.b=setTimeout(()=>{this.speaking=false;this._cur=null;u.onend&&u.onend()},40+u.text.length*8)}};
Object.defineProperty(window,'speechSynthesis',{value:fake});
</script>"""
TEST = """<script>
setTimeout(()=>{document.getElementById('goAuto').click();let n=0;
 const iv=setInterval(()=>{document.getElementById('bNext').click();if(++n>=6){clearInterval(iv);LOG.push('--- llegó a '+document.getElementById('iN').textContent)}},400);
 setTimeout(()=>{const p=document.createElement('pre');p.id='res';p.textContent=LOG.join('\\n');document.body.appendChild(p)},16000)},300);
</script></html>"""


def main():
    nav.consola_utf8()
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cond = '(this._k=(this._k||0)+1)%2==0' if '--dificil' in sys.argv else 'now-this._last<150'
    with open(sys.argv[1], encoding='utf-8') as f:
        s = f.read().replace('<script type="application/json"', STUB.replace('%s', cond) + '<script type="application/json"', 1).replace('</html>', TEST)
    with nav.temporal() as tmp:
        t = os.path.join(tmp, 't.html')
        with open(t, 'w', encoding='utf-8') as f:
            f.write(s)
        dom = nav.ejecutar(nav.uri(t), ['--virtual-time-budget=20000', '--dump-dom'], os.path.join(tmp, 'p'))
    m = re.search(r'<pre id="res">(.*?)</pre>', dom, re.S)
    if not m:
        print('SIN RESULTADO'); sys.exit(1)
    l = html.unescape(m.group(1)).split('\n')
    i = next((k for k, x in enumerate(l) if x.startswith('---')), None)
    despues = l[i + 1:] if i is not None else []
    print('\n'.join(l[i:i + 8] if i is not None else l[-8:]))
    habla = sum(x.startswith('HABLA') for x in despues)
    print(f"\nDespués de saltar: {habla} frases habladas, {sum(x.startswith('PIERDE') for x in despues)} perdidas por la voz simulada")
    sys.exit(0 if habla >= 2 else 1)


main()
