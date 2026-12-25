// Coreografia única (5 s) usada por todos os estilos: só o acabamento muda.
const DUR=5;
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k;
const seg=(t,a,b)=>clamp((t-a)/(b-a)),outC=x=>1-(1-x)**3,ioS=x=>.5-.5*Math.cos(Math.PI*x);
const outBack=x=>1+2.7*(x-1)**3+1.7*(x-1)**2;
const rnd=i=>{const s=Math.sin(i*127.1+11.7)*43758.5453;return s-Math.floor(s)};
// pulo: antecipa, estica no ar, amassa na queda. Devolve [altura, amassado(+estica/-amassa)]
function pulo(t,t0,ar,h){const ant=.2;
 if(t<t0-ant||t>t0+ar+.45)return[0,0];
 if(t<t0)return[0,-.17*ioS(seg(t,t0-ant,t0))];
 if(t<t0+ar){const u=(t-t0)/ar;return[h*4*u*(1-u),.14*Math.abs(1-2*u)-.03]}
 const d=t-t0-ar;return[0,-.2*Math.exp(-d*9)*Math.cos(d*24)]}
function pose(t){
 const som=(...ps)=>ps.reduce((a,p)=>[a[0]+p[0],a[1]+p[1]],[0,0]);
 const c=som(pulo(t,1.12,.26,60),pulo(t,2.2,.7,250),pulo(t,3.25,.42,120),pulo(t,4.0,.36,70));
 const d=som(pulo(t,2.28,.66,220),pulo(t,3.3,.38,110),pulo(t,3.86,.32,70),pulo(t,4.35,.32,60));
 const corre=1-seg(t,1.55,1.75),chega=outC(seg(t,.6,1.75));
 const expr=t<1.05?'normal':t<2.05?'choque':t<3.2?'estrela':'risada';
 let bE,bD;const w=Math.sin(t*13);
 if(t<1.05){bE=8+3*Math.sin(t*4);bD=t<.95?-(lerp(6,140,outBack(seg(t,.1,.35)))+16*w*seg(t,.3,.4)):-140}
 else if(t<1.98){const k=outBack(seg(t,1.05,1.25));bE=lerp(8,138,k);bD=-138+3*w}
 else if(t<2.2){const k=ioS(seg(t,1.98,2.18));bE=lerp(138,34,k);bD=-bE}
 else if(t<3.2){bE=lerp(34,150,outBack(seg(t,2.2,2.42)))+8*w;bD=-bE+6}
 else{bE=lerp(150,58,ioS(seg(t,3.2,3.5)))+18*w;bD=-lerp(150,58,ioS(seg(t,3.2,3.5)))+18*Math.sin(t*13+1)}
 const noAr=c[0]>40?Math.min(1,c[0]/200):0;
 return{t,expr,boca:'auto',pisca:t>.62&&t<.74,
  cx:310,cy:c[0],csx:1-c[1]*.8,csy:1+c[1]+.012*Math.sin(t*5),crot:t<1.05?2*Math.sin(t*4):t<2?-4*outC(seg(t,1.05,1.2)):5*Math.sin(t*6.5)*seg(t,2.2,2.5),
  bE,bD,pE:16*noAr,pD:-16*noAr,
  dx:lerp(1500,838,chega),dy:d[0]+corre*Math.abs(Math.sin(t*17))*46*(t>.55),dsx:1-d[1]*.8-(t>1.55&&t<1.95?-.12*Math.sin(seg(t,1.55,1.95)*Math.PI):0),
  dsy:1+d[1]-(t>1.55&&t<1.95?.14*Math.sin(seg(t,1.55,1.95)*Math.PI):0),drot:corre>.5?5*Math.sin(t*17):6*Math.sin(t*6.5+1)*seg(t,2.2,2.6),
  corre,rabo:22*Math.sin(t*26),dexpr:t>2.05&&t<3.2?'choque':'normal',
  estouro:t-2.5,poeira:[[t-2.9,310],[t-2.94,838],[t-3.67,310]],
  zoom:1+.07*outC(seg(t,2.15,2.5))-.07*ioS(seg(t,3.1,3.9))+.02*seg(t,0,2),
  treme:t>2.9&&t<3.2?14*(1-seg(t,2.9,3.2))*Math.sin(t*90):0}}
const CHAO=1580;
const semSvg=s=>s.replace(/^[\s\S]*?<svg[^>]*>/,'').replace(/<\/svg>\s*$/,'');
const semSombra=s=>s.replace(/<ellipse[^>]*opacity="\.22"\/>/,'');
function svgCae(p,ec=1.45){const g=semSombra(semSvg(person('caetano',p.expr,{piscando:p.pisca,pose:{bracoE:p.bE,bracoD:p.bD,pernaE:p.pE,pernaD:p.pD,maoE:Math.abs(p.bE)>90?'aberta':'fechada',maoD:Math.abs(p.bD)>90?'aberta':'fechada'}})));
 return`<g transform="translate(${p.cx} ${CHAO-p.cy}) rotate(${p.crot}) scale(${ec*p.csx} ${ec*p.csy}) translate(-181 -598)">${g}</g>`}
function svgCao(p,ed=1.6){let g=semSombra(semSvg(dog(p.dexpr))),n=0;
 g=g.replace(/<path d="M236 170[^>]*>/g,m=>m.replace('/>',` transform="rotate(${p.rabo.toFixed(1)} 236 170)"/>`));
 g=g.replace(/<rect x="(\d+)" y="232"/g,(m,x)=>{const a=p.corre*34*Math.sin(p.t*17+(n++%2?0:Math.PI));return`<rect transform="rotate(${a.toFixed(1)} ${+x+15} 236)" x="${x}" y="232"`});
 return`<g transform="translate(${p.dx} ${CHAO+30-p.dy}) rotate(${p.drot}) scale(${ed*p.dsx} ${ed*p.dsy}) translate(-150 -276)">${g}</g>`}
function svgFx(p){let s='';const e=p.estouro;
 if(e>0&&e<1.15)for(let i=0;i<16;i++){const a=i/16*6.283+rnd(i)*.3,v=520+420*rnd(i+40),k=outC(clamp(e/1.1)),x=560+Math.cos(a)*v*k,y=880+Math.sin(a)*v*.95*k+260*e*e,r=(26+26*rnd(i+9))*outBack(clamp(e/.2))*(1-seg(e,.7,1.15));
  if(r>1)s+=`<path d="${star(x,y,r)}" fill="${['#ffd23f','#ff5d73','#5ad1ff','#ffffff'][i%4]}" stroke="${K}" stroke-width="${Math.min(7,r/4).toFixed(1)}" stroke-linejoin="round" transform="rotate(${(e*160*(i%2?1:-1)).toFixed(0)} ${x} ${y})"/>`}
 for(const[a,x]of p.poeira)if(a>0&&a<.5)for(const s1 of[-1,1])for(let j=0;j<3;j++){const k=outC(a/.5);s+=`<circle cx="${x+s1*(90+(70+j*55)*k)}" cy="${CHAO+10-j*16*k}" r="${(30-j*6)*(1-a/.5)}" fill="#fff" stroke="${K}" stroke-width="6"/>`}
 return s}
function svgSombra(p,cor='#000',op=.24){const f=(x,h,r,y)=>`<ellipse cx="${x}" cy="${y}" rx="${r*(1-h/700)}" ry="${22*(1-h/700)}" fill="${cor}" opacity="${op*(1-h/600)}"/>`;return f(p.cx,p.cy,190,CHAO+6)+f(p.dx,p.dy,200,CHAO+34)}
const embrulha=(s,css='')=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920">${css?`<style>${css}</style>`:''}${s}</svg>`;
// parque sem o sol e a nuvem do topo (o título fica lá); eles voltam mais embaixo
const nuvemSvg=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M30 90 a30 30 0 0 1 4 -60 a46 46 0 0 1 84 -14 a36 36 0 0 1 58 22 a27 27 0 0 1 -4 52 z" fill="#ffffff" stroke="${K}" stroke-width="7" stroke-linejoin="round"/></g>`;
const fundoSvg=()=>semSvg(cenario('parque')).replace(/<circle cx="880" cy="260"[^>]*>/,'').replace(/<g transform="translate\(90 200\)[\s\S]*?<\/g>/,`<circle cx="905" cy="640" r="84" fill="#ffd23f" stroke="${K}" stroke-width="8"/>`+nuvemSvg(60,520,1.1)+nuvemSvg(560,470,.85));
// troca as cores de cada forma: f({tag,fill,stroke,i}) devolve atributos novos
function recolorir(svg,f){let i=0;return svg.replace(/<(rect|path|circle|ellipse)\b[^>]*?\/?>/g,m=>{const fill=(m.match(/\bfill="([^"]*)"/)||[])[1],stroke=(m.match(/\bstroke="([^"]*)"/)||[])[1],sw=+(m.match(/stroke-width="([^"]*)"/)||[])[1]||0;
 const r=f({fill,stroke,sw,i:i++,m})||{};let o=m;for(const k in r){o=o.replace(new RegExp(`\\s${k}="[^"]*"`),'');if(r[k]!=null)o=o.replace(/\/?>$/,` ${k}="${r[k]}"/>`)}return o})}
const hex=h=>{h=h.replace('#','');if(h.length===3)h=[...h].map(c=>c+c).join('');return[0,2,4].map(i=>parseInt(h.slice(i,i+2),16))};
const mix=(a,b,k)=>{const A=hex(a),B=hex(b);return'#'+A.map((v,i)=>Math.round(lerp(v,B[i],k)).toString(16).padStart(2,'0')).join('')};
