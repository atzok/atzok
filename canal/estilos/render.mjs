// node canal/estilos/render.mjs <saida> [estilo,estilo] [quadros p/ teste, ex: 20,40]
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';import {spawn} from 'node:child_process';import {createRequire} from 'node:module';
const {chromium}=createRequire(import.meta.url)('playwright');const canal=path.resolve(import.meta.dirname,'..');
const [saida,so,teste]=process.argv.slice(2);fs.mkdirSync(saida,{recursive:true});
const achar=(...c)=>c.find(f=>f&&fs.existsSync(f));const three=achar(process.env.THREE,path.join(process.env.HOME,'.agents/skills/design-taste-frontend/assets/three/vendor/three.module.min.js'));
if(!three)throw Error('Defina THREE=/caminho/three.module.min.js');
const srv=http.createServer((q,r)=>{const u=decodeURI(q.url.split('?')[0]);const f=u==='/three.js'?three:u.startsWith('/fontes/')?path.join(canal,'../.agents/skills/canvas-design/canvas-fonts',path.basename(u)):path.join(canal,path.normalize(u));
 if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':{'.js':'text/javascript','.html':'text/html'}[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)}).listen(0);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const abre=async()=>{const p=await b.newPage();p.on('pageerror',e=>console.error('ERRO',e.message));p.on('console',m=>m.type()==='error'&&console.error(m.text()));await p.goto(`http://localhost:${srv.address().port}/estilos/index.html`);await p.waitForFunction('window.pronto',null,{timeout:60000});return p};
const p0=await abre(),fps=await p0.evaluate('window.estilos');await p0.close();const ids=so&&so!=='todos'?so.split(','):Object.keys(fps),ordem=Object.keys(fps);
const buf=async(p,id,f)=>Buffer.from((await p.evaluate(([a,b])=>window.quadro(a,b),[id,f])).split(',')[1],'base64');
const fila=[...ids];await Promise.all(Array.from({length:4},async()=>{while(fila.length){const id=fila.shift(),p=await abre(),nome=String(ordem.indexOf(id)+1).padStart(2,'0')+'-'+id;const t0=Date.now();
 if(teste){for(const f of teste.split(','))fs.writeFileSync(path.join(saida,`${nome}-${f.padStart(3,'0')}.jpg`),await buf(p,id,+f))}
 else{const som=path.join(saida,'som.wav'),temSom=fs.existsSync(som);const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-',...(temSom?['-i',som]:[]),'-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',...(temSom?['-c:a','aac','-b:a','128k','-shortest']:[]),path.join(saida,nome+'.mp4')],{stdio:['pipe','inherit','inherit']});const fim=new Promise((ok,no)=>ff.on('close',c=>c?no(Error('ffmpeg '+c)):ok()));
  let ant,j;for(let f=0;f<150;f++){const k=Math.floor(f/30*fps[id]+1e-6);if(k!==ant){j=await buf(p,id,f);ant=k}if(!ff.stdin.write(j))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await fim}
 console.log(nome,((Date.now()-t0)/1000).toFixed(0)+'s');await p.close()}}));await b.close();srv.close();
