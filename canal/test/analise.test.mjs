import test from 'node:test';import assert from 'node:assert/strict';import {diagnostico,analisar} from '../analise/analise.mjs';
test('números bons = nada a corrigir',()=>assert.deepEqual(diagnostico({continuaram:82.2,duracaoMedia:49,duracaoVideo:49}),[]));
test('poucos continuaram = primeiro quadro',()=>{const d=diagnostico({continuaram:63.8,duracaoMedia:40,duracaoVideo:45});assert.equal(d.length,1);assert.match(d[0],/primeiro quadro/)});
test('queda no meio cita o segundo',()=>{const d=diagnostico({continuaram:80,duracaoMedia:20,duracaoVideo:45,quedaSegundo:12});assert.ok(d.some(x=>x.includes('12')))});
test('analisar manda regras e fala do segundo da queda para a IA',async()=>{let enviado='';
 const r=await analisar({continuaram:70,duracaoMedia:20,duracaoVideo:45,quedaSegundo:2},{roteiro:{cenas:[{fala:'Fala um'},{fala:'Fala dois'}]},timeline:{fps:30,cenas:[{inicio:0,fim:45},{inicio:51,fim:90}]}},async p=>{enviado=p;return 'ok'});
 assert.equal(r,'ok');assert.match(enviado,/Fala dois/);assert.match(enviado,/primeiro quadro/)});
