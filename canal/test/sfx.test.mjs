import test from 'node:test';import assert from 'node:assert/strict';import fs from 'node:fs';import os from 'node:os';import path from 'node:path';
import {gerarSfx,EFEITOS} from '../fabrica/sfx.mjs';import {carregar} from './carregar.mjs';import {OBJETOS} from '../fabrica/roteiro.mjs';
test('efeitos já gerados não são gerados de novo',async()=>{const dir=fs.mkdtempSync(path.join(os.tmpdir(),'sfx-'));for(const n of Object.keys(EFEITOS))fs.writeFileSync(path.join(dir,n+'.mp3'),'x');
 let chamadas=0;await gerarSfx({dir,fetchImpl:async()=>{chamadas++}});assert.equal(chamadas,0)});
test('todos os objetos do roteiro existem no desenho',()=>{const ctx=carregar('objetos.js');for(const o of OBJETOS)assert.match(ctx.objeto(o,0,0),/<g /)});
