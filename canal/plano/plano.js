// Motor do estilo plano: cenários animados que explicam, família feijãozinho, transição em íris, legenda.
// Usa estilo.js. Interface igual à de cena.js: window.setup, window.renderFrame(f), window.renderCapa().
let D=null,B=[];
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sst=t=>t*t*(3-2*t),eOut=t=>1-Math.pow(1-cl(t),3);
const back=x=>{x=cl(x);if(x<=0)return 0.0001;const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const EXPL=['rochas','rio','evapora','sal'],CAPA=12;
function blocos(cenas){const out=[];cenas.forEach((c,i)=>{let b=out.at(-1);
 if(!b||b.cenario!==c.cenario){b={cenario:c.cenario,ini:i,fimCena:i,elenco:[],idx:out.length};out.push(b)}
 b.fimCena=i;if(!b.elenco.includes(c.personagem)&&b.elenco.length<3)b.elenco.push(c.personagem)});
 return out.map(b=>({...b,inicio:cenas[b.ini].inicio,fim:cenas[b.fimCena].fim}))}
window.setup=d=>{D=d;D.envS=(d.envelopes||[]).map(e=>{let p=0;return e.map(v=>p=v>p?p+(v-p)*.6:p*.75)});B=d.timeline?blocos(d.timeline.cenas):[];ruido()};
const envAt=(i,t)=>{const a=D.envS[i]||[],k=Math.floor(t),r=t-k;return (a[k]||0)*(1-r)+(a[k+1]||0)*r};
function ruido(){const c=document.getElementById('grao');if(!c)return;const x=c.getContext('2d'),im=x.createImageData(c.width,c.height);
 for(let i=0;i<im.data.length;i+=4){const v=Math.random()*255;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=255}x.putImageData(im,0,0)}

// ---------- peças de cenário ----------
const DEFS=`<defs><linearGradient id="ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d0a2e"/><stop offset=".5" stop-color="#2b1466"/><stop offset="1" stop-color="#6a1f7a"/></linearGradient>
<linearGradient id="ceu2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e1460"/><stop offset=".45" stop-color="#7a2a8a"/><stop offset=".75" stop-color="#ff5a7a"/><stop offset="1" stop-color="#ffb35a"/></linearGradient>
<linearGradient id="chuva" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f1a40"/><stop offset=".6" stop-color="#23407a"/><stop offset="1" stop-color="#3a5f9a"/></linearGradient>
<linearGradient id="dia" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a3fb0"/><stop offset=".55" stop-color="#3f8ae8"/><stop offset="1" stop-color="#9fe0ff"/></linearGradient>
<linearGradient id="quente" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2a9a"/><stop offset=".5" stop-color="#e0507a"/><stop offset="1" stop-color="#ffc46a"/></linearGradient>
<radialGradient id="gl"><stop offset="0" stop-color="#e8fbff" stop-opacity="1"/><stop offset=".25" stop-color="#6fe0ff" stop-opacity=".55"/><stop offset="1" stop-color="#6fe0ff" stop-opacity="0"/></radialGradient>
<radialGradient id="neb"><stop offset="0" stop-color="#ff4fa8" stop-opacity=".35"/><stop offset="1" stop-color="#ff4fa8" stop-opacity="0"/></radialGradient>
<radialGradient id="neb2"><stop offset="0" stop-color="#4f7bff" stop-opacity=".35"/><stop offset="1" stop-color="#4f7bff" stop-opacity="0"/></radialGradient>
<radialGradient id="solg"><stop offset="0" stop-color="#fff0a0" stop-opacity="1"/><stop offset=".3" stop-color="#ffb05a" stop-opacity=".6"/><stop offset="1" stop-color="#ff6a7a" stop-opacity="0"/></radialGradient>
<radialGradient id="refl" cx=".5" cy="0" r=".6"><stop offset="0" stop-color="#7fe6ff" stop-opacity=".5"/><stop offset="1" stop-color="#7fe6ff" stop-opacity="0"/></radialGradient>
<filter id="bl"><feGaussianBlur stdDeviation="14"/></filter></defs>`;
const onda=(y,a,fase,t=0,n=12)=>{const sh=Math.sin(t*1.6+y)*24;let d=`M${-80+sh} ${y}`;const w=1240/n;
 for(let i=0;i<n;i++)d+=` Q${-80+sh+i*w+w/2} ${y+((i+fase)%2?-a:a)} ${-80+sh+(i+1)*w} ${y}`;return d+` V1940 H-80Z`};
const cristal=(x,y,s,rot)=>`<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s})">
 <path d="M-62 -40 L-20 -82 L60 -70 L72 30 L30 78 L-56 62Z" fill="#bff0ff"/><path d="M-20 -82 L60 -70 L20 -20 L-62 -40Z" fill="#ffffff"/><path d="M60 -70 L72 30 L30 78 L20 -20Z" fill="#6fc4ee"/><path d="M-62 -40 L20 -20 L30 78 L-56 62Z" fill="#a8e6ff"/>
 <path d="M20 -20 L30 78 L-56 62Z" fill="#8fd6f6"/><path d="M-50 -36 L-22 -70 L-8 -66 L-40 -30Z" fill="#fff" opacity=".9"/></g>`;
const grao=(x,y,s=1,op=1)=>`<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${s.toFixed(3)})" opacity="${op.toFixed(2)}"><path d="M-9 -9 H9 V9 H-9Z" fill="#e8fbff"/><path d="M-9 -9 H9 L4 -4 H-4Z" fill="#fff"/><path d="M9 -9 V9 L4 4 V-4Z" fill="#9fd8f0"/></g>`;
const rng=seed=>{let s=seed;return ()=>(s=(s*16807)%2147483647)/2147483647};
function etiqueta(x,y,txt,t,{ini=0,cor='#ffe14d',tam=44,ancora='start'}={}){const p=back((t-ini)/.4);if(t<ini)return '';
 const w=txt.length*tam*.66+56,x0=ancora==='middle'?x-w/2:x;
 return `<g transform="translate(${x0+w/2} ${y}) scale(${p}) translate(${-w/2} 0)"><rect x="0" y="${-tam*.95}" width="${w}" height="${tam*1.55}" rx="${tam*.77}" fill="#120a30" opacity=".78"/>
 <text x="${w/2}" y="${tam*.2}" text-anchor="middle" font-weight="800" font-size="${tam}" fill="${cor}">${txt}</text></g>`}
const seta=(x1,y1,x2,y2,t,ini=0)=>{if(t<ini)return '';const p=eOut((t-ini)/.4),xe=x1+(x2-x1)*p,ye=y1+(y2-y1)*p,a=Math.atan2(ye-y1,xe-x1)*180/Math.PI;
 return `<g><line x1="${x1}" y1="${y1}" x2="${xe}" y2="${ye}" stroke="#ffe14d" stroke-width="10" stroke-linecap="round"/><path d="M0 -18 L30 0 L0 18Z" fill="#ffe14d" transform="translate(${xe} ${ye}) rotate(${a})"/></g>`};
const nuvem=(x,y,s,P=['#eef2ff','#aab4e0','#ffffff'])=>tri(`M${x-150*s} ${y} Q${x-170*s} ${y-70*s} ${x-95*s} ${y-80*s} Q${x-70*s} ${y-150*s} ${x+5*s} ${y-128*s} Q${x+60*s} ${y-175*s} ${x+110*s} ${y-105*s} Q${x+175*s} ${y-100*s} ${x+160*s} ${y}Z`,P,{s:16*s,l:10*s});

const CEN={
 praia(t,k,ts,n=false){return `<rect width="1080" height="1920" fill="url(#${n?'ceu':'ceu2'})"/>${pintas(60,0,0,1080,700,'#fff',.6,1.2,3,7)}${brilho4(860,240,14*(.6+.4*Math.abs(Math.sin(t*2))))}${brilho4(150,380,10*(.6+.4*Math.abs(Math.sin(t*2.6+1))))}
 <circle cx="560" cy="1060" r="${420+Math.sin(t*1.5)*25}" fill="url(#${n?'gl':'solg'})" opacity="${n?.45:1}"/>${tri(elip(560,1060,120,120),n?['#f4f1ff','#b8b4e0','#ffffff']:['#ffd45a','#ff8a3a','#fff4b0'],{s:22,l:14})}
 ${tri('M560 1190 Q700 1040 840 1150 Q900 1090 980 1180 L980 1200 L560 1200Z',['#6a2a8a','#4a1a6e','#9a4ab0'],{s:10})}
 ${tri(onda(1190,10,0,t,16),['#6a3aa8','#4a2480','#9a6ae0'],{s:0,l:7})}<rect x="120" y="1200" width="360" height="160" fill="#ffd07a" opacity=".25"/>${tri(onda(1280,14,1,t,14),['#4a4ab8','#2f2f8a','#7a7ae8'],{s:0,l:8})}${tri(onda(1360,16,0,t,12),['#3a5fc8','#24409a','#6a90f0'],{s:0,l:9})}
 <path d="M-20 ${1395+Math.sin(t*1.2)*6} Q200 1375 420 1392 T860 1386 T1100 1396" stroke="#fff" stroke-width="10" fill="none" opacity=".7" stroke-linecap="round"/>
 ${tri('M-20 1420 Q540 1370 1100 1420 V1940 H-20Z',n?['#9a8ac0','#6a5a98','#c0b0e8']:['#f6c07a','#d8905a','#ffe2a8'],{s:0,l:16})}${pintas(120,0,1430,1080,490,'#b8703a',.3,2,6,3)}${pintas(40,0,1430,1080,490,'#fff',.35,1.5,3,11)}
 ${tri('M95 1560 L150 1190 L162 1190 L112 1560Z',['#f4eefc','#b8b0d0','#fff'],{s:4})}${tri('M-20 1250 Q156 1100 332 1250 Q290 1230 250 1252 Q210 1228 156 1252 Q102 1228 62 1252 Q22 1230 -20 1250Z',['#ff4f7a','#c02a64','#ff9ab0'],{s:18,l:10})}`},
 rochas(t){const r=rng(3);let chuva='';for(let i=0;i<46;i++){const x=(i*97+r()*40)%1100-10,y=600+((t*1100+i*173)%900);chuva+=`<line x1="${x}" y1="${y}" x2="${x-14}" y2="${y+46}" stroke="#9fe8ff" stroke-width="5" stroke-linecap="round" opacity=".7"/>`}
  const monte='M-40 1560 L230 930 L400 1120 L640 800 L930 1180 L1120 1020 L1120 1560Z',pts=[[230,1000],[300,1120],[160,1180],[620,900],[560,1060],[700,1020],[640,1200],[900,1200],[1000,1120],[420,1250],[780,1300],[260,1330]];
  let sai='';pts.forEach(([x,y],i)=>{for(let k=0;k<2;k++){const u=(t*.32+i*.083+k*.5)%1,ex=x+(540-x)*.25,yy=y+(1585-y)*u;sai+=grao(x+(ex-x)*u+Math.sin(u*9+i)*8,yy,.8,sst(cl(u*5))*(1-cl((u-.85)*7)))}});
  let corre='';for(let i=0;i<16;i++){const u=(t*.15+i/16)%1;corre+=grao(-40+u*1160,1600+Math.sin(u*20+t*3)*6,.7,.9)}
  return `<rect width="1080" height="1920" fill="url(#chuva)"/>${bokeh(10,0,300,1080,800,'#7fb2ff',12)}${chuva}
  ${nuvem(330,640,1.5,['#8a9ac8','#5a6aa0','#b8c4ec'])}${nuvem(800,600,1.25,['#8a9ac8','#5a6aa0','#b8c4ec'])}
  ${tri(monte,['#7a6a9a','#4e4270','#a898c8'],{s:30,l:14})}${recorte(monte,'#7fe6ff',12,.6)}${pintas(40,0,900,1080,600,'#3a2e5a',.25,4,12,6)}
  ${pts.map(([x,y],i)=>`<g transform="translate(${x} ${y}) rotate(${i*23})">${brilho4(0,0,14+5*Math.abs(Math.sin(t*3+i)),'#e8fbff',.95)}</g>`).join('')}${sai}
  ${tri('M-20 1560 H1100 V1940 H-20Z',['#3a2e5a','#241a40','#5a4a80'],{s:0,l:14})}<path d="M-20 1600 Q300 1580 540 1605 T1100 1595" stroke="#2f6ad8" stroke-width="44" fill="none"/><path d="M-20 1592 Q300 1572 540 1597 T1100 1587" stroke="#6fb2ff" stroke-width="12" fill="none" opacity=".8"/>${corre}
  ${etiqueta(600,770,'chuva',t,{ini:.5,cor:'#9fe8ff'})}${etiqueta(40,1400,'sal das pedras',t,{ini:1.6})}${seta(250,1350,300,1170,t,1.9)}`},
 rio(t){const px=u=>300+u*260+150*Math.sin(u*6.5),py=u=>860+u*600;let d=`M${px(0)} ${py(0)}`;for(let u=.02;u<=1.001;u+=.02)d+=` L${px(u).toFixed(1)} ${py(u).toFixed(1)}`;
  let gr='';for(let i=0;i<14;i++){const u=(t*.16+i/14)%1;gr+=grao(px(u)+Math.sin(i*3)*10,py(u),.75,sst(cl(u*6)))}
  const nm=Math.round(25+t*20),r=rng(9);let mar='';for(let i=0;i<Math.min(nm,140);i++){const x=r()*1080,y=1500+r()*400;mar+=grao(x,y+Math.sin(t*2+i)*5,.55,.85)}
  return `<rect width="1080" height="1920" fill="url(#dia)"/>${nuvem(220,480,.8)}${nuvem(820,560+Math.sin(t)*6,1)}
  ${tri('M-40 900 L180 640 L330 780 L520 600 L760 820 L960 660 L1120 800 L1120 920 H-40Z',['#6a5ab8','#4a3a90','#9a8ae0'],{s:20,l:10})}${tri('M180 640 L240 700 L200 720 L150 680Z M520 600 L590 670 L540 690 L480 650Z',['#ffffff','#c8c4e8','#fff'],{s:4})}
  ${tri('M-40 880 Q540 820 1120 880 V1520 H-40Z',['#3fbf6f','#25875a','#7fe8a0'],{s:0,l:16})}${pintas(50,0,900,1080,600,'#22805a',.3,4,10,4)}
  ${[[120,1080],[860,1000],[920,1300],[180,1350],[760,1180]].map(([x,y])=>tri(elip(x,y,46,40),['#2f9a5a','#1d6a40','#5fd08a'],{s:10})).join('')}
  <path d="${d}" stroke="#1f4fb8" stroke-width="84" fill="none" stroke-linecap="round"/><path d="${d}" stroke="#4fa8ff" stroke-width="62" fill="none" stroke-linecap="round"/>
  <path d="${d}" stroke="#bfe8ff" stroke-width="7" fill="none" stroke-dasharray="40 70" stroke-dashoffset="${-t*160}" opacity=".8"/>${gr}
  ${tri(onda(1500,16,0,t),['#2a5fd0','#18409a','#5a8af0'],{s:0,l:10})}${mar}
  ${etiqueta(560,1080,'rio: pouco sal',t,{ini:.6})}${etiqueta(40,1640,'mar: o sal se junta',t,{ini:2})}`},
 evapora(t){const r=rng(5);let vap='';for(let i=0;i<8;i++){const p=(t*.3+i/8)%1,x=110+i*120+Math.sin(i*2)*20,y=1260-p*700,op=Math.sin(Math.PI*p)*.85;
   vap+=`<path d="M${x} ${y} q-26 -40 0 -80 q26 -40 0 -80" stroke="#e8fbff" stroke-width="14" fill="none" stroke-linecap="round" opacity="${op.toFixed(2)}"/><path d="M${x+40} ${y-30} q-8 14 0 22 q8 -8 0 -22Z" fill="#8fd8ff" opacity="${op.toFixed(2)}"/>`}
  let sal='';const n=Math.round(30+t*22);for(let i=0;i<Math.min(n,160);i++){const x=r()*1080,y=1330+r()*560;sal+=grao(x,y+Math.sin(t*2+i)*6,.6+r()*.3,.9)}
  return `<rect width="1080" height="1920" fill="url(#quente)"/><circle cx="800" cy="640" r="${330+Math.sin(t*2)*18}" fill="url(#solg)"/>
  <g transform="rotate(${t*12} 800 640)">${Array.from({length:12},(_,i)=>`<path d="M800 640 L${800+420*Math.cos(i*Math.PI/6-.06)} ${640+420*Math.sin(i*Math.PI/6-.06)} L${800+420*Math.cos(i*Math.PI/6+.06)} ${640+420*Math.sin(i*Math.PI/6+.06)}Z" fill="#fff0a0" opacity=".18"/>`).join('')}</g>
  ${tri(elip(800,640,130,130),['#ffd45a','#ff8a3a','#fff4b0'],{s:24,l:14})}${vap}
  ${tri(onda(1300,16,0,t),['#2a5fd0','#18409a','#5a8af0'],{s:0,l:10})}${tri(onda(1420,20,1,t),['#1f4fb8','#123a96','#4f88f0'],{s:0,l:10})}${sal}
  ${etiqueta(60,700,'a água sobe',t,{ini:.5,cor:'#9fe8ff'})}${seta(40,860,40,640,t,.9)}${etiqueta(40,1480,'o sal fica',t,{ini:1.8})}${etiqueta(540,1200,'há milhões de anos',t,{ini:3.2,ancora:'middle',tam:50})}`},
 sal(t,k,ts){const r=rng(2),chao=1650,nivel=k>0?eOut((ts-.3)/3.2)*840:0,pilha=k===0?eOut(ts/2.5)*480:Math.max(0,480*(1-ts/1.2));
  const pred=`${tri('M560 1050 H760 V1650 H560Z',['#6a7ae0','#4a52b0','#9aa8ff'],{s:18,l:10})}${Array.from({length:20},(_,i)=>`<rect x="585" y="${1072+i*29}" width="40" height="14" fill="#ffe9a0" opacity="${(i*7)%3?'.85':'.35'}"/><rect x="640" y="${1072+i*29}" width="40" height="14" fill="#ffe9a0" opacity="${(i*5)%4?'.8':'.3'}"/><rect x="695" y="${1072+i*29}" width="40" height="14" fill="#ffe9a0" opacity=".7"/>`).join('')}`;
  let cam='';if(nivel>1){cam=`<g opacity=".86"><path d="M-20 ${chao-nivel} Q270 ${chao-nivel-16} 540 ${chao-nivel} T1100 ${chao-nivel} V1940 H-20Z" fill="#eaf8ff"/><path d="M-20 ${chao-nivel} Q270 ${chao-nivel-16} 540 ${chao-nivel} T1100 ${chao-nivel} V${chao-nivel+26} H-20Z" fill="#ffffff"/>${pintas(70,0,chao-nivel+20,1080,nivel,'#9fd8f0',.6,3,9,8)}</g>`;
   for(let i=0;i<10;i++)cam+=brilho4(60+i*105,chao-nivel+30+((i*53)%Math.max(30,nivel-40)),10+6*Math.abs(Math.sin(t*3+i)),'#fff',.9)}
  const pil=pilha>1?`${tri(`M${540-pilha*.9} ${chao} Q540 ${chao-pilha*1.25} ${540+pilha*.9} ${chao}Z`,['#eaf8ff','#a8d8f0','#ffffff'],{s:20,l:10})}${Array.from({length:8},(_,i)=>brilho4(540+(i-3.5)*pilha*.18,chao-pilha*(.2+.08*(i%4)),8+4*Math.abs(Math.sin(t*3+i)),'#fff',.9)).join('')}`:'';
  return `<rect width="1080" height="1920" fill="url(#dia)"/>${nuvem(250+t*14,520,.9)}${nuvem(840-t*10,700,.7)}
  ${tri('M-40 1660 Q300 1610 600 1650 T1120 1640 V1940 H-40Z',['#3fbf6f','#25875a','#7fe8a0'],{s:0,l:14})}<rect x="0" y="1720" width="1080" height="200" fill="#7a4a3a"/>${pintas(40,0,1730,1080,190,'#4a2a20',.4,4,10,7)}
  ${[[120,1650],[300,1660],[880,1650]].map(([x,y])=>tri(`M${x-50} ${y} V${y-70} L${x} ${y-120} L${x+50} ${y-70} V${y}Z`,['#ff8a6a','#c8583a','#ffb89a'],{s:10})).join('')}
  ${[[200,1650],[960,1640]].map(([x,y])=>tri(elip(x,y-130,60,70),['#2f9a5a','#1d6a40','#5fd08a'],{s:12})+`<rect x="${x-10}" y="${y-70}" width="20" height="70" fill="#6a3a1c"/>`).join('')}
  ${pred}${pil}${cam}
  ${k===0?etiqueta(540,1080,'montanha de sal?',t,{ini:1,ancora:'middle'}):''}${k>0?etiqueta(560,1000,'40 andares',t,{ini:.4,cor:'#fff'}):''}
  ${k>0&&nivel>800?`<g opacity="${cl((ts-3.4)*4)}"><line x1="80" y1="${chao}" x2="80" y2="${chao-nivel}" stroke="#ffe14d" stroke-width="8"/><line x1="56" y1="${chao-nivel}" x2="104" y2="${chao-nivel}" stroke="#ffe14d" stroke-width="8"/></g>${etiqueta(120,chao-nivel-60,'166 metros de sal!',t,{ini:t-ts+3.4,tam:50})}`:''}`}};
function capaSvg(t,l1,l2,ator){const fs=s=>Math.min(150,980/(s.length*.74));
 return `${DEFS}<rect width="1080" height="1920" fill="url(#ceu)"/><circle cx="200" cy="520" r="420" fill="url(#neb)"/><circle cx="900" cy="300" r="380" fill="url(#neb2)"/>${pintas(120,0,0,1080,1250,'#fff',.7,1.2,3.2,5)}${bokeh(14,0,200,1080,900,'#ff8ad0',8)}
 <circle cx="560" cy="860" r="560" fill="url(#gl)" opacity=".75"/><g transform="translate(0 ${Math.sin(t*1.3)*12})"><g filter="url(#bl)" opacity=".8">${cristal(560,880,2.9*back(t/.45),-10+Math.sin(t)*3)}</g>${cristal(560,880,2.9*back(t/.45),-10+Math.sin(t)*3)}${cristal(300,1120,1.4*back((t-.2)/.45),18)}${cristal(820,1140,1.6*back((t-.3)/.45),-24)}${cristal(660,1230,.9*back((t-.4)/.45),40)}</g>
 ${Array.from({length:26},(_,i)=>brilho4(260+(i*137)%560,560+(i*89)%640,(6+(i%4)*4)*(.4+.6*Math.abs(Math.sin(t*2.2+i))),'#e8fbff',.9)).join('')}
 ${tri(onda(1250,18,0,t),['#2a3fc0','#18268a','#5a70f0'],{s:0,l:9})}<rect x="0" y="1262" width="1080" height="80" fill="url(#refl)"/>${tri(onda(1360,22,1,t),['#1f55c8','#123a96','#4f88f0'],{s:0,l:10})}${tri(onda(1500,26,0,t),['#1a3fa8','#0f2a7a','#3f6fe0'],{s:0,l:11})}
 <g transform="translate(0 ${Math.sin(t*2)*10}) rotate(${Math.sin(t*2)*2} 220 1520)"><g transform="translate(210 1520) scale(.55)">${ator}</g>${tri('M40 1480 L400 1480 L350 1585 L90 1585Z',['#ff5a3c','#b8302a','#ff9a6a'],{s:16,l:9})}${recorte('M40 1480 L400 1480 L350 1585 L90 1585Z','#7fe6ff',10,.7)}</g>
 ${tri(onda(1560,26,1,t),['#1a3fa8','#0f2a7a','#3f6fe0'],{s:0,l:11})}${tri(onda(1700,30,0,t),['#122e86','#0a1d5e','#2f58c8'],{s:0,l:12})}
 <g transform="translate(${905+Math.sin(t*5)*14} ${600-Math.sin(t*5)*14}) rotate(140) scale(${back((t-.5)/.4)})"><path d="M0 -30 L120 -30 L120 -70 L210 0 L120 70 L120 30 L0 30Z" fill="#ff2f4f"/><path d="M0 10 L120 10 L120 30 L0 30Z M120 30 L120 70 L210 0 L175 0Z" fill="#c01f3a"/></g>
 <text x="540" y="250" text-anchor="middle" font-weight="900" font-size="${fs(l1)}" fill="#fff" style="paint-order:stroke" stroke="#120a30" stroke-width="16">${l1}</text>
 <text x="540" y="${250+fs(l2)*1.02}" text-anchor="middle" font-weight="900" font-size="${fs(l2)}" fill="#ffe14d" style="paint-order:stroke" stroke="#120a30" stroke-width="16">${l2}</text>`}

// ---------- elenco ----------
const EXP={normal:'normal',risada:'risada',choque:'choque',duvida:'duvida',convencido:'convencido',pensando:'duvida',estrela:'choque',medo:'choque',raiva:'normal',triste:'normal',choro:'normal'};
const BRACO={normal:[20,-20],risada:[40,-40],choque:[150,-150],duvida:[25,-120],convencido:[15,-70],pensando:[20,-135],estrela:[155,-155],medo:[120,-120],raiva:[-20,20]};
const REACAO={choque:'choque',risada:'risada',medo:'choque',estrela:'risada',convencido:'duvida'};
const CAPAS={mar:capaSvg};
const LUZ={praia:'#ffb06a',rochas:'#7fe6ff',rio:'#bfffd8',evapora:'#ffd07a',sal:'#bff0ff'};
const SLOTS={1:[540],2:[330,770],3:[200,540,880]},ESC={1:1.2,2:1.08,3:.9};
function ator(k,o){return k==='pipoca'?cao(o):pessoa(k,o)}
function estado(f){const t=D.timeline;if(f>=t.loop.inicio)return null;let i=t.cenas.findIndex(c=>f>=c.inicio&&f<c.fim);const falando=i>=0;
 if(i<0)i=t.cenas.findLastIndex(c=>c.inicio<=f);if(i<0)i=0;return {c:t.cenas[i],i,falando}}
function membro(k,j,n,f,{c,i,falando},b,expl){const fala=k===c.personagem,ts=f-c.inicio,ph=j*2.1;
 const x=expl?880:SLOTS[n][j],xFala=expl?880:SLOTS[n][b.elenco.indexOf(c.personagem)];
 const olhar=fala?(expl?-.5:(n>1?(x<540?.6:-.6):0)):cl(xFala-x,-1,1);
 const exO=fala?c.expressao:(ts>6&&REACAO[c.expressao])||'normal',expr=EXP[exO]||'normal';
 const env=fala&&falando?envAt(i,ts):0,abre=exO==='estrela'&&fala?Math.max(.62,env):env;
 const pz=(f+45+j*23)%(83+j*11),pisca=pz<1.5?.05:pz<3?.5:1;
 const [b1,b2]=BRACO[exO]||BRACO.normal,up=Math.abs(b1)>90,amp=fala&&falando?(up?10:26):3;
 const bE=b1+amp*Math.sin(f/6+ph),bD=b2-amp*Math.sin(f/5+1.3+ph);
 let cab=fala&&falando?4*Math.sin(f/10+ph):2*Math.sin(f/18+ph)+olhar*3;if(exO==='duvida'||exO==='pensando')cab+=-8;
 let dx=0,dy=0,rot=1.2*Math.sin(f/14+ph),sx=1,sy=1+0.012*Math.sin(f/9+ph);
 if(fala&&falando){rot=2.5*Math.sin(f/8+ph);dy=-Math.abs(Math.sin(f/5))*10*(.4+env)}
 if(fala&&['choque','estrela','medo'].includes(exO)){if(ts<4){const q=Math.sin(Math.PI*ts/8);sy=1-.1*q;sx=1+.07*q}
  else if(ts<18){const u=(ts-4)/14;dy-=150*Math.sin(Math.PI*u);sy=1+.08*Math.sin(Math.PI*u);sx=1-.05*Math.sin(Math.PI*u)}
  else if(ts<24){const q=Math.sin(Math.PI*(ts-18)/6);sy=1-.12*q;sx=1+.1*q}}
 if(expr==='risada')dy-=Math.abs(Math.sin(f/2.6))*(fala?16:8);
 const ent=expl?(i>b.ini&&b.elenco.length>1&&ts<10&&D.timeline.cenas[i-1].personagem!==k?back(ts/10):back((f-b.inicio)/10)):back((f-b.inicio-j*3)/10);
 const e=(expl?.62:ESC[n])*(k==='pipoca'?.95:1)*ent,pe=expl?1880:1790;
 const o={expr,abre,pisca,olhar,cab,bE,bD,luz:LUZ[b.cenario]||'#7fe6ff',rabo:Math.sin(f/(fala?2.2:4))*(fala?24:12)};
 return `<g transform="translate(${(x+dx).toFixed(1)} ${(pe+dy).toFixed(1)}) rotate(${rot.toFixed(2)}) scale(${(e*sx).toFixed(4)} ${(e*sy).toFixed(4)})">${ator(k,o)}</g>`}
// legenda em pedaços de no máximo ~2 linhas, trocando conforme o tempo da fala
function pedacos(txt){const fr=txt.match(/[^.!?]+[.!?]*/g).map(s=>s.trim()).filter(Boolean),out=[];
 for(const s of fr){if(s.length<=58){out.push(s);continue}const v=s.split(/(?<=,)\s+/);let cur='';for(const w of v){if(cur&&(cur+' '+w).length>58){out.push(cur);cur=w}else cur=cur?cur+' '+w:w}
  if(cur.length>58){const ws=cur.split(' '),m=Math.ceil(ws.length/2);out.push(ws.slice(0,m).join(' '),ws.slice(m).join(' '))}else out.push(cur)}
 const junta=[];for(const s of out){const u=junta.at(-1);if(u&&(u+' '+s).length<=46)junta[junta.length-1]=u+' '+s;else junta.push(s)}return junta}
function legenda(txt,u){const ps=pedacos(txt),tot=ps.reduce((a,s)=>a+s.length,0);let acc=0,k=ps.length-1;for(let j=0;j<ps.length;j++){acc+=ps[j].length;if(u*tot<acc){k=j;break}}txt=ps[k];
 return `<div id="leg" class="txt">${txt.replace(/\b([A-ZÀ-Ú]{2,})\b/g,'<span class="dest">$1</span>')}</div>`}
// íris: fecha antes de cada troca de cenário e abre depois
function iris(f){const t=D.timeline,cortes=[CAPA,...B.slice(1).map(b=>b.inicio),t.loop.inicio];let r=2400;
 for(const k of cortes){const d=f-k;if(d>-7&&d<0)r=Math.min(r,2400*Math.pow(-d/7,1.6));else if(d>=0&&d<11)r=Math.min(r,40+2360*Math.pow(d/11,2))}
 return r<2400?`<svg style="position:absolute;inset:0;z-index:5" width="1080" height="1920"><defs><mask id="iris"><rect width="1080" height="1920" fill="#fff"/><circle cx="540" cy="900" r="${r.toFixed(1)}" fill="#000"/></mask></defs><rect width="1080" height="1920" fill="#120a30" mask="url(#iris)"/></svg>`:''}
function capaAtor(f){const c=D.roteiro.capa;return pessoa(c.personagem==='pipoca'?'caetano':c.personagem,{expr:EXP[c.expressao]||'choque',bE:160+Math.sin(f/3)*12,bD:-160-Math.sin(f/3+1)*12,olhar:.7,dy:-Math.abs(Math.sin(f/7))*30})}
window.renderFrame=f=>{const p=document.getElementById('palco'),cap=D.roteiro.capa,g=document.getElementById('grao');if(g)g.style.transform=`translate(${(f*37)%9-4}px,${(f*53)%9-4}px)`;
 const st=estado(f);
 if(f<CAPA||!st){const t=f<CAPA?2+f/30:2+(f-D.timeline.loop.inicio)/30;p.innerHTML=`<svg width="1080" height="1920" viewBox="0 0 1080 1920">${(CAPAS[cap.fundo]||capaSvg)(t,cap.linha1,cap.linha2,capaAtor(f))}</svg>`+iris(f);return}
 const {c,i,falando}=st,b=B.find(b=>i>=b.ini&&i<=b.fimCena),expl=EXPL.includes(b.cenario),tb=(f-b.inicio)/30,kk=i-b.ini,ts=(f-c.inicio)/30;
 const elenco=expl?[c.personagem]:b.elenco,n=elenco.length;
 const atores=elenco.map((k,j)=>membro(k,j,n,f,st,b,expl)).join('');
 const prog=cl((f-b.inicio)/Math.max(1,b.fim-b.inicio)),fx=expl?540:SLOTS[n][Math.max(0,elenco.indexOf(c.personagem))];
 const forte=!expl&&['choque','estrela','medo'].includes(c.expressao)&&falando,ts2=f-c.inicio,tre=forte&&ts2>4&&ts2<20?Math.sin(ts2*2.3)*6*(1-(ts2-4)/16):0;
 const z=1+.035*prog+(expl?0:.04*sst(cl((f-c.inicio)/20))),cx=expl?540:fx,cy=expl?1000:1250;
 const fundo=(CEN[b.cenario]||CEN.praia)(tb,kk,ts);
 p.innerHTML=`<svg width="1080" height="1920" viewBox="0 0 1080 1920">${DEFS}<g transform="translate(${tre.toFixed(1)} ${(tre*.6).toFixed(1)}) translate(${cx} ${cy}) scale(${z.toFixed(4)}) translate(${-cx} ${-cy})">${fundo}${atores}</g>
 <rect width="1080" height="1920" fill="url(#vinh)" opacity=".0"/></svg>${legenda(c.fala,falando?cl((f-c.inicio)/Math.max(1,c.fim-c.inicio)):1)}${iris(f)}`};
window.renderCapa=()=>{const c=D.roteiro.capa;document.getElementById('palco').innerHTML=`<svg width="1080" height="1920" viewBox="0 0 1080 1920">${(CAPAS[c.fundo]||capaSvg)(3,c.linha1,c.linha2,capaAtor(0))}</svg>`};
