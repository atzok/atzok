import test from 'node:test';import assert from 'node:assert/strict';import fs from 'node:fs';import os from 'node:os';import path from 'node:path';
import {sintetizar} from '../fabrica/voz.mjs';
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'voz-'));
test('erro da ElevenLabs vira mensagem clara',async()=>{await assert.rejects(sintetizar('oi','caetano',path.join(tmp,'a.mp3'),async()=>({ok:false,status:429,text:async()=>'quota'})),/429/);
 assert.ok(!fs.existsSync(path.join(tmp,'a.mp3')))});
test('voz real',{skip:process.env.SKIP_NET==='1'},async()=>{const out=path.join(tmp,'b.mp3');const d=await sintetizar('Oi, vovó!','caetano',out);assert.ok(fs.existsSync(out));assert.ok(d>0.3&&d<5,String(d))});
