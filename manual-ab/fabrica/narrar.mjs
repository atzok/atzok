// Narra cada cena do vídeo longo com a voz do Atzok (ElevenLabs v3 via proxy). Reaproveita áudios já gerados.
import fs from 'node:fs';import path from 'node:path';import {curlFetch,duracao} from '../../canal/fabrica/voz.mjs';
const VOZ='uryfaA1hk373NdUgXjsg',MODELO='eleven_v3';
const dir=path.resolve(process.argv[2]);const r=JSON.parse(fs.readFileSync(path.join(dir,'roteiro.json')));
async function falar(texto,mp3){const marca=mp3+'.json',chave=JSON.stringify({texto,VOZ,MODELO});
 if(fs.existsSync(mp3)&&fs.existsSync(marca)&&fs.readFileSync(marca,'utf8')===chave)return duracao(mp3);
 const res=await curlFetch(`https://api.elevenlabs.io/v1/text-to-speech/${VOZ}?output_format=mp3_44100_128`,{method:'POST',headers:{'xi-api-key':'proxy','Content-Type':'application/json'},
  body:JSON.stringify({text:texto,model_id:MODELO,voice_settings:{stability:0.5,similarity_boost:0.8}})});
 if(!res.ok)throw new Error(res.status+' '+(await res.text()).slice(0,200));fs.writeFileSync(mp3,Buffer.from(await res.arrayBuffer()));fs.writeFileSync(marca,chave);return duracao(mp3)}
fs.mkdirSync(path.join(dir,'audio'),{recursive:true});
const arqDur=path.join(dir,'audio','duracoes.json');const dur=fs.existsSync(arqDur)?JSON.parse(fs.readFileSync(arqDur)):{};
dur.longo=[];for(let i=0;i<r.longo.length;i++){dur.longo.push(await falar(r.longo[i].fala,path.join(dir,'audio',`longo-${String(i).padStart(2,'0')}.mp3`)));console.log(i,dur.longo.at(-1).toFixed(1))}
fs.writeFileSync(arqDur,JSON.stringify(dur));console.log('total longo',dur.longo.reduce((a,b)=>a+b,0).toFixed(0),'s')
