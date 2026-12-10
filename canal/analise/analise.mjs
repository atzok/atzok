// Análise de 48h: regras fixas + 3 mudanças sugeridas pela IA gratuita.
// CLI: node canal/analise/analise.mjs <pasta-episodio> '{"continuaram":70,"duracaoMedia":20,"duracaoVideo":45,"quedaSegundo":12,"views":3000}'
import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url';import {chamarIA} from '../fabrica/roteiro.mjs';
export function diagnostico({continuaram,duracaoMedia,duracaoVideo,quedaSegundo}){const d=[];
 if(continuaram<75)d.push(`Só ${continuaram}% continuaram assistindo (meta: 75%): o primeiro quadro e os 3 primeiros segundos não prenderam. Rosto mais perto, reação mais forte, título mais curiosidade.`);
 if(duracaoVideo&&duracaoMedia/duracaoVideo<0.8)d.push(`Duração média de ${duracaoMedia}s num vídeo de ${duracaoVideo}s: a história perde gente${quedaSegundo!=null?` por volta do segundo ${quedaSegundo}`:''}. Corte ou acelere esse trecho.`);
 return d}
export function falaNoSegundo(seg,{roteiro,timeline}){const f=seg*timeline.fps;const i=timeline.cenas.findLastIndex(c=>c.inicio<=f);return i>=0?roteiro.cenas[i].fala:null}
export async function analisar(n,ep,ia=chamarIA){const regras=diagnostico(n);const fala=ep&&n.quedaSegundo!=null?falaNoSegundo(n.quedaSegundo,ep):null;
 return ia(`Você analisa YouTube Shorts de humor de família (desenho, personagens fixos). Responda em português, em no máximo 8 linhas, com 3 mudanças concretas para o PRÓXIMO vídeo.
Números após 48h: ${JSON.stringify(n)}.
Diagnóstico pelas regras: ${regras.length?regras.join(' '):'dentro das metas.'}
${fala?`Fala no momento da queda: "${fala}".`:''}`)}
if(process.argv[1]===fileURLToPath(import.meta.url)){const [dir,json]=process.argv.slice(2);const n=JSON.parse(json);let ep=null;
 try{const roteiro=JSON.parse(fs.readFileSync(path.join(dir,'roteiro.json'),'utf8'));const {montarTimeline}=await import('../fabrica/timeline.mjs');const {duracao}=await import('../fabrica/voz.mjs');
  const mp3s=fs.readdirSync(path.join(dir,'audio')).filter(f=>/^\d\d-.*\.mp3$/.test(f)).sort();ep={roteiro,timeline:montarTimeline(roteiro,mp3s.map(m=>duracao(path.join(dir,'audio',m))))}}catch{}
 console.log(diagnostico(n).join('\n')||'Dentro das metas.');console.log('\n'+await analisar(n,ep))}
