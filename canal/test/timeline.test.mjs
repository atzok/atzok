import test from 'node:test';import assert from 'node:assert/strict';import {envelope,montarTimeline} from '../fabrica/timeline.mjs';
test('envelope silencioso = zeros',()=>{assert.ok(envelope(new Int16Array(8000),8000,30).every(v=>v===0))});
test('envelope metade alta',()=>{const pcm=new Int16Array(8000);for(let i=4000;i<8000;i++)pcm[i]=i%2?12000:-12000;
 const e=envelope(pcm,8000,30);assert.equal(e.length,30);assert.ok(e.slice(0,14).every(v=>v<0.05));assert.ok(e.slice(16).every(v=>v>0.9))});
test('timeline',()=>{const r={cenas:[{personagem:'caetano',expressao:'choque',cenario:'sala',fala:'a'},{personagem:'mae',expressao:'normal',cenario:'rua',fala:'b'}]};
 const t=montarTimeline(r,[1,2],30);assert.equal(t.cenas[0].inicio,0);assert.equal(t.cenas[0].fim,30);assert.equal(t.cenas[1].inicio,36);assert.equal(t.cenas[1].fim,96);
 assert.deepEqual([t.loop.inicio,t.loop.fim],[102,120]);assert.equal(t.totalFrames,120);assert.equal(t.loop.personagem,'caetano');assert.equal(t.loop.cenario,'sala')});
