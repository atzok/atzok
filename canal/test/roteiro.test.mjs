import test from 'node:test';import assert from 'node:assert/strict';
import {extrairJSON,validarRoteiro,gerarRoteiro,promptRoteiro} from '../fabrica/roteiro.mjs';
export const OK={tema:'vovó gamer',titulo:'E se a VOVÓ virasse gamer?',capa:{linha1:'E SE A VOVÓ',linha2:'VIRASSE GAMER?',personagem:'vovo',expressao:'estrela'},
 cenas:[{personagem:'caetano',expressao:'choque',cenario:'sala',fala:'Vó, você tá jogando?!'},{personagem:'vovo',expressao:'risada',cenario:'sala',fala:'Comenta VOVÓ se você riu!'}],comentario:'VOVÓ'};
const mut=(f)=>{const r=structuredClone(LONGO);f(r);return validarRoteiro(r)};
test('extrairJSON',()=>{assert.deepEqual(extrairJSON('bla {"a":{"b":1}} bla'),{a:{b:1}});assert.throws(()=>extrairJSON('nada'),/JSON inválido/)});
const LONGO=structuredClone(OK);LONGO.cenas.splice(1,0,...Array.from({length:5},()=>({personagem:'duda',expressao:'normal',cenario:'sala',fala:'Gente, a vovó acabou de passar de fase no jogo mais difícil que existe nessa casa!'})));
test('roteiro válido',()=>assert.deepEqual(validarRoteiro(LONGO),[]));
test('duração: falas curtas demais ou longas demais',()=>{assert.equal(validarRoteiro(OK).length,1);const L=structuredClone(LONGO);L.cenas[0].fala='a'.repeat(800);assert.ok(validarRoteiro(L).length>=1)});
test('regras',()=>{
 assert.equal(mut(r=>r.titulo='E se '+'x'.repeat(47)).length,1);
 assert.equal(mut(r=>r.titulo='E se #vovo').length,1);
 assert.equal(mut(r=>r.titulo='E se a vovó jogasse Roblox').length,1);
 assert.equal(mut(r=>r.cenas[0].personagem='tio').length,1);
 assert.equal(mut(r=>r.cenas[1].expressao='tedio').length,1);
 assert.equal(mut(r=>r.cenas[1].cenario='lua').length,1);
 assert.equal(mut(r=>r.cenas[0].expressao='normal').length,1);
 assert.equal(mut(r=>r.cenas[1].fala='Tchau!').length,1);
 assert.ok(mut(r=>r.cenas[0].fala='Se inscreve no canal!').length>=1)});
test('prompt cita regras',()=>{const p=promptRoteiro('x');for(const s of ['JSON','50','Comenta','cenario','caetano'])assert.ok(p.includes(s),s)});
test('gerarRoteiro tenta de novo uma vez',async()=>{let n=0;const r=await gerarRoteiro('x',async()=>++n===1?'quebrado':JSON.stringify(LONGO));assert.equal(r.titulo,OK.titulo);
 await assert.rejects(gerarRoteiro('x',async()=>'quebrado'))});

test('capa validada',()=>{assert.equal(mut(r=>r.capa.personagem='tio').length,1);assert.equal(mut(r=>r.capa.expressao='normal').length,1);assert.ok(mut(r=>delete r.capa).length>=1);assert.equal(mut(r=>r.capa.linha2='').length,1)});
test('fala longa demais',()=>{assert.equal(mut(r=>{r.cenas[1].fala='Comenta '+'x'.repeat(130)}).length,1)});
test('objeto desconhecido na cena é apontado',()=>{const r={titulo:'x',cenas:[{personagem:'duda',expressao:'choque',cenario:'sala',fala:'oi',objetos:['foguete']}]};
 assert.ok(validarRoteiro(r).some(p=>p.includes('objeto desconhecido')))});
