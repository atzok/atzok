// Vozes (ElevenLabs; o proxy injeta a chave) e montagem da trilha de áudio.
import fs from 'node:fs';import {execFileSync} from 'node:child_process';import {envelope} from './timeline.mjs';
const VOZES=JSON.parse(fs.readFileSync(new URL('./vozes.json',import.meta.url)));
const ff=(...a)=>execFileSync('ffmpeg',['-loglevel','error','-y',...a]);
export const duracao=(arq)=>parseFloat(execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',arq]).toString());

// O fetch do Node ignora o proxy (que injeta a chave); curl respeita HTTPS_PROXY.
export async function curlFetch(url,{method='GET',headers={},body}={}){const a=['-s','-m','120','-X',method,'-w','\n%{http_code}',url,...Object.entries(headers).flatMap(([k,v])=>['-H',`${k}: ${v}`])];
 if(body)a.push('--data-binary','@-');const out=execFileSync('curl',a,{input:body,maxBuffer:1e8});const i=out.lastIndexOf(10);const status=+out.subarray(i+1).toString();const corpo=out.subarray(0,i);
 return {ok:status>=200&&status<300,status,text:async()=>corpo.toString(),arrayBuffer:async()=>corpo}}
export async function sintetizar(texto,personagem,saidaMp3,fetchImpl=curlFetch){const v=VOZES[personagem];if(!v)throw new Error('Sem voz para '+personagem);
 const chave=JSON.stringify({texto,id:v.id,pitch:v.pitch||1}),marca=saidaMp3+'.json';
 if(fs.existsSync(saidaMp3)&&fs.existsSync(marca)&&fs.readFileSync(marca,'utf8')===chave)return duracao(saidaMp3);
 const r=await fetchImpl(`https://api.elevenlabs.io/v1/text-to-speech/${v.id}?output_format=mp3_44100_128`,{method:'POST',
  headers:{'xi-api-key':'proxy','Content-Type':'application/json'},body:JSON.stringify({text:texto,model_id:'eleven_multilingual_v2',voice_settings:{stability:0.4,similarity_boost:0.8,style:0.5}})});
 if(!r.ok)throw new Error(`Voz falhou (${r.status}) para "${texto.slice(0,40)}": ${(await r.text()).slice(0,200)}`);
 const bruto=saidaMp3+'.bruto.mp3';fs.writeFileSync(bruto,Buffer.from(await r.arrayBuffer()));
 const p=v.pitch||1;ff('-i',bruto,'-af',p===1?'anull':`asetrate=${Math.round(44100*p)},aresample=44100,atempo=${(1/p).toFixed(4)}`,saidaMp3);fs.unlinkSync(bruto);fs.writeFileSync(marca,chave);
 return duracao(saidaMp3)}

export function montarAudio(mp3s,timeline,saidaWav){const fps=timeline.fps;
 const filtros=mp3s.map((_,i)=>`[${i}:a]adelay=${Math.round(timeline.cenas[i].inicio/fps*1000)}:all=1[a${i}]`).join(';');
 ff(...mp3s.flatMap(m=>['-i',m]),'-filter_complex',`${filtros};${mp3s.map((_,i)=>`[a${i}]`).join('')}amix=inputs=${mp3s.length}:normalize=0,apad=whole_dur=${timeline.totalFrames/fps}[s]`,'-map','[s]','-ar','44100','-t',String(timeline.totalFrames/fps),saidaWav);
 return mp3s.map(m=>{const pcm=execFileSync('ffmpeg',['-loglevel','error','-i',m,'-f','s16le','-ac','1','-ar','8000','-'],{maxBuffer:1e8});
  return envelope(new Int16Array(pcm.buffer,pcm.byteOffset,pcm.length>>1),8000,fps)})}
