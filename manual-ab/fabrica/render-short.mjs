// Renderiza o Short/Reels vertical com fala corrida: node render-short.mjs <pasta-conteudo> <yt|ig> [segundos-de-teste]
import fs from 'node:fs';import path from 'node:path';import {spawn,execFileSync} from 'node:child_process';import {createRequire} from 'node:module';import {fileURLToPath} from 'node:url';
const {chromium}=createRequire(import.meta.url)('playwright');
const AQUI=path.dirname(fileURLToPath(import.meta.url));const dir=path.resolve(process.argv[2]);const modo=process.argv[3]||'yt';const teste=process.argv[4];
const S=JSON.parse(fs.readFileSync(path.join(dir,'roteiro.json'))).short;const al=n=>JSON.parse(fs.readFileSync(path.join(dir,'audio',`short-${n}.alinhamento.json`)));
const FPS=25,VOZ0=0.15,base=al('base'),cta=al('cta_'+modo);const ctaIni=VOZ0+base.dur+0.35,total=ctaIni+cta.dur+0.9;
// palavras com tempo, a partir das letras
function palavras(a,off){const out=[];let w=null;a.chars.forEach((ch,k)=>{if(/\s/.test(ch)){if(w){out.push(w);w=null}return}
 if(!w)w={p:'',a:a.ini[k]+off,b:0};w.p+=ch;w.b=a.fim[k]+off});if(w)out.push(w);return out}
const W=[...palavras(base,VOZ0),...palavras(cta,ctaIni)];
let bl=0,n=0;W.forEach((w,k)=>{w.bloco=bl;n++;w.prox=k<W.length-1?W[k+1].a:w.b+0.6;if(n>=3||/[.,:?!]$/.test(w.p)){bl++;n=0}});
// fim de frase: legenda some na pausa longa
W.forEach(w=>{if(w.prox-w.b>0.45)w.prox=w.b+0.25});
const limpa=s=>s.toLowerCase().normalize('NFD').replace(/[^a-z]/g,'');let ini=0;
const batidas=S.batidas.map(b=>{const k=W.findIndex((w,j)=>j>=ini&&limpa(w.p)===limpa(b.em));if(k<0)throw new Error('batida sem palavra: '+b.em);ini=k+1;return {...b,t:Math.max(0,W[k].a-0.05)}});
const page=await (async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});p.br=br;return p})();
await page.goto('file://'+path.join(AQUI,'short.html'));await page.evaluate(()=>document.fonts.ready);await page.waitForTimeout(1500);
await page.evaluate(d=>window.setup(d),{fps:FPS,total,ctaIni,palavras:W,batidas,buracos:S.buracos,inicio:S.inicio,cta:S['cta_'+modo]});
const saida=path.join(dir,`01-${modo==='yt'?'youtube-short':'instagram-reels'}.mp4`);
if(teste){for(const s of teste.split(',')){await page.evaluate(n=>window.renderFrame(n),Math.round(+s*FPS));await page.screenshot({path:path.join(dir,`teste-short-${s}.png`)})}await page.br.close();process.exit(0)}
// áudio: voz + efeitos nas batidas + trilha baixa com fade
const sfx=n=>path.join(AQUI,'sfx',n+'.mp3');const fx=[['caixa',0.05,0.55]];
for(const b of batidas){if(b.acao==='sub')fx.push(['papel',b.t,0.7],['tic',b.t+0.3,0.45]);if(b.sfx)fx.push([b.sfx,b.t,b.sfx==='carimbo'?0.9:0.7])}
const ins=[path.join(dir,'audio','short-base.mp3'),path.join(dir,'audio',`short-cta_${modo}.mp3`),sfx('trilha'),...fx.map(f=>sfx(f[0]))];
const fil=[`[0:a]adelay=${VOZ0*1000}:all=1[v0]`,`[1:a]adelay=${Math.round(ctaIni*1000)}:all=1[v1]`,
 `[2:a]atrim=0:${total},volume=0.13,afade=t=in:d=0.5,afade=t=out:st=${(total-1.2).toFixed(2)}:d=1.2[m]`,
 ...fx.map((f,i)=>`[${i+3}:a]volume=${f[2]},adelay=${Math.round(f[1]*1000)}:all=1[f${i}]`),
 `[v0][v1][m]${fx.map((_,i)=>`[f${i}]`).join('')}amix=inputs=${fx.length+3}:normalize=0,alimiter=limit=0.95,apad=whole_dur=${total}[s]`].join(';');
const wav=saida.replace('.mp4','.wav');execFileSync('ffmpeg',['-loglevel','error','-y',...ins.flatMap(x=>['-i',x]),'-filter_complex',fil,'-map','[s]','-ar','44100','-t',String(total),wav]);
const N=Math.ceil(total*FPS),tmp=saida+'.tmp.mp4';
const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-vcodec','mjpeg','-r',String(FPS),'-i','-','-i',wav,'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',tmp],{stdio:['pipe','inherit','inherit']});
const fim=new Promise((ok,err)=>ff.on('close',c=>c?err(new Error('ffmpeg '+c)):ok()));
for(let f=0;f<N;f++){await page.evaluate(n=>window.renderFrame(n),f);const jpg=await page.screenshot({type:'jpeg',quality:90});if(!ff.stdin.write(jpg))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await page.br.close();await fim;fs.renameSync(tmp,saida);fs.unlinkSync(wav);console.log('ok',saida,total.toFixed(1)+'s');
