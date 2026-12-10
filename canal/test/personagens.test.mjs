import test from 'node:test';import assert from 'node:assert/strict';import {carregar} from './carregar.mjs';
const g=carregar('personagens.js');
const EXP=['normal','choque','risada','choro','raiva','estrela','duvida','medo','pensando','convencido'];
test('todo personagem e expressão gera SVG',()=>{for(const k of ['caetano','mae','duda','vovo'])for(const e of EXP){const s=g.person(k,e);assert.ok(s.startsWith('<svg')&&s.includes('</svg>'),k+e)}
 for(const e of EXP)assert.ok(g.dog(e).startsWith('<svg'))});
test('boca aberta/fechada',()=>{assert.ok(g.person('caetano','normal',{boca:'aberta'}).includes('#6e1626'));assert.ok(!g.person('caetano','normal',{boca:'fechada'}).includes('#6e1626'))});
test('piscando fecha os olhos',()=>{assert.ok(!g.person('caetano','normal',{piscando:true}).includes('#3f8f3a'))});
test('pose muda braços, mãos e pernas',()=>{const a=g.person('caetano','normal'),b=g.person('caetano','normal',{pose:{bracoE:-120,maoE:'aberta',pernaD:20}});
 assert.notEqual(a,b);assert.ok(b.includes('rotate(-120'));assert.ok(b.includes('rotate(20'));assert.ok(b.includes('data-mao="aberta"'))});
