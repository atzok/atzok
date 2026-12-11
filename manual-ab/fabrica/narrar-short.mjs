// Narra o Short numa fala corrida, com tempo de cada letra (ElevenLabs with-timestamps). Cache por texto.
import fs from 'node:fs';import path from 'node:path';import {curlFetch,duracao} from '../../canal/fabrica/voz.mjs';
const VOZ='uryfaA1hk373NdUgXjsg';const dir=path.resolve(process.argv[2]);const r=JSON.parse(fs.readFileSync(path.join(dir,'roteiro.json'))).short;
async function falar(texto,nome){const mp3=path.join(dir,'audio',nome+'.mp3'),js=path.join(dir,'audio',nome+'.alinhamento.json');
 if(fs.existsSync(js)&&JSON.parse(fs.readFileSync(js)).texto===texto)return;
 const res=await curlFetch(`https://api.elevenlabs.io/v1/text-to-speech/${VOZ}/with-timestamps?output_format=mp3_44100_128`,{method:'POST',headers:{'xi-api-key':'proxy','Content-Type':'application/json'},
  body:JSON.stringify({text:texto,model_id:'eleven_multilingual_v2',voice_settings:{stability:0.35,similarity_boost:0.8,style:0.6,speed:1.08}})});
 if(!res.ok)throw new Error(res.status+' '+(await res.text()).slice(0,300));const j=JSON.parse(await res.text());
 fs.writeFileSync(mp3,Buffer.from(j.audio_base64,'base64'));const a=j.alignment;
 fs.writeFileSync(js,JSON.stringify({texto,dur:duracao(mp3),chars:a.characters,ini:a.character_start_times_seconds,fim:a.character_end_times_seconds}));console.log(nome,duracao(mp3).toFixed(1))}
await falar(r.fala,'short-base');await falar(r.cta_yt.fala,'short-cta_yt');await falar(r.cta_ig.fala,'short-cta_ig');
