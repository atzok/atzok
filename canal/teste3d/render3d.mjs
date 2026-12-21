// Renderiza o teste 3D: node canal/teste3d/render3d.mjs <pasta-do-episodio> <n-de-falas> [quadros-de-previa...]
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';import {spawn} from 'node:child_process';import {fileURLToPath} from 'node:url';import {createRequire} from 'node:module';
const {chromium}=createRequire(import.meta.url)('playwright');
const F=fileURLToPath(new URL('../fabrica/',import.meta.url)),RAIZ=fileURLToPath(new URL('../',import.meta.url));
const {montarAudio,duracao}=await import(F+'voz.mjs');const {arquivoSfx}=await import(F+'sfx.mjs');
const PAG=process.env.PAGINA||'cena3d',PASSO=+(process.env.PASSO||1);const [dir,nStr,...prev]=process.argv.slice(2),n=+nStr||2,r=JSON.parse(fs.readFileSync(path.join(dir,'roteiro.json')));
const INI=+(process.env.INICIO||0),SUB=+(process.env.SUB||1);const cenas=r.cenas.slice(INI,INI+n),mp3s=cenas.map((c,i)=>path.join(dir,'audio',`${String(INI+i+1).padStart(2,'0')}-${c.personagem}.mp3`));
const fps=30,ini=12;let f0=ini;const tl={fps,gap:8,cenas:cenas.map((c,i)=>{const d=Math.round(duracao(mp3s[i])*fps),o={...c,inicio:f0,fim:f0+d};f0+=d+8;return o})};tl.totalFrames=f0+12;
const saida=path.join(dir,'teste-'+PAG),wav=saida+'.wav';
const env=montarAudio(mp3s,tl,wav,{sfx:(process.env.SFX?JSON.parse(process.env.SFX):[{sfx:'trovao',frame:0,vol:.8},{sfx:'risada',frame:tl.cenas[1]?.fim-30,vol:.3}]).map(e=>({...e,arq:arquivoSfx(e.sfx)})).filter(e=>e.frame>=0),musica:arquivoSfx('musica')});
const tipos={'.js':'text/javascript','.html':'text/html','.mjs':'text/javascript'};
const srv=http.createServer((q,s)=>{const p=path.join(RAIZ,decodeURIComponent(q.url.split('?')[0]));if(!p.startsWith(RAIZ)||!fs.existsSync(p)){s.writeHead(404);return s.end()}s.writeHead(200,{'Content-Type':tipos[path.extname(p)]||'application/octet-stream'});fs.createReadStream(p).pipe(s)}).listen(0);
const porta=srv.address().port,b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const pg=await b.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.error('ERRO',e.message));pg.on('console',m=>m.type()==='error'&&console.error(m.text()));
await pg.goto(`http://localhost:${porta}/teste3d/${PAG}.html`);await pg.waitForFunction(()=>window.pronto);await pg.evaluate(d=>window.setup(d),{timeline:tl,env});
if(prev.length){for(const f of prev){await pg.evaluate(x=>renderFrame(x),+f);await pg.screenshot({path:`${saida}-q${f}.jpg`,type:'jpeg',quality:85})}}
else{const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-vcodec','mjpeg','-r',String(fps*SUB),'-i','-','-i',wav,'-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest',saida+'.mp4'],{stdio:['pipe','inherit','inherit']});
 const fim=new Promise(ok=>ff.on('close',ok));const t0=Date.now();
 let j;for(let f=0;f<tl.totalFrames*SUB;f++){if(f%PASSO===0){await pg.evaluate(x=>renderFrame(x),f/SUB);j=await pg.screenshot({type:'jpeg',quality:93})}if(!ff.stdin.write(j))await new Promise(o=>ff.stdin.once('drain',o));if(f===10)console.log('ms/quadro',(Date.now()-t0)/11)}
 ff.stdin.end();await fim;console.log('ok',saida+'.mp4',tl.totalFrames/fps)}
await b.close();srv.close();
