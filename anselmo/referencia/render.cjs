const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const D=__dirname,args=process.argv.slice(2);
(async()=>{const mt={'.js':'text/javascript','.html':'text/html','.json':'application/json'};const s=http.createServer((q,r)=>{const f=path.join(D,decodeURIComponent(q.url.split('?')[0]));if(!f.startsWith(D)||!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});r.end(fs.readFileSync(f))}).listen(0,'127.0.0.1');await new Promise(r=>s.on('listening',r));
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const abre=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERRO',e.message));p.on('console',m=>m.type()==='error'&&console.log(m.text()));await p.goto(`http://127.0.0.1:${s.address().port}/index.html`);await p.waitForFunction('window.pronto',null,{timeout:60000});return p};
const t0=Date.now();
if(args[0]==='all'){fs.mkdirSync(D+'/f',{recursive:true});let n=0;const ps=await Promise.all([1,2,3,4].map(abre));const tot=await ps[0].evaluate('TOTAL');await Promise.all(ps.map(async p=>{while(n<tot){const i=n++;await p.evaluate(i=>quadro(i),i);await p.screenshot({path:`${D}/f/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:94})}}));console.log(tot,'quadros')}
else{const p=await abre();for(const a of args){await p.evaluate(i=>quadro(i),Math.round(a*30));await p.screenshot({path:`${D}/t${a}.jpg`,type:'jpeg'})}}
console.log((Date.now()-t0)/1000,'s');await b.close();s.close()})();
