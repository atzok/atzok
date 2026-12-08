// node render_pdf.cjs documento.html saida.pdf pasta-png : ajusta manchetes, avisa estouro, gera PDF e PNG por página
const {chromium}=require('playwright');const path=require('path');const url=require('url');
(async()=>{const [doc,pdf,pasta]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto(url.pathToFileURL(path.resolve(doc)).href);await p.evaluate(()=>document.fonts.ready);
const avisos=await p.evaluate(()=>{const out=[];document.querySelectorAll('[data-fit]').forEach(m=>{let fs=parseFloat(m.style.fontSize);
  const w=()=>Math.max(...[...m.querySelectorAll('.lin')].map(l=>{const r=document.createRange();r.selectNodeContents(l);return r.getBoundingClientRect().width}));
  while(w()>888&&fs>40){fs-=4;m.style.fontSize=fs+'px'}});
  document.querySelectorAll('.pg').forEach((pg,i)=>{const lim=pg.getBoundingClientRect().top+1350-96;let max=0;
    pg.querySelectorAll('.corpo,.tit').forEach(e=>{max=Math.max(max,e.getBoundingClientRect().bottom)});if(max>lim)out.push(`página ${i+1} estoura ${Math.round(max-lim)} px`)});return out});
avisos.forEach(a=>console.log('aviso:',a));
const n=await p.locator('.pg').count();for(let i=0;i<n;i++){await p.locator('.pg').nth(i).screenshot({path:path.join(pasta,`pagina-${String(i+1).padStart(2,'0')}.png`)})}
await p.pdf({path:pdf,width:'1080px',height:'1350px',printBackground:true,preferCSSPageSize:true});console.log('ok',pdf,n,'páginas');await b.close()})();
