// Renderiza os quadros com Playwright e monta o MP4 com ffmpeg.
import {createRequire} from 'node:module';const {chromium}=createRequire(import.meta.url)('playwright');import {spawn} from 'node:child_process';import fs from 'node:fs';import {fileURLToPath} from 'node:url';
const PAGINAS={classico:'file://'+fileURLToPath(new URL('./cena.html',import.meta.url)),plano:'file://'+fileURLToPath(new URL('../plano/plano.html',import.meta.url)),tv:'file://'+fileURLToPath(new URL('../stickman/tv.html',import.meta.url))};
export const paginaDe=r=>PAGINAS[r?.estilo]||PAGINAS.classico;
export async function abrirCena(dados){const browser=await chromium.launch();const page=await browser.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 await page.goto(paginaDe(dados.roteiro));await page.evaluate(()=>document.fonts.ready);await page.evaluate(d=>window.setup(d),dados);return {browser,page}}
export async function renderVideo({timeline,envelopes,roteiro,audioWav,saidaMp4}){const tmp=saidaMp4.replace(/\.mp4$/,'')+'.tmp.mp4';
 const {browser,page}=await abrirCena({timeline,envelopes,roteiro});
 const SUB=timeline.sub||2;const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-vcodec','mjpeg','-r',String(timeline.fps*SUB),'-i','-','-i',audioWav,'-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest',tmp],{stdio:['pipe','inherit','inherit']});
 const fim=new Promise((ok,err)=>ff.on('close',c=>c?err(new Error('ffmpeg saiu com '+c)):ok()));
 try{for(let f=0;f<timeline.totalFrames*SUB;f++){await page.evaluate(n=>window.renderFrame(n),f/SUB);const jpg=await page.screenshot({type:'jpeg',quality:95});
   if(!ff.stdin.write(jpg))await new Promise(r=>ff.stdin.once('drain',r))}}
 finally{ff.stdin.end();await browser.close()}
 await fim;fs.renameSync(tmp,saidaMp4)}
export async function renderCapa({roteiro,saidaPng}){const {browser,page}=await abrirCena({timeline:null,envelopes:[],roteiro});
 await page.evaluate(()=>window.renderCapa());await page.screenshot({path:saidaPng});await browser.close()}
