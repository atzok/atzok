import test from 'node:test';import assert from 'node:assert/strict';import {slug,checarDuracao,cmdRoteiro} from '../fabrica/episodio.mjs';import fs from 'node:fs';import os from 'node:os';import path from 'node:path';import {checklist} from '../fabrica/checklist.mjs';
test('slug',()=>{assert.equal(slug('E se a Vovó virasse GAMER?!'),'e-se-a-vovo-virasse-gamer');assert.ok(slug('a'.repeat(80)).length<=40)});
test('checklist',()=>{const c=checklist({titulo:'E se a VOVÓ virasse gamer?'});for(const s of ['08:00','não é para crianças','descrição em branco','E se a VOVÓ virasse gamer?','vídeo relacionado'])assert.ok(c.includes(s),s)});

test('duração real fora de 30-50 s',()=>{assert.throws(()=>checarDuracao(17.6),/17.6/);assert.throws(()=>checarDuracao(55),/55/);checarDuracao(40)});
test('roteiro exige tema e não sobrescreve',async()=>{const raiz=fs.mkdtempSync(path.join(os.tmpdir(),'ep-'));const g=async()=>({titulo:'x'});
 await assert.rejects(cmdRoteiro('',{raiz,gerar:g}),/tema/);const {dir}=await cmdRoteiro('Tema A',{raiz,gerar:g});assert.ok(fs.existsSync(path.join(dir,'roteiro.json')));
 await assert.rejects(cmdRoteiro('Tema A',{raiz,gerar:g}),/já existe/);await cmdRoteiro('Tema A',{raiz,gerar:g,forcar:true})});
