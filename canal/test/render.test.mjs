import test from 'node:test';import assert from 'node:assert/strict';import fs from 'node:fs';import os from 'node:os';import path from 'node:path';import {execFileSync} from 'node:child_process';
import {renderVideo,renderCapa,abrirCena} from '../fabrica/render.mjs';import {montarTimeline} from '../fabrica/timeline.mjs';
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'render-'));
const roteiro={titulo:'E se a VOVÓ virasse gamer?',capa:{linha1:'E SE A VOVÓ',linha2:'VIRASSE GAMER?',personagem:'vovo',expressao:'estrela'},
 cenas:[{personagem:'caetano',expressao:'choque',cenario:'sala',fala:'Vó, você tá jogando?!'},{personagem:'vovo',expressao:'risada',cenario:'rua',fala:'Comenta VOVÓ!'}]};
const timeline=montarTimeline(roteiro,[1,1],30),envelopes=[new Array(30).fill(0),new Array(30).fill(0)];
const probe=(f,k)=>execFileSync('ffprobe',['-v','error','-show_entries',k,'-of','csv=p=0',f]).toString().trim();
test('vídeo 1080x1920 com a duração da timeline',async()=>{const wav=path.join(tmp,'s.wav');execFileSync('ffmpeg',['-loglevel','error','-y','-f','lavfi','-i','anullsrc=r=44100:cl=mono','-t','3','-ar','44100',wav]);
 const mp4=path.join(tmp,'v.mp4');await renderVideo({timeline,envelopes,roteiro,audioWav:wav,saidaMp4:mp4});
 assert.equal(probe(mp4,'stream=width,height').split('\n')[0],'1080,1920');assert.ok(Math.abs(+probe(mp4,'format=duration')-timeline.totalFrames/30)<0.2)});
test('capa 1080x1920',async()=>{const png=path.join(tmp,'c.png');await renderCapa({roteiro,saidaPng:png});assert.equal(probe(png,'stream=width,height'),'1080,1920')});
test('legenda e título dentro da área segura (x 130-888, y 288-1248)',async()=>{const r=structuredClone(roteiro);r.cenas[0].fala='palavra '.repeat(25).trim();
 const {browser,page}=await abrirCena({timeline,envelopes,roteiro:r});await page.evaluate(()=>renderFrame(20));
 const m=await page.evaluate(()=>{const e=document.querySelector('#legenda'),b=e.getBoundingClientRect(),lh=parseFloat(getComputedStyle(e).lineHeight);return {linhas:Math.round(b.height/lh),x0:b.left,x1:b.right,y0:b.top,y1:b.bottom}});
 const t0=await page.evaluate(()=>{renderFrame(0);const b=document.querySelector('#titulo').getBoundingClientRect();return {y0:b.top,y1:b.bottom,x0:b.left,x1:b.right}});
 await browser.close();assert.ok(m.linhas<=3,JSON.stringify(m));for(const q of [m,t0])assert.ok(q.x0>=130&&q.x1<=888&&q.y0>=288&&q.y1<=1248,JSON.stringify(q))});
