// Renderiza um vídeo do Manual do A&B: node render.mjs <pasta-conteudo> <longo|yt|ig> [quadro-de-teste-em-segundos]
import fs from 'node:fs';import path from 'node:path';import {spawn,execFileSync} from 'node:child_process';import {createRequire} from 'node:module';import {fileURLToPath} from 'node:url';
const {chromium}=createRequire(import.meta.url)('playwright');
const AQUI=path.dirname(fileURLToPath(import.meta.url));const dir=path.resolve(process.argv[2]);const modo=process.argv[3]||'longo';const teste=process.argv[4];
const r=JSON.parse(fs.readFileSync(path.join(dir,'roteiro.json')));const dur=JSON.parse(fs.readFileSync(path.join(dir,'audio','duracoes.json')));
const FPS=25,PAUSA=0.9,orient=modo==='longo'?'h':'v';
const lista=modo==='longo'?r.longo.map((c,i)=>[c,`longo-${String(i).padStart(2,'0')}`,dur.longo[i]])
 :[...r.curto.map((c,i)=>[c,`curto-${String(i).padStart(2,'0')}`,dur.curto[i]]),[r['fim_'+modo],`fim_${modo}-00`,dur['fim_'+modo][0]]];
// legendas: blocos de palavras, tempo proporcional às letras
function legendas(fala,d){const max=orient==='h'?9:4;const ws=fala.split(/\s+/);const blocos=[];let b=[];
 for(const w of ws){b.push(w);if(b.length>=max||/[.?!:]$/.test(w)&&b.length>=2){blocos.push(b.join(' '));b=[]}}if(b.length)blocos.push(b.join(' '));
 const tot=blocos.reduce((a,x)=>a+x.length,0);let t=0.15;return blocos.map(x=>{const a=t;t+=(d-0.15)*x.length/tot;return {a,b:t,t:x}})}
let t=0.4;const cenas=lista.map(([c,arq,d])=>{const ini=t,fim=t+d+PAUSA+(c.tipo==='secao'?0.4:0);t=fim;return {cena:c,arq,ini,fim,voz:ini+0.35,leg:legendas(c.fala,d).map(x=>({...x,a:x.a+0.35,b:x.b+0.35}))}});
const total=t+0.6;
const grain=path.join(AQUI,'grain.png');
const browser=await chromium.launch();
if(!fs.existsSync(grain)){const p=await browser.newPage({viewport:{width:1200,height:1200}});await p.setContent(`<body style="margin:0;background:#EFE9DC"><svg width="1200" height="1200"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 0.12 0 0 0 0 0.1 0 0 0 0 0.08 0 0 0 0.26 0"/></filter><rect width="1200" height="1200" fill="#EFE9DC"/><rect width="1200" height="1200" filter="url(#g)"/></svg></body>`);await p.screenshot({path:grain});await p.close()}
const [W,H]=orient==='h'?[1920,1080]:[1080,1920];
const page=await browser.newPage({viewport:{width:W,height:H}});await page.goto('file://'+path.join(AQUI,'cena.html'));await page.evaluate(()=>document.fonts.ready);await page.waitForTimeout(1500);
await page.evaluate(d=>window.setup(d),{fps:FPS,orient,cenas,num:modo==='longo'?'Nº 01 · A CONTA NÃO FECHA':''});
const saida=path.join(dir,modo==='longo'?'01-youtube-horizontal.mp4':`01-${modo==='yt'?'youtube-short':'instagram-reels'}.mp4`);
if(teste){for(const s of teste.split(',')){await page.evaluate(n=>window.renderFrame(n),Math.round(+s*FPS));await page.screenshot({path:path.join(dir,`teste-${modo}-${s}.png`)})}await browser.close();process.exit(0)}
// áudio: cada fala no seu tempo
const wav=saida.replace('.mp4','.wav');const ins=cenas.flatMap(c=>['-i',path.join(dir,'audio',c.arq+'.mp3')]);
execFileSync('ffmpeg',['-loglevel','error','-y',...ins,'-filter_complex',cenas.map((c,i)=>`[${i}:a]adelay=${Math.round(c.voz*1000)}:all=1[a${i}]`).join(';')+';'+cenas.map((_,i)=>`[a${i}]`).join('')+`amix=inputs=${cenas.length}:normalize=0,apad=whole_dur=${total}[s]`,'-map','[s]','-ar','44100','-t',String(total),wav]);
const N=Math.ceil(total*FPS);const tmp=saida+'.tmp.mp4';
const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-vcodec','mjpeg','-r',String(FPS),'-i','-','-i',wav,'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',tmp],{stdio:['pipe','inherit','inherit']});
const fim=new Promise((ok,err)=>ff.on('close',c=>c?err(new Error('ffmpeg '+c)):ok()));
for(let f=0;f<N;f++){await page.evaluate(n=>window.renderFrame(n),f);const jpg=await page.screenshot({type:'jpeg',quality:90});if(!ff.stdin.write(jpg))await new Promise(r=>ff.stdin.once('drain',r));if(f%500===0)console.log(modo,f,'/',N)}
ff.stdin.end();await browser.close();await fim;fs.renameSync(tmp,saida);fs.unlinkSync(wav);
fs.writeFileSync(saida.replace('.mp4','.capitulos.json'),JSON.stringify(cenas.map(c=>({t:Math.round(c.ini),tipo:c.cena.tipo,titulo:c.cena.titulo||c.cena.errado}))));
console.log('ok',saida,total.toFixed(1)+'s');
