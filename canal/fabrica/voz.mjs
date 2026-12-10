// Vozes (ElevenLabs; o proxy injeta a chave) e montagem da trilha de áudio.
import fs from 'node:fs';import {execFileSync} from 'node:child_process';import {envelope} from './timeline.mjs';
const VOZES=JSON.parse(fs.readFileSync(new URL('./vozes.json',import.meta.url)));
const ff=(...a)=>execFileSync('ffmpeg',['-loglevel','error','-y',...a]);
export const duracao=(arq)=>parseFloat(execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',arq]).toString());

// O fetch do Node ignora o proxy (que injeta a chave); curl respeita HTTPS_PROXY.
export async function curlFetch(url,{method='GET',headers={},body}={}){const a=['-s','-m','120','-X',method,'-w','\n%{http_code}',url,...Object.entries(headers).flatMap(([k,v])=>['-H',`${k}: ${v}`])];
 if(body)a.push('--data-binary','@-');const out=execFileSync('curl',a,{input:body,maxBuffer:1e8});const i=out.lastIndexOf(10);const status=+out.subarray(i+1).toString();const corpo=out.subarray(0,i);
 return {ok:status>=200&&status<300,status,text:async()=>corpo.toString(),arrayBuffer:async()=>corpo}}
// Ajuste das vozes. "v2": modelo multilíngue mais estável. "v3": mais expressivo, com etiqueta de emoção pela expressão da cena.
export const MODELO=process.env.VOZ_MODELO||(VOZES._modelo||'v2');
const AJUSTE={v2:{model_id:'eleven_multilingual_v2',voice_settings:{stability:0.55,similarity_boost:0.75,style:0.1,use_speaker_boost:true}},
 v3:{model_id:'eleven_v3',voice_settings:{stability:0.5,similarity_boost:0.75}}};
const TAG={choque:'[surprised]',estrela:'[excited]',risada:'[laughs]',raiva:'[annoyed]',choro:'[sad]',medo:'[nervous]',duvida:'[curious]',pensando:'[thoughtful]',convencido:'[mischievously]'};
export function corpoVoz(texto,expressao,modelo=MODELO){const a=AJUSTE[modelo];const t=modelo==='v3'&&TAG[expressao]?TAG[expressao]+' '+texto:texto;
 return {text:t,model_id:a.model_id,voice_settings:a.voice_settings,language_code:'pt'}}
export async function sintetizar(texto,personagem,saidaMp3,fetchImpl=curlFetch,expressao='normal'){const v=VOZES[personagem];if(!v)throw new Error('Sem voz para '+personagem);
 const mod=v.modelo||MODELO,corpo=corpoVoz(texto,expressao,mod),chave=JSON.stringify({texto,id:v.id,pitch:v.pitch||1,modelo:mod,expressao:mod==='v3'?expressao:undefined}),marca=saidaMp3+'.json';
 if(fs.existsSync(saidaMp3)&&fs.existsSync(marca)&&fs.readFileSync(marca,'utf8')===chave)return duracao(saidaMp3);
 const r=await fetchImpl(`https://api.elevenlabs.io/v1/text-to-speech/${v.id}?output_format=mp3_44100_128`,{method:'POST',
  headers:{'xi-api-key':'proxy','Content-Type':'application/json'},body:JSON.stringify(corpo)});
 if(!r.ok)throw new Error(`Voz falhou (${r.status}) para "${texto.slice(0,40)}": ${(await r.text()).slice(0,200)}`);
 const bruto=saidaMp3+'.bruto.mp3';fs.writeFileSync(bruto,Buffer.from(await r.arrayBuffer()));
 const p=v.pitch||1;ff('-i',bruto,'-af',p===1?'anull':`asetrate=${Math.round(44100*p)},aresample=44100,atempo=${(1/p).toFixed(4)}`,saidaMp3);fs.unlinkSync(bruto);fs.writeFileSync(marca,chave);
 return duracao(saidaMp3)}

export function montarAudio(mp3s,timeline,saidaWav,{sfx=[],musica=null,volMusica=0.12}={}){const fps=timeline.fps,dur=timeline.totalFrames/fps;
 const ent=[...mp3s.map((m,i)=>({arq:m,ms:Math.round(timeline.cenas[i].inicio/fps*1000),vol:1})),...sfx.map(e=>({arq:e.arq,ms:Math.round(e.frame/fps*1000),vol:e.vol??1}))];
 const filtros=ent.map((e,i)=>`[${i}:a]aresample=44100,aformat=channel_layouts=mono,volume=${e.vol},adelay=${e.ms}:all=1[a${i}]`);let n=ent.length,entradas=ent.flatMap(e=>['-i',e.arq]);
 if(musica){entradas.push('-stream_loop','-1','-i',musica);filtros.push(`[${n}:a]aresample=44100,aformat=channel_layouts=mono,volume=${volMusica},atrim=0:${dur},afade=t=out:st=${Math.max(0,dur-1.5)}:d=1.5[a${n}]`);n++}
 ff(...entradas,'-filter_complex',`${filtros.join(';')};${Array.from({length:n},(_,i)=>`[a${i}]`).join('')}amix=inputs=${n}:normalize=0,alimiter=limit=0.95,apad=whole_dur=${dur}[s]`,'-map','[s]','-ar','44100','-t',String(dur),saidaWav);
 return mp3s.map(m=>{const pcm=execFileSync('ffmpeg',['-loglevel','error','-i',m,'-f','s16le','-ac','1','-ar','8000','-'],{maxBuffer:1e8});
  return envelope(new Int16Array(pcm.buffer,pcm.byteOffset,pcm.length>>1),8000,fps)})}
