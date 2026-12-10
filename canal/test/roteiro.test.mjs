import test from 'node:test';import assert from 'node:assert/strict';
import {extrairJSON,validarRoteiro,gerarRoteiro,promptRoteiro} from '../fabrica/roteiro.mjs';
export const OK={tema:'vovó gamer',titulo:'E se a VOVÓ virasse gamer?',capa:{linha1:'E SE A VOVÓ',linha2:'VIRASSE GAMER?',personagem:'vovo',expressao:'estrela'},
 cenas:[{personagem:'caetano',expressao:'choque',cenario:'sala',fala:'Vó, você tá jogando?!'},{personagem:'vovo',expressao:'risada',cenario:'sala',fala:'Comenta VOVÓ se você riu!'}],comentario:'VOVÓ'};
const mut=(f)=>{const r=structuredClone(OK);f(r);return validarRoteiro(r)};
test('extrairJSON',()=>{assert.deepEqual(extrairJSON('bla {"a":{"b":1}} bla'),{a:{b:1}});assert.throws(()=>extrairJSON('nada'),/JSON inválido/)});
test('roteiro válido',()=>assert.deepEqual(validarRoteiro(OK),[]));
test('regras',()=>{
 assert.equal(mut(r=>r.titulo='E se '+'x'.repeat(47)).length,1);
 assert.equal(mut(r=>r.titulo='E se #vovo').length,1);
 assert.equal(mut(r=>r.titulo='E se a vovó jogasse Roblox').length,1);
 assert.equal(mut(r=>r.cenas[0].personagem='tio').length,1);
 assert.equal(mut(r=>r.cenas[1].expressao='medo').length,1);
 assert.equal(mut(r=>r.cenas[1].cenario='lua').length,1);
 assert.equal(mut(r=>r.cenas[0].expressao='normal').length,1);
 assert.equal(mut(r=>r.cenas[1].fala='Tchau!').length,1);
 assert.ok(mut(r=>r.cenas[0].fala='Se inscreve no canal!').length>=1)});
test('prompt cita regras',()=>{const p=promptRoteiro('x');for(const s of ['JSON','50','Comenta','cenario','caetano'])assert.ok(p.includes(s),s)});
test('gerarRoteiro tenta de novo uma vez',async()=>{let n=0;const r=await gerarRoteiro('x',async()=>++n===1?'quebrado':JSON.stringify(OK));assert.equal(r.titulo,OK.titulo);
 await assert.rejects(gerarRoteiro('x',async()=>'quebrado'))});
