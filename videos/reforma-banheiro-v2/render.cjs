const {chromium}=require('playwright'),fs=require('fs');
(async()=>{const[,,modo,scale,...a]=process.argv;const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const pg=await b.newPage();pg.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,400))});pg.on('pageerror',e=>console.log('ERR',e.stack.slice(0,500)));
const f=n=>'data:font/woff2;base64,'+fs.readFileSync('../node_modules/@fontsource/anton/files/anton-'+n+'-400-normal.woff2').toString('base64');
await pg.setContent(`<style>@font-face{font-family:Anton;src:url(${f('latin')})}</style><body></body>`);await pg.addScriptTag({path:'bundle.js'});
const F={};for(const f of fs.readdirSync('p')){if(f==='meta.json')F[f]=JSON.parse(fs.readFileSync('p/'+f));else if(/^(a|a0|osso|brilho|d0|d0f|d1|piso|marmore)\.jpg$/.test(f))F[f]='data:image/jpeg;base64,'+fs.readFileSync('p/'+f).toString('base64');else if(/^(a_|d_|jamb).*png$/.test(f))F[f]='data:image/png;base64,'+fs.readFileSync('p/'+f).toString('base64')}
await pg.evaluate(([w,f])=>init(w,f),[JSON.parse(fs.readFileSync('words.json')),F]);
const save=async(t,o)=>fs.writeFileSync(o,Buffer.from((await pg.evaluate(t=>fr(t),t)).split(',')[1],'base64'));
if(modo==='t')for(const t of a){const s=Date.now();await save(+t,`fr/t_${(+t).toFixed(2).padStart(5,'0')}.jpg`);console.log(t,Date.now()-s,'ms')}
else{const[i0,i1,st]=a.map(Number);for(let i=i0;i<i1;i+=st){const o=`fr/f_${String(i).padStart(5,'0')}.jpg`;if(fs.existsSync(o))continue;await save(i/30,o+'.tmp');fs.renameSync(o+'.tmp',o)}}
await b.close()})()
