// Efeitos sonoros e música: gerados UMA vez na ElevenLabs e guardados em canal/sfx/ para sempre.
// Uso: node canal/fabrica/sfx.mjs   (só gera o que ainda não existe)
import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url';import {curlFetch} from './voz.mjs';
export const DIR_SFX=fileURLToPath(new URL('../sfx/',import.meta.url));
export const EFEITOS={
 whoosh:{texto:'quick cartoon whoosh swipe transition, airy, short',seg:0.8},
 boing:{texto:'cartoon boing spring sound, comedic surprise',seg:0.8},
 pop:{texto:'bright cartoon pop, bubble pop, single',seg:0.5},
 latido:{texto:'small happy dog barking twice, playful, clean, close',seg:1.2},
 risada:{texto:'short warm family laughter, adults and kids laughing together, sitcom style',seg:2.5},
 trovao:{texto:'loud rolling thunder clap, close, rumbling tail, no rain',seg:3},
 musica:{texto:'cheerful light ukulele and glockenspiel background music for a family comedy cartoon, simple bouncy loop, no vocals',seg:20,loop:true}};
export const arquivoSfx=(nome)=>path.join(DIR_SFX,nome+'.mp3');
export async function gerarSfx({fetchImpl=curlFetch,dir=DIR_SFX}={}){fs.mkdirSync(dir,{recursive:true});const feitos=[];
 for(const [nome,e] of Object.entries(EFEITOS)){const arq=path.join(dir,nome+'.mp3');if(fs.existsSync(arq))continue;
  const r=await fetchImpl('https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128',{method:'POST',headers:{'xi-api-key':'proxy','Content-Type':'application/json'},
   body:JSON.stringify({text:e.texto,duration_seconds:e.seg,prompt_influence:0.5,...(e.loop?{loop:true}:{})})});
  if(!r.ok)throw new Error(`Efeito ${nome} falhou (${r.status}): ${(await r.text()).slice(0,200)}`);
  fs.writeFileSync(arq,Buffer.from(await r.arrayBuffer()));feitos.push(nome)}
 return feitos}
if(process.argv[1]===fileURLToPath(import.meta.url))console.log('Gerados:',(await gerarSfx()).join(', ')||'nenhum (já existiam)');
