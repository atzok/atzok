// Cenários do episódio do vulcão no estilo plano: sala com TV ao vivo, corte da Terra, pressão e BUM, garrafa de refrigerante, lava.
const LV=['#ff7a2a','#d8401a','#ffc35a'],LV2=['#ffb03a','#ff6a1a','#ffe08a'],ROCHA=['#6a5470','#463650','#8e7896'],ROCHA2=['#4e3c58','#33263e','#6e5a7a'];
const VDEFS=`<defs><linearGradient id="noiteV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#120a30"/><stop offset=".6" stop-color="#3a1450"/><stop offset="1" stop-color="#8a2a4a"/></linearGradient>
<radialGradient id="brasa"><stop offset="0" stop-color="#ffd07a" stop-opacity=".9"/><stop offset=".35" stop-color="#ff6a2a" stop-opacity=".45"/><stop offset="1" stop-color="#ff3a2a" stop-opacity="0"/></radialGradient>
<linearGradient id="manto" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff7a2a"/><stop offset="1" stop-color="#b8201a"/></linearGradient>
<linearGradient id="paredeV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2a6a"/><stop offset="1" stop-color="#4a3a8a"/></linearGradient></defs>`;
const cone=(x,topo,base,w1,w2,P=ROCHA)=>tri(`M${x-w2} ${base} L${x-w1} ${topo} Q${x} ${topo-14} ${x+w1} ${topo} L${x+w2} ${base}Z`,P,{s:26,l:14});
function chafariz(x,y,t,n,alt,larg,seed=3){const r=rng(seed);let s='';for(let i=0;i<n;i++){const u=(t*.9+i/n)%1,a=(r()-.5)*larg,v=alt*(.6+r()*.5);
 s+=tri(elip(x+a*u*v*.9,y-v*u*1.6+u*u*v*1.3,(10+r()*14)*(1-u*.4),(10+r()*14)*(1-u*.4)),i%3?LV:LV2,{s:5,l:3})}return s}
function vulcaoTV(t,x,y,s){return `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-120" y="-90" width="240" height="180" fill="#1a1040"/><circle cx="0" cy="-10" r="120" fill="url(#brasa)"/>
 <path d="M-110 90 L-30 0 L30 0 L110 90Z" fill="#6a5470"/><path d="M-30 0 L30 0 L18 16 L-20 10Z" fill="#ff7a2a"/>${chafariz(0,0,t,10,60,1.2,5)}</g>`}
function rio(t,pts,w){let d=`M${pts[0][0]} ${pts[0][1]}`;for(let i=1;i<pts.length;i++)d+=` L${pts[i][0]} ${pts[i][1]}`;
 return `<path d="${d}" stroke="#d8401a" stroke-width="${w+10}" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="${eOut(t/2.5)*1400} 3000"/><path d="${d}" stroke="#ff7a2a" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="${eOut(t/2.5)*1400} 3000"/>
 <path d="${d}" stroke="#ffe08a" stroke-width="${w*.3}" fill="none" stroke-linecap="round" stroke-dasharray="30 60" stroke-dashoffset="${-t*110}" opacity="${cl(t-1)}"/>`}
const cenaDe=(nome,k)=>{const b=B.find(b=>b.cenario===nome);return D.timeline.cenas[b.ini+k]};
Object.assign(CEN,{
 sala(t){const fl=.8+.2*Math.sin(t*11)*Math.sin(t*5.3);return `${VDEFS}<rect width="1080" height="1920" fill="url(#paredeV)"/>${pintas(30,0,0,1080,1400,'#fff',.05,2,6,3)}
  ${tri(rret(80,420,300,360,20),['#3a2a7a','#2a1a5a','#5a4aa0'],{s:12})}<rect x="100" y="440" width="260" height="320" rx="12" fill="#120a30"/>${pintas(20,100,440,260,320,'#fff',.8,1.5,3,9)}<circle cx="290" cy="520" r="36" fill="#f4f1ff"/><circle cx="276" cy="510" r="34" fill="#120a30"/>
  <rect x="226" y="440" width="10" height="320" fill="#3a2a7a"/><rect x="100" y="595" width="260" height="10" fill="#3a2a7a"/>
  <circle cx="830" cy="700" r="${380*fl}" fill="url(#brasa)" opacity=".55"/>${tri(rret(640,560,380,270,26),['#2a2030','#150f1c','#4a3a50'],{s:12,l:8})}<g clip-path="url(#telaV)"><clipPath id="telaV"><rect x="662" y="580" width="336" height="230" rx="14"/></clipPath>${vulcaoTV(t,830,700,1.4)}</g>
  <g transform="translate(690 610)"><rect x="0" y="-22" width="118" height="40" rx="20" fill="#ff2f4f"/><text x="59" y="7" text-anchor="middle" font-weight="900" font-size="24" fill="#fff">AO VIVO</text></g>
  ${tri('M-20 1380 H1100 V1940 H-20Z',['#6a3a5a','#4a2440','#8a5a7a'],{s:0,l:14})}<rect x="0" y="1380" width="1080" height="14" fill="#2a1a3a" opacity=".5"/>${pintas(40,0,1400,1080,520,'#2a1030',.25,3,9,6)}
  ${tri('M-40 1240 Q-40 1150 40 1150 H520 Q600 1150 600 1240 V1420 H-40Z',['#3f7cf0','#2a4fb8','#7fb2ff'],{s:18,l:10})}${tri(rret(-60,1300,680,140,50),['#3f7cf0','#2a4fb8','#7fb2ff'],{s:16,l:10})}
  <ellipse cx="760" cy="1700" rx="420" ry="90" fill="#ff7a2a" opacity="${.12*fl}"/>`},
 corte(t,k,ts){const r=rng(7);let sobe='';for(let i=0;i<8;i++){const u=(t*.13+i/8)%1;sobe+=tri(elip(540+Math.sin(u*8+i)*(36-u*26),1760-u*560,18+i%3*7,18+i%3*7),i%2?LV:LV2,{s:5,l:3})}
  const cheio=k>0?eOut((ts-.5)/3):.15;
  return `${VDEFS}<rect width="1080" height="1920" fill="url(#noiteV)"/>${pintas(60,0,0,1080,700,'#fff',.6,1.2,3,5)}
  ${cone(540,700,940,70,330)}${tri('M-40 930 H1120 V1360 H-40Z',ROCHA2,{s:0,l:14})}${pintas(80,0,950,1080,400,'#2a1a30',.35,3,10,4)}
  ${tri('M-40 1100 Q300 1080 540 1110 T1120 1100 V1360 H-40Z',['#5a4466','#3e2c4a','#7a6488'],{s:0,l:10})}
  <rect x="-40" y="1350" width="1160" height="600" fill="url(#manto)"/>${tri('M-40 1350 Q270 1330 540 1352 T1120 1345 V1380 H-40Z',LV2,{s:0,l:6})}${pintas(40,0,1400,1080,500,'#ffe08a',.4,3,10,8)}
  <path d="M522 700 Q530 900 526 1130 H554 Q550 900 558 700Z" fill="#2a1020"/>
  ${tri(elip(540,1180,180,72),['#2a1020','#1a0a14','#4a2030'],{s:0,l:6})}<clipPath id="camV"><ellipse cx="540" cy="1180" rx="172" ry="64"/></clipPath><g clip-path="url(#camV)">${tri(`M360 ${1250-130*cheio} Q540 ${1236-130*cheio} 720 ${1250-130*cheio} V1260 H360Z`,LV,{s:0,l:8})}</g>${sobe}
  ${etiqueta(60,860,'superfície',t,{ini:.3,cor:'#fff',tam:40})}${etiqueta(40,1470,'rocha derretida = MAGMA',t,{ini:1,tam:40})}
  ${k>0?etiqueta(60,1040,'câmara de magma',t,{ini:t-ts+.8,tam:42})+seta(330,1060,390,1140,t,t-ts+1):''}${k>0?etiqueta(600,1290,'mais leve: sobe!',t,{ini:t-ts+2.2,cor:'#9fe8ff',tam:40}):''}`},
 pressao(t,k,ts){const c=cenaDe('pressao',k),dur=(c.fim-c.inicio)/30,bum=dur*.62,pr=cl(ts/bum),ex=ts>bum?ts-bum:0,sh=ex>0&&ex<.7?(1-ex/.7)*22:0,r=rng(11);
  let bol='';const nb=Math.round(5+pr*24);for(let i=0;i<nb;i++){const x=360+r()*360,y=1240+r()*240,rr=(8+r()*16)*(.6+pr*.8);bol+=`<circle cx="${x.toFixed(0)}" cy="${(y-((t*70+i*37)%50)).toFixed(0)}" r="${rr.toFixed(1)}" fill="#ffe08a" opacity=".35"/><circle cx="${x.toFixed(0)}" cy="${(y-((t*70+i*37)%50)).toFixed(0)}" r="${rr.toFixed(1)}" fill="none" stroke="#fff" stroke-width="4" opacity=".75"/>`}
  const ang=-120+pr*230+(pr>.85?Math.sin(t*40)*6:0),a=ang*Math.PI/180;
  return `${VDEFS}<g transform="translate(${(Math.sin(t*50)*sh).toFixed(1)} ${(Math.cos(t*43)*sh).toFixed(1)})"><rect x="-60" y="-60" width="1200" height="2040" fill="url(#noiteV)"/>${pintas(50,0,0,1080,700,'#fff',.6,1.2,3,5)}
  ${ex>0?`<circle cx="540" cy="760" r="${500*cl(ex*2)}" fill="url(#brasa)"/>${chafariz(540,760,ex,46,520,1.4,9)}`:''}${cone(540,760,1100,80,520)}${tri('M-60 1090 H1140 V1980 H-60Z',ROCHA2,{s:0,l:14})}
  <path d="M520 760 V1210 H560 V760Z" fill="#2a1020"/>${ex>0?`<rect x="520" y="${760+(1-cl(ex*5))*440}" width="40" height="${450-(1-cl(ex*5))*440}" fill="#ff7a2a"/>`:''}
  ${tri(elip(540,1370,260,170),['#2a1020','#1a0a14','#4a2030'],{s:0,l:8})}<ellipse cx="540" cy="1385" rx="240" ry="150" fill="url(#manto)" opacity="${.75+pr*.25}"/>${bol}</g>
  <g transform="translate(860 560)">${tri(elip(0,0,130,130),['#f4f1ff','#b8b4e0','#ffffff'],{s:14,l:8})}<path d="M-92 42 A100 100 0 1 1 92 42" fill="none" stroke="#3fbf8f" stroke-width="20"/><path d="M64 -76 A100 100 0 0 1 92 42" fill="none" stroke="#ff2f4f" stroke-width="20"/>
  <line x1="0" y1="0" x2="${(Math.sin(a)*92).toFixed(1)}" y2="${(-Math.cos(a)*92).toFixed(1)}" stroke="#2a1a3a" stroke-width="12" stroke-linecap="round"/><circle r="16" fill="#2a1a3a"/><text y="84" text-anchor="middle" font-weight="900" font-size="26" fill="#2a1a3a">PRESSÃO</text></g>
  ${etiqueta(60,1220,'gás',t,{ini:.6,cor:'#fff'})}${seta(170,1240,330,1300,t,.8)}
  ${ex>0?`<g transform="translate(540 600) scale(${back(ex/.35)}) rotate(-6)"><text text-anchor="middle" font-weight="900" font-size="200" fill="#ffe14d" style="paint-order:stroke" stroke="#120a30" stroke-width="22">BUM!</text></g><rect width="1080" height="1920" fill="#fff8e0" opacity="${cl(.85-ex*3)}"/>`:''}`},
 garrafa(t,k,ts){const c=cenaDe('garrafa',k),dur=(c.fim-c.inicio)/30,ab=dur*.55,ag=ts<ab?Math.sin(ts*24)*22*cl(ts*3):0,u=ts>ab?ts-ab:0,r=rng(3);
  let esp='';if(u>0){for(let i=0;i<60;i++){const p=((u*1.1)+i/60)%1,a=(r()-.5)*.9;esp+=tri(elip(540+Math.sin(a)*800*p,820-Math.cos(a)*700*p+p*p*700,(14+r()*20)*(1-p*.3),(14+r()*20)*(1-p*.3)),['#fff8e8','#e0d0b0','#ffffff'],{s:5,l:3})}}
  const bolhas=Array.from({length:14},(_,i)=>`<circle cx="${480+((i*37)%120)}" cy="${1400-((t*(60+pr2(i))+i*53)%420)}" r="${5+i%4*3}" fill="#fff" opacity=".7"/>`).join('');
  return `${VDEFS}<rect width="1080" height="1920" fill="url(#paredeV)"/>${pintas(30,0,0,1080,1920,'#fff',.05,2,6,3)}<circle cx="540" cy="1150" r="520" fill="#ff5d7a" opacity=".12"/>
  <g transform="translate(540 1500) rotate(${ag})">${tri('M-120 0 V-420 Q-120 -520 -50 -560 V-640 H50 V-560 Q120 -520 120 -420 V0 Q0 30 -120 0Z',['#7fd8a8','#3f9a78','#bff0d8'],{s:22,l:12})}
  <g opacity=".9">${tri('M-120 -330 H120 V-200 H-120Z',['#ff2f4f','#c01f3a','#ff7a8a'],{s:10,l:6})}<text y="-250" text-anchor="middle" font-weight="900" font-size="44" fill="#fff">REFRI</text></g>
  <g transform="translate(-540 -1500)">${bolhas}</g>${u>0?'':tri(rret(-62,-700,124,64,16),['#ff5d7a','#c93a6a','#ff9aa8'],{s:8,l:5})}</g>
  ${u>0?`<g transform="translate(${540+u*380} ${780-u*1100+u*u*700}) rotate(${u*800})">${tri(rret(-62,-32,124,64,16),['#ff5d7a','#c93a6a','#ff9aa8'],{s:8,l:5})}</g>`:''}${esp}
  ${ts<ab?`<g opacity="${cl(ts*3)}">${[0,1,2].map(i=>`<path d="M${330-i*30} ${1000+i*90} q-40 30 0 60" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M${750+i*30} ${1000+i*90} q40 30 0 60" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/>`).join('')}</g>`:''}
  ${etiqueta(540,640,'chacoalhou = mais pressão',t,{ini:.5,ancora:'middle',tam:46})}`},
 lava(t){const temp=Math.round(eOut((t-1)/2)*1000);
  return `${VDEFS}<rect width="1080" height="1920" fill="url(#noiteV)"/>${pintas(70,0,0,1080,800,'#fff',.6,1.2,3,5)}<circle cx="540" cy="760" r="${520+Math.sin(t*3)*20}" fill="url(#brasa)"/>${chafariz(540,760,t,22,260,1.2,4)}
  ${cone(540,760,1500,90,560)}${rio(t,[[500,770],[470,900],[420,1020],[400,1160],[330,1300],[300,1500]],34)}${rio(t,[[580,770],[620,920],[660,1060],[700,1200],[780,1360],[820,1500]],28)}${rio(t,[[545,770],[548,950],[560,1150],[540,1350],[560,1500]],20)}
  ${tri('M-40 1490 Q540 1440 1120 1490 V1960 H-40Z',['#3a2a4a','#241a30','#5a4a6a'],{s:0,l:12})}${pintas(50,0,1500,1080,420,'#ff7a2a',.25,2,6,7)}
  ${etiqueta(540,560,'magma aqui fora = LAVA',t,{ini:.4,ancora:'middle',tam:50})}
  <g transform="translate(150 1100) scale(${back((t-.9)/.4)})">${tri(rret(-26,-240,52,280,26),['#f4f1ff','#b8b4e0','#ffffff'],{s:8,l:5})}${tri(elip(0,60,48,48),['#ff2f4f','#c01f3a','#ff7a8a'],{s:8,l:5})}<rect x="-12" y="${30-230*cl(temp/1000)}" width="24" height="${230*cl(temp/1000)+20}" rx="12" fill="#ff2f4f"/></g>
  ${t>.9?etiqueta(220,900,'+'+temp.toLocaleString('pt-BR')+' °C',t,{ini:.9,tam:56}):''}`}});
const pr2=i=>(i*29)%60;
EXPL.push('corte','pressao','garrafa','lava');Object.assign(LUZ,{sala:'#ffb06a',corte:'#ff9a5a',pressao:'#ff9a5a',garrafa:'#7fe6ff',lava:'#ff9a5a'});
CAPAS.vulcao=(t,l1,l2,ator)=>{const fs=s=>Math.min(150,980/(s.length*.74));
 return `${DEFS}${VDEFS}<rect width="1080" height="1920" fill="url(#noiteV)"/>${pintas(90,0,0,1080,900,'#fff',.6,1.2,3,5)}<circle cx="560" cy="860" r="${560+Math.sin(t*3)*20}" fill="url(#brasa)"/>${chafariz(560,860,t,36,420,1.4,6)}
 ${cone(560,860,1560,100,620)}${rio(t+2,[[520,870],[480,1050],[420,1250],[360,1560]],34)}${rio(t+2,[[600,870],[650,1060],[720,1280],[800,1560]],28)}
 ${tri('M-40 1540 Q540 1480 1120 1540 V1960 H-40Z',['#3a2a4a','#241a30','#5a4a6a'],{s:0,l:12})}
 <g transform="translate(250 ${1760-Math.abs(Math.sin(t*4))*20}) scale(.6)">${ator}</g>
 <g transform="translate(${880+Math.sin(t*5)*14} ${1180-Math.sin(t*5)*14}) rotate(215) scale(${back((t-.5)/.4)})"><path d="M0 -30 L120 -30 L120 -70 L210 0 L120 70 L120 30 L0 30Z" fill="#ff2f4f"/><path d="M0 10 L120 10 L120 30 L0 30Z M120 30 L120 70 L210 0 L175 0Z" fill="#c01f3a"/></g>
 <text x="540" y="250" text-anchor="middle" font-weight="900" font-size="${fs(l1)}" fill="#fff" style="paint-order:stroke" stroke="#120a30" stroke-width="16">${l1}</text>
 <text x="540" y="${250+fs(l2)*1.02}" text-anchor="middle" font-weight="900" font-size="${fs(l2)}" fill="#ffe14d" style="paint-order:stroke" stroke="#120a30" stroke-width="16">${l2}</text>`};
