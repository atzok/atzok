// CLI: node canal/fabrica/episodio.mjs roteiro "<tema>"  |  produzir <pasta-do-episodio>
import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url';
import {gerarRoteiro,validarRoteiro} from './roteiro.mjs';import {montarTimeline,eventosSfx} from './timeline.mjs';import {arquivoSfx} from './sfx.mjs';import {sintetizar,montarAudio} from './voz.mjs';
import {renderVideo,renderCapa} from './render.mjs';import {checklist} from './checklist.mjs';
const RAIZ=fileURLToPath(new URL('../episodios/',import.meta.url));
export const slug=(t)=>t.normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,40).replace(/-$/,'');
export function checarDuracao(seg){if(seg<30||seg>50)throw new Error(`Vídeo daria ${seg.toFixed(1)} s (precisa de 30 a 50 s): ajuste as falas no roteiro.json`)}
export async function cmdRoteiro(tema,{raiz=RAIZ,gerar=gerarRoteiro,forcar=false}={}){if(!tema||!String(tema).trim())throw new Error('Informe o tema: roteiro "<tema>"');
 const dir=path.join(raiz,new Date().toISOString().slice(0,10)+'-'+slug(tema));if(!forcar&&fs.existsSync(path.join(dir,'roteiro.json')))throw new Error(`Roteiro já existe em ${dir} (use --forcar para gerar outro)`);
 const r=await gerar(tema);fs.mkdirSync(dir,{recursive:true});fs.writeFileSync(path.join(dir,'roteiro.json'),JSON.stringify(r,null,2));return {dir,roteiro:r}}
export async function cmdProduzir(dir){const r=JSON.parse(fs.readFileSync(path.join(dir,'roteiro.json'),'utf8'));const p=validarRoteiro(r);
 if(p.length)throw new Error('Roteiro inválido: '+p.join('; '));const aud=path.join(dir,'audio');fs.mkdirSync(aud,{recursive:true});
 const mp3s=[],dur=[];for(const [i,c] of r.cenas.entries()){const m=path.join(aud,`${String(i+1).padStart(2,'0')}-${c.personagem}.mp3`);
  try{dur.push(await sintetizar(c.fala,c.personagem,m,undefined,c.expressao))}catch(e){throw new Error(`Fala ${i+1}: ${e.message}`)}mp3s.push(m)}
 const t=montarTimeline(r,dur,30);checarDuracao(t.totalFrames/30);const wav=path.join(aud,'trilha.wav');const sfx=eventosSfx(t).map(e=>({...e,arq:arquivoSfx(e.sfx)})).filter(e=>fs.existsSync(e.arq)),mus=arquivoSfx('musica');
 const env=montarAudio(mp3s,t,wav,{sfx,musica:fs.existsSync(mus)?mus:null});
 await renderVideo({timeline:t,envelopes:env,roteiro:r,audioWav:wav,saidaMp4:path.join(dir,'video.mp4')});
 await renderCapa({roteiro:r,saidaPng:path.join(dir,'capa.png')});
 fs.writeFileSync(path.join(dir,'titulo.txt'),r.titulo+'\n');fs.writeFileSync(path.join(dir,'checklist.md'),checklist(r));return {segundos:t.totalFrames/30}}
if(process.argv[1]===fileURLToPath(import.meta.url)){const [cmd,arg,flag]=process.argv.slice(2);
 try{if(cmd==='roteiro'){const {dir,roteiro}=await cmdRoteiro(arg,{forcar:flag==='--forcar'});console.log(dir);console.log(JSON.stringify(roteiro,null,2))}
  else if(cmd==='produzir'){const {segundos}=await cmdProduzir(path.resolve(arg));console.log(`Pronto: ${arg} (${segundos.toFixed(1)} s)`)}
  else console.log('Uso: episodio.mjs roteiro "<tema>" | produzir <pasta>')}catch(e){console.error('ERRO:',e.message);process.exit(1)}}
