// Narra cada cena do roteiro com a voz do Atzok (ElevenLabs via proxy). Reaproveita áudios já gerados.
import fs from 'node:fs';import path from 'node:path';
import {sintetizar} from '../../canal/fabrica/voz.mjs';
const dir=path.resolve(process.argv[2]);const r=JSON.parse(fs.readFileSync(path.join(dir,'roteiro.json')));
fs.mkdirSync(path.join(dir,'audio'),{recursive:true});
const lotes={longo:r.longo,curto:r.curto,fim_yt:[r.fim_yt],fim_ig:[r.fim_ig]};const dur={};
for(const [k,cenas] of Object.entries(lotes)){dur[k]=[];for(let i=0;i<cenas.length;i++){
 const arq=path.join(dir,'audio',`${k}-${String(i).padStart(2,'0')}.mp3`);dur[k].push(await sintetizar(cenas[i].fala,'pipoca',arq));console.log(k,i,dur[k].at(-1).toFixed(1))}}
fs.writeFileSync(path.join(dir,'audio','duracoes.json'),JSON.stringify(dur));
console.log('total longo',dur.longo.reduce((a,b)=>a+b,0).toFixed(0),'s')
