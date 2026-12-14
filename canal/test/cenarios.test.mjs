import test from 'node:test';import assert from 'node:assert/strict';import {carregar} from './carregar.mjs';
const g=carregar('cenarios.js');
test('todos os cenários geram SVG 1080x1920',()=>{assert.deepEqual([...g.CENARIOS],['rua','sala','cozinha','quarto','parque','escola','ciclo','luz','gelo','tempestade']);
 for(const n of g.CENARIOS){const s=g.cenario(n);assert.ok(s.startsWith('<svg')&&s.includes('</svg>')&&s.includes('1080')&&s.includes('1920'),n)}});
test('cenário desconhecido dá erro',()=>{assert.throws(()=>g.cenario('lua'),/lua/)});
