// Teste de estética "explicador plano": formas sem contorno, cores fortes no escuro, brilho, camadas com paralaxe, movimento suave.
let D=null;window.setup=d=>{D=d};
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,eo=t=>1-Math.pow(1-t,3),lerp=(a,b,t)=>a+(b-a)*t;
let sd=3;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
const ESTRELAS=Array.from({length:90},()=>[rnd()*1080,rnd()*1300,rnd()*2+.8,rnd()*6]);
const AR=Array.from({length:70},()=>{const a=rnd()*Math.PI*2,r=60+rnd()*300;return [a,r,7+rnd()*7,rnd()]});
const envAt=(i,t)=>{const a=D.env[i]||[],k=Math.floor(t),r=t-k;return (a[k]||0)*(1-r)+(a[k+1]||0)*r};
// grão de filme fixo
{const g=document.getElementById('grao').getContext('2d'),im=g.createImageData(540,960);for(let i=0;i<im.data.length;i+=4){const v=Math.random()*255;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=255}g.putImageData(im,0,0)}
const DEFS=`<defs>
<linearGradient id="ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0e2c"/><stop offset=".6" stop-color="#1b2466"/><stop offset="1" stop-color="#3a2a78"/></linearGradient>
<linearGradient id="nv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7180d6"/><stop offset="1" stop-color="#363f8f"/></linearGradient>
<linearGradient id="nv2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f5bb0"/><stop offset="1" stop-color="#262c6e"/></linearGradient>
<linearGradient id="m1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3c2f86"/><stop offset="1" stop-color="#21195a"/></linearGradient>
<linearGradient id="m2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f6f8b"/><stop offset="1" stop-color="#123f5c"/></linearGradient>
<linearGradient id="m3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a8f7a"/><stop offset="1" stop-color="#0d4f4a"/></linearGradient>
<radialGradient id="brilho"><stop offset="0" stop-color="#fff6b0" stop-opacity=".9"/><stop offset=".35" stop-color="#ffd84a" stop-opacity=".45"/><stop offset="1" stop-color="#ff9a2a" stop-opacity="0"/></radialGradient>
<radialGradient id="sol"><stop offset="0" stop-color="#fff3b0"/><stop offset=".6" stop-color="#ffb52e"/><stop offset="1" stop-color="#ff7a1a"/></radialGradient>
<radialGradient id="solg"><stop offset="0" stop-color="#ffb52e" stop-opacity=".6"/><stop offset="1" stop-color="#ff7a1a" stop-opacity="0"/></radialGradient>
<linearGradient id="termo" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ffb52e"/><stop offset=".6" stop-color="#ff5a3c"/><stop offset="1" stop-color="#ffffff"/></linearGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
<filter id="glow2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter></defs>`;
const nuvem=(x,y,s,id='nv')=>`<g transform="translate(${x} ${y}) scale(${s})"><circle cx="0" cy="40" r="90" fill="url(#${id})"/><circle cx="110" cy="0" r="120" fill="url(#${id})"/><circle cx="240" cy="40" r="95" fill="url(#${id})"/><rect x="-60" y="40" width="360" height="90" rx="45" fill="url(#${id})"/><circle cx="90" cy="-30" r="50" fill="#fff" opacity=".08"/></g>`;
const RAIO='M0 0 L-70 230 L10 230 L-80 470 L-30 470 L-110 680 L90 380 L10 380 L100 140 L30 140 Z';
// mini avatar plano de quem fala
function avatar(k,x,y,s,abre){const C={duda:['#f4bf8e','#e0557f','#3f7cf0'],vovo:['#f2c7a0','#e9e9ef','#3fbf8f']}[k];
 return `<g transform="translate(${x} ${y}) scale(${s})"><circle r="120" fill="#ffffff" opacity=".08"/><path d="M-80 120 Q0 40 80 120Z" fill="${C[2]}"/>
 ${k==='duda'?`<path d="M-62 -10 Q-70 -80 0 -82 Q70 -80 62 -10 L62 60 L-62 60Z" fill="${C[1]}"/>`:`<circle cx="0" cy="-74" r="26" fill="${C[1]}"/>`}
 <ellipse cx="0" cy="0" rx="52" ry="56" fill="${C[0]}"/><path d="M-54 -10 Q-50 -62 0 -60 Q50 -62 54 -10 Q30 -40 0 -36 Q-30 -40 -54 -10Z" fill="${C[1]}"/>
 <circle cx="-18" cy="4" r="6" fill="#1b1d3a"/><circle cx="18" cy="4" r="6" fill="#1b1d3a"/>${k==='vovo'?`<g fill="none" stroke="#e0b24a" stroke-width="4"><circle cx="-18" cy="4" r="15"/><circle cx="18" cy="4" r="15"/></g>`:''}
 <ellipse cx="0" cy="28" rx="${12+abre*4}" ry="${3+abre*12}" fill="#1b1d3a"/></g>`}
window.renderFrame=f=>{const t=D.timeline,c1=t.cenas[0],c2=t.cenas[1];let i=t.cenas.findIndex(c=>f>=c.inicio&&f<c.fim);if(i<0)i=t.cenas.findLastIndex(c=>c.inicio<=f);i=Math.max(0,i);const cena=t.cenas[i];
 const T=f/30,cam=ease(cl((f-c1.inicio)/(c1.fim-c1.inicio))),z=lerp(1,1.35,cam);// câmera aproxima do raio
 const ph=f%60,flash=ph<3?1:ph<6?.35:ph<9?.7:0;
 let s=`<svg viewBox="0 0 1080 1920" width="1080" height="1920">${DEFS}<rect width="1080" height="1920" fill="url(#ceu)"/>`;
 s+=ESTRELAS.map(([x,y,r,p])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#fff" opacity="${(.35+.35*Math.sin(T*1.5+p)).toFixed(2)}"/>`).join('');
 // camadas com paralaxe
 const par=(k)=>`translate(${(540-540*z*k/1)*0} 0)`;
 s+=`<g transform="translate(540 1100) scale(${lerp(1,1.08,cam)}) translate(-540 -1100)">`+nuvem(-120+T*6,560,1.1,'nv2')+nuvem(620-T*5,520,1.2,'nv2')+`</g>`;
 s+=`<g transform="translate(540 1500) scale(${lerp(1,1.04,cam)}) translate(-540 -1500)"><path d="M0 1480 Q200 1380 420 1450 T860 1420 T1080 1440 V1920 H0Z" fill="url(#m1)"/><path d="M0 1600 Q260 1520 560 1590 T1080 1560 V1920 H0Z" fill="url(#m2)"/><path d="M0 1730 Q300 1660 640 1720 T1080 1700 V1920 H0Z" fill="url(#m3)"/></g>`;
 // grupo principal (raio) com zoom
 s+=`<g transform="translate(540 1050) scale(${z}) translate(-540 -1050)">`+nuvem(250+Math.sin(T/2)*8,640,1.35)+`<g transform="translate(560 860)">
  <circle r="${260+flash*120}" fill="url(#brilho)" opacity="${(.25+flash*.75).toFixed(2)}"/>
  <path d="${RAIO}" fill="#ffe14d" filter="url(#glow)" opacity="${(.7+flash*.3).toFixed(2)}"/><path d="${RAIO}" fill="${flash?'#fffbe0':'#ffe676'}" opacity="${(.9+flash*.1).toFixed(2)}"/></g>`;
 // cena 2: ar se esticando, ondas de choque
 if(f>=c2.inicio-6){const q=f-c2.inicio;
  s+=AR.map(([a,r0,r,p])=>{const e=eo(cl(((q+p*20)%40)/40)),rr=r0+e*260;return `<circle cx="${(560+Math.cos(a)*rr).toFixed(1)}" cy="${(1120+Math.sin(a)*rr*.8).toFixed(1)}" r="${r}" fill="#8fd8ff" opacity="${(.85*(1-e)).toFixed(2)}"/>`}).join('');
  s+=[0,1,2].map(k=>{const e=((q/45)+k/3)%1;return `<ellipse cx="560" cy="1120" rx="${(80+e*620).toFixed(0)}" ry="${(60+e*480).toFixed(0)}" fill="none" stroke="#fff" stroke-width="${(14*(1-e)).toFixed(1)}" opacity="${(.8*(1-e)).toFixed(2)}"/>`}).join('');
  const bum=cl((q-20)/10),bs=bum?1+.25*Math.sin(Math.min(1,bum)*Math.PI):0;
  if(q>20)s+=`<text x="560" y="1560" text-anchor="middle" font-size="${(170*bs).toFixed(0)}" font-family="Arial, Helvetica, sans-serif" font-weight="900" font-weight="900" fill="#ffe14d" filter="url(#glow2)" opacity=".7">BUM!</text><text x="560" y="1560" text-anchor="middle" font-size="${(170*bs).toFixed(0)}" font-family="Arial, Helvetica, sans-serif" font-weight="900" font-weight="900" fill="#fff6c2">BUM!</text>`}
 s+=`</g>`;
 // cena 1: termômetro sobe até 30.000 °C, Sol para comparar
 if(f<c2.inicio+10){const q=f-c1.inicio,ap=cl((q-8)/12)*(1-cl((f-c2.inicio+10)/12)),sub=eo(cl((q-14)/50)),temp=Math.round(sub*30000);
  s+=`<g opacity="${ap.toFixed(2)}" transform="translate(${lerp(-200,0,eo(cl((q-8)/18))).toFixed(1)} 0)">
   <rect x="110" y="760" width="70" height="520" rx="35" fill="#ffffff" opacity=".15"/><rect x="122" y="${1268-480*sub}" width="46" height="${480*sub}" rx="23" fill="url(#termo)"/><circle cx="145" cy="1290" r="62" fill="#ff5a3c"/><circle cx="145" cy="1290" r="62" fill="#ff5a3c" filter="url(#glow2)" opacity=".7"/>
   <text x="220" y="${1290-480*sub}" font-size="64" font-family="Arial, Helvetica, sans-serif" font-weight="900" font-weight="900" fill="#fff">${temp.toLocaleString('pt-BR')} °C</text>
   <text x="220" y="${1290-480*sub+50}" font-size="34" font-family="Arial, Helvetica, sans-serif" font-weight="700" fill="#ffd8a8">raio</text></g>`;
  const sa=cl((q-40)/15)*(1-cl((f-c2.inicio+10)/12));
  s+=`<g opacity="${sa.toFixed(2)}" transform="translate(860 ${lerp(1500,1450,eo(cl((q-40)/15))).toFixed(1)})"><circle r="150" fill="url(#solg)"/><circle r="80" fill="url(#sol)"/>
   <text y="150" text-anchor="middle" font-size="40" font-family="Arial, Helvetica, sans-serif" font-weight="900" fill="#fff">Sol: 5.500 °C</text><text y="194" text-anchor="middle" font-size="30" font-family="Arial, Helvetica, sans-serif" font-weight="700" fill="#ffd8a8">(superfície)</text></g>`}
 // avatar de quem fala
 const fal=f<cena.fim,ab=fal?cl(envAt(i,f-cena.inicio)*1.4):0;s+=avatar(cena.personagem,190,1690,1.45,ab);
 s+=`<rect width="1080" height="1920" fill="#fff" opacity="${(flash*.12).toFixed(3)}"/><rect width="1080" height="1920" fill="url(#ceu)" opacity="0"/></svg>`;
 document.getElementById('palco').innerHTML=s;document.getElementById('leg').textContent=cena.fala};
window.pronto=true;
