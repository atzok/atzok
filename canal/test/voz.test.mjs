import test from 'node:test';import assert from 'node:assert/strict';import fs from 'node:fs';import os from 'node:os';import path from 'node:path';
import {sintetizar} from '../fabrica/voz.mjs';
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'voz-'));
test('erro da ElevenLabs vira mensagem clara',async()=>{await assert.rejects(sintetizar('oi','caetano',path.join(tmp,'a.mp3'),async()=>({ok:false,status:429,text:async()=>'quota'})),/429/);
 assert.ok(!fs.existsSync(path.join(tmp,'a.mp3')))});
test('voz real',{skip:process.env.SKIP_NET==='1'},async()=>{const out=path.join(tmp,'b.mp3');const d=await sintetizar('Oi, vovó!','caetano',out);assert.ok(fs.existsSync(out));assert.ok(d>0.3&&d<5,String(d))});
test('reaproveita fala já gerada (não gasta crédito)',async()=>{let n=0;const mp3=path.join(tmp,'r.mp3');
 const fake=async()=>{n++;const b=require_mp3();return {ok:true,status:200,text:async()=>'',arrayBuffer:async()=>b}};
 await sintetizar('Oi','mae',mp3,fake);await sintetizar('Oi','mae',mp3,fake);assert.equal(n,1);await sintetizar('Tchau','mae',mp3,fake);assert.equal(n,2)});
import {execFileSync} from 'node:child_process';
function require_mp3(){const f=path.join(tmp,'s.mp3');if(!fs.existsSync(f))execFileSync('ffmpeg',['-loglevel','error','-f','lavfi','-i','sine=d=0.5','-q:a','4',f]);return fs.readFileSync(f)}
