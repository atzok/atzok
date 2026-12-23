// Estilo "TV retrô" (B3 da skill directing-stickman-videos, desenhado em código): fundo preto, silhuetas brancas sem rosto,
// objetos em cinza, brilho, linhas de TV e legenda em maiúsculas. Interface igual a cena.js: setup, renderFrame(f), renderCapa().
let D=null,B=[];
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sst=t=>t*t*(3-2*t),eOut=t=>1-Math.pow(1-cl(t),3),eIn=t=>Math.pow(cl(t),2);
const back=x=>{x=cl(x);if(x<=0)return 0.0001;const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const W='#f4f4f0',G1='#c9c9cc',G2='#8d8d94',G3='#4a4a52',G4='#26262c',BG='#0b0b0d',LAVA='#ff6a1f',LAVA2='#ffc04a',RED='#e23a3a';
const EXPL=['corte','pressao','garrafa','lava'];
function blocos(cenas){const out=[];cenas.forEach((c,i)=>{let b=out.at(-1);if(!b||b.cenario!==c.cenario){b={cenario:c.cenario,ini:i,fimCena:i,elenco:[],idx:out.length};out.push(b)}
 b.fimCena=i;if(!b.elenco.includes(c.personagem)&&b.elenco.length<3)b.elenco.push(c.personagem)});return out.map(b=>({...b,inicio:cenas[b.ini].inicio,fim:cenas[b.fimCena].fim}))}
window.setup=d=>{D=d;D.envS=(d.envelopes||[]).map(e=>{let p=0;return e.map(v=>p=v>p?p+(v-p)*.6:p*.75)});B=d.timeline?blocos(d.timeline.cenas):[]};
const envAt=(i,t)=>{const a=D.envS[i]||[],k=Math.floor(t),r=t-k;return (a[k]||0)*(1-r)+(a[k+1]||0)*r};
const rng=s=>()=>(s=(s*16807)%2147483647)/2147483647;
const txt=(x,y,s,size,{cor=W,peso=800,anc='middle',op=1,esp=2}={})=>`<text x="${x}" y="${y}" text-anchor="${anc}" font-weight="${peso}" font-size="${size}" fill="${cor}" opacity="${op}" letter-spacing="${esp}">${s}</text>`;
const pop=(t,ini,d=.35)=>t<ini?0:back((t-ini)/d);

// ---------- personagens: silhuetas sem rosto (pés em 0,0) ----------
const membro=(x,y,a1,a2,L1,L2,w,c)=>{const r=Math.PI/180,ex=x+Math.sin(a1*r)*L1,ey=y+Math.cos(a1*r)*L1,hx=ex+Math.sin((a1+a2)*r)*L2,hy=ey+Math.cos((a1+a2)*r)*L2;
 return {d:`<path d="M${x} ${y} L${ex.toFixed(1)} ${ey.toFixed(1)} L${hx.toFixed(1)} ${hy.toFixed(1)}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`,hx,hy}};
const TIPO={caetano:{s:.74,cab:1.25},duda:{s:.92,cab:1,rabo:true},mae:{s:1,cab:1,coque:true},vovo:{s:.95,cab:1,coque:true,saia:true,curva:true}};
function pessoa(k,o={}){const P=TIPO[k]||TIPO.mae,{bE=10,bD=-10,cab=0,cor=W,sombra=G2,passo=0,item=''}=o,hr=58*P.cab;
 const ombro=-455,quad=-250,lean=P.curva?8:0;
 const pernaL=membro(-24,quad,-4+passo,6,120,120,44,sombra).d,pernaR=membro(24,quad,4-passo,-6,120,120,44,cor).d;
 const bracoT=membro(-50,ombro+10,-bE,bE>90?20:-12,105,100,38,sombra),bracoF=membro(50,ombro+10,-bD,bD<-90?-20:12,105,100,38,cor);
 const tronco=P.saia?`<path d="M-58 ${ombro} Q0 ${ombro-26} 58 ${ombro} L86 ${quad+40} Q0 ${quad+60} -86 ${quad+40}Z" fill="${cor}"/>`:`<rect x="-60" y="${ombro-14}" width="120" height="${quad-ombro+44}" rx="52" fill="${cor}"/>`;
 return `<g transform="rotate(${lean} 0 ${quad})">${pernaL}${pernaR}${bracoT.d}${tronco}<path d="M14 ${ombro} Q52 ${ombro+10} 52 ${ombro+60} V${quad+10} Q40 ${quad+30} 14 ${quad+30}Z" fill="${sombra}" opacity=".35"/>
 <g transform="rotate(${cab} 0 ${ombro-20})">${P.rabo?`<path d="M-${hr*.6} ${ombro-hr-20} Q-${hr*1.9} ${ombro-hr+30} -${hr*1.3} ${ombro-30}" stroke="${sombra}" stroke-width="30" fill="none" stroke-linecap="round"/>`:''}
 ${P.coque?`<circle cx="${-hr*.55}" cy="${ombro-hr*2+8}" r="${hr*.42}" fill="${sombra}"/>`:''}<circle cx="0" cy="${ombro-hr-18}" r="${hr}" fill="${cor}"/><path d="M${hr*.3} ${ombro-hr*1.9-18} A${hr} ${hr} 0 0 1 ${hr*.3} ${ombro-18}" fill="${sombra}" opacity=".3"/></g>
 ${bracoF.d}${item?`<g transform="translate(${bracoF.hx.toFixed(1)} ${bracoF.hy.toFixed(1)})">${item}</g>`:''}</g>`}
function cao(o={}){const {cab=0,rabo=0,abre=0,cor=W,sombra=G2,pula=0}=o;
 return `<g transform="translate(0 ${-pula})"><path d="M150 -250 Q215 -290 205 -340" stroke="${cor}" stroke-width="22" fill="none" stroke-linecap="round" transform="rotate(${rabo} 150 -250)"/>
 ${[[-110,sombra],[90,sombra]].map(([x,c])=>`<rect x="${x}" y="-180" width="40" height="180" rx="20" fill="${c}"/>`).join('')}<rect x="-150" y="-300" width="320" height="150" rx="72" fill="${cor}"/><ellipse cx="80" cy="-262" rx="46" ry="30" fill="${G1}"/>
 ${[[-70,cor],[130,cor]].map(([x,c])=>`<rect x="${x}" y="-180" width="40" height="180" rx="20" fill="${c}"/>`).join('')}
 <g transform="rotate(${cab} -140 -300)"><rect x="-260" y="-430" width="200" height="170" rx="80" fill="${cor}"/><ellipse cx="-262" cy="${-318+abre*8}" rx="34" ry="${24+abre*10}" fill="${cor}"/>
 <circle cx="-290" cy="-332" r="13" fill="#111"/><circle cx="-185" cy="-372" r="12" fill="#111"/><circle cx="-189" cy="-376" r="4" fill="#fff"/>${abre>.15?`<path d="M-290 -300 Q-262 ${-300+abre*40} -232 -300Z" fill="#111"/>`:`<path d="M-286 -298 Q-262 -290 -240 -300" stroke="#111" stroke-width="5" fill="none"/>`}
 <path d="M-150 -420 Q-80 -440 -82 -360 Q-90 -300 -130 -300 Q-150 -350 -150 -420Z" fill="${G1}"/></g></g>`}

// ---------- cenários ----------
const chao=(y,w=900)=>`<ellipse cx="540" cy="${y}" rx="${w/2}" ry="10" fill="${G4}"/><line x1="${540-w/2}" y1="${y}" x2="${540+w/2}" y2="${y}" stroke="${G3}" stroke-width="3"/>`;
function vulcaoMini(t,x,y,s){const r=rng(4);let p='';for(let i=0;i<10;i++){const u=(t*.8+i/10)%1;p+=`<circle cx="${x+(r()-.5)*90*u*s}" cy="${y-80*s-u*110*s+u*u*90*s}" r="${(6+r()*6)*s}" fill="${i%2?LAVA:LAVA2}" opacity="${1-u}"/>`}
 return `<path d="M${x-150*s} ${y} L${x-40*s} ${y-80*s} L${x+40*s} ${y-80*s} L${x+150*s} ${y}Z" fill="${G2}"/><path d="M${x-40*s} ${y-80*s} L${x+40*s} ${y-80*s} L${x+20*s} ${y-50*s} L${x-25*s} ${y-60*s}Z" fill="${LAVA}"/>${p}`}
const CEN={
 sala(t){const fl=.85+.15*Math.sin(t*13)*Math.sin(t*7);
  return `${chao(1500,1000)}<rect x="760" y="1250" width="290" height="16" rx="6" fill="${G3}"/><rect x="785" y="1266" width="12" height="234" fill="${G3}"/><rect x="1013" y="1266" width="12" height="234" fill="${G3}"/>
  <g transform="translate(110 80)"><rect x="680" y="930" width="250" height="210" rx="30" fill="${G1}"/><rect x="698" y="948" width="214" height="174" rx="20" fill="#151518"/><line x1="770" y1="930" x2="740" y2="880" stroke="${G1}" stroke-width="8"/><line x1="850" y1="930" x2="880" y2="880" stroke="${G1}" stroke-width="8"/>
  <g opacity="${fl}"><clipPath id="tela"><rect x="698" y="948" width="214" height="174" rx="20"/></clipPath><g clip-path="url(#tela)">${vulcaoMini(t,805,1115,.7)}</g></g><ellipse cx="805" cy="1035" rx="200" ry="170" fill="${LAVA}" opacity="${.06*fl}"/>
  ${txt(820,1170,'AO VIVO',24,{cor:RED,peso:800,esp:4})}<circle cx="752" cy="1162" r="8" fill="${RED}" opacity="${Math.sin(t*6)>0?1:.3}"/></g>
  <path d="M120 1500 V1330 Q120 1290 160 1290 H560 Q600 1290 600 1330 V1500" fill="${G4}"/><rect x="100" y="1360" width="520" height="70" rx="30" fill="${G3}"/>
  ${txt(150,250,'19:42',30,{cor:G2,anc:'start'})}`},
 corte(t,k,ts){const r=rng(7);let sobe='';for(let i=0;i<9;i++){const u=(t*.12+i/9)%1,x=540+Math.sin(u*9+i)*(40-u*30),y=1760-u*(1760-1260);sobe+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${16+i%3*6}" fill="${u<.5?LAVA:LAVA2}" opacity="${.9*sst(cl(u*4))}"/>`}
  const cheio=k>0?eOut((ts-.6)/3):0,camara=`<ellipse cx="540" cy="1250" rx="${170}" ry="${70}" fill="#1a0f0a" stroke="${G3}" stroke-width="4"/><clipPath id="cm"><ellipse cx="540" cy="1250" rx="170" ry="70"/></clipPath><g clip-path="url(#cm)"><rect x="370" y="${1320-140*cheio}" width="340" height="140" fill="${LAVA}"/><rect x="370" y="${1320-140*cheio}" width="340" height="10" fill="${LAVA2}"/></g>`;
  return `<path d="M0 860 H330 L470 640 H610 L750 860 H1080 V1920 H0Z" fill="${G3}"/><path d="M470 640 L610 640 L750 860 L560 860Z" fill="${G2}" opacity=".5"/>${pintas(r,0,880,1080,380,G2,60)}
  <rect x="0" y="1380" width="1080" height="540" fill="#2a1408"/><rect x="0" y="1380" width="1080" height="540" fill="url(#mantoG)"/><rect x="0" y="1376" width="1080" height="8" fill="${LAVA}" opacity=".5"/>
  <path d="M520 640 Q530 950 525 1190 H555 Q550 950 560 640Z" fill="#1a0f0a"/>${camara}${sobe}
  <line x1="330" y1="860" x2="200" y2="860" stroke="${W}" stroke-width="3"/>${txt(60,840,'SUPERFÍCIE',30,{anc:'start',cor:G1,op:pop(t,.3)})}
  <g opacity="${cl((t-1)*3)}">${txt(540,1470,'ROCHA DERRETIDA = MAGMA',44,{cor:LAVA2})}</g>
  ${k>0?`<g opacity="${cl((ts-.8)*3)}"><line x1="710" y1="1250" x2="820" y2="1180" stroke="${W}" stroke-width="3"/>${txt(830,1170,'CÂMARA',34,{anc:'start'})}${txt(830,1210,'DE MAGMA',34,{anc:'start'})}</g>`:''}
  ${k>0?`<g opacity="${cl((ts-2)*3)}"><path d="M640 1520 V1400" stroke="${W}" stroke-width="6" marker-end="url(#seta)"/>${txt(660,1500,'MAIS LEVE, SOBE',30,{anc:'start',cor:G1})}</g>`:''}`},
 pressao(t,k,ts,c){const dur=(c.fim-c.inicio)/30,bum=dur*.62,pr=cl(ts/bum),exp=ts>bum?ts-bum:0,sh=exp>0&&exp<.6?(1-exp/.6)*18:0,r=rng(11);
  let bol='';const nb=Math.round(4+pr*26);for(let i=0;i<nb;i++){const x=380+r()*320,y=1260+r()*230,rr=(6+r()*14)*(.6+pr*.7);bol+=`<circle cx="${x}" cy="${y-((t*60+i*40)%60)}" r="${rr}" fill="none" stroke="${W}" stroke-width="4" opacity=".8"/>`}
  let jato='';if(exp>0){for(let i=0;i<40;i++){const u=((exp*1.4)+i/40)%1,a=(r()-.5)*1.3,v=600+r()*500;jato+=`<circle cx="${540+Math.sin(a)*v*u}" cy="${700-Math.cos(a)*v*u+u*u*500}" r="${8+r()*14}" fill="${i%3?LAVA:LAVA2}" opacity="${(1-u)*cl(exp*4)}"/>`}}
  const ang=-120+pr*230+(pr>.85?Math.sin(t*40)*6:0);
  return `<g transform="translate(${(Math.sin(t*50)*sh).toFixed(1)} ${(Math.cos(t*43)*sh).toFixed(1)})"><path d="M0 1100 H330 L470 720 H610 L750 1100 H1080 V1920 H0Z" fill="${G3}"/><path d="M522 720 V1230 H558 V720Z" fill="#1a0f0a"/>
  <ellipse cx="540" cy="1380" rx="230" ry="150" fill="#1a0f0a" stroke="${G2}" stroke-width="5"/><ellipse cx="540" cy="1400" rx="218" ry="130" fill="${LAVA}" opacity="${.55+pr*.35}"/>${bol}
  ${exp>0?`<rect x="522" y="${720+(1-cl(exp*5))*500}" width="36" height="${510-(1-cl(exp*5))*500}" fill="${LAVA}"/>`:''}${jato}</g>
  <g transform="translate(860 760)"><circle r="120" fill="${G4}" stroke="${G1}" stroke-width="8"/><path d="M-85 40 A95 95 0 1 1 85 40" fill="none" stroke="${G3}" stroke-width="18"/><path d="M60 -70 A95 95 0 0 1 85 40" fill="none" stroke="${RED}" stroke-width="18"/>
  <line x1="0" y1="0" x2="${(Math.sin(ang*Math.PI/180)*90).toFixed(1)}" y2="${(-Math.cos(ang*Math.PI/180)*90).toFixed(1)}" stroke="${W}" stroke-width="10" stroke-linecap="round"/><circle r="14" fill="${W}"/>${txt(0,80,'PRESSÃO',28,{cor:G1})}</g>
  ${txt(200,1330,'GÁS',40,{op:pop(t,.6)})}<line x1="250" y1="1320" x2="360" y2="1340" stroke="${W}" stroke-width="3" opacity="${cl(t-.6)}"/>
  ${exp>0?`<g transform="translate(540 520) scale(${back(exp/.35)}) rotate(-6)">${txt(0,0,'BUM!',190,{peso:900,cor:LAVA2,esp:6})}</g><rect width="1080" height="1920" fill="#fff" opacity="${cl(.8-exp*3)}"/>`:''}`},
 garrafa(t,k,ts,c){const dur=(c.fim-c.inicio)/30,abre=dur*.6,ag=ts<abre?Math.sin(ts*22)*35*cl(ts*3):0,u=ts>abre?ts-abre:0,r=rng(3);
  let esp='';if(u>0){for(let i=0;i<46;i++){const p=((u*1.2)+i/46)%1,a=-.35+(r()-.5)*.8;esp+=`<circle cx="${(700+Math.sin(a)*700*p).toFixed(1)}" cy="${(980-Math.cos(a)*700*p+p*p*420).toFixed(1)}" r="${(8+r()*16).toFixed(1)}" fill="${W}" opacity="${((1-p)*.9).toFixed(2)}"/>`}}
  const garrafaSvg=`<g transform="rotate(${-30+ag*.4})"><rect x="-38" y="-150" width="76" height="150" rx="26" fill="${G1}"/><rect x="-20" y="-200" width="40" height="60" rx="10" fill="${G1}"/><rect x="-38" y="-110" width="76" height="40" fill="${RED}" opacity=".8"/>${u>0?'':`<rect x="-24" y="-218" width="48" height="22" rx="6" fill="${W}"/>`}</g>`;
  return `${chao(1500,700)}<g transform="translate(400 1500)">${pessoa('caetano',{bE:20,bD:-150+ag,cab:ag*.15,item:garrafaSvg})}</g>${esp}
  ${u>0?`<rect x="${700+u*500}" y="${900-u*900}" width="48" height="22" rx="6" fill="${W}" transform="rotate(${u*900} ${724+u*500} ${911-u*900})"/>`:''}
  ${txt(540,560,'CHACOALHOU',64,{peso:900,op:pop(t,.4)})}${txt(540,640,'= MAIS PRESSÃO',48,{cor:G1,op:pop(t,.9)})}`},
 lava(t,k,ts){const r=rng(9);let rios='';for(let j=0;j<3;j++){const x0=500+j*40;let d=`M${x0} 760`;for(let s=1;s<=10;s++)d+=` L${(x0+(j-1)*s*38+Math.sin(s+j)*30).toFixed(0)} ${760+s*80}`;
   rios+=`<path d="${d}" stroke="${LAVA}" stroke-width="${30-j*4}" fill="none" stroke-linecap="round" stroke-dasharray="${eOut(t/3)*1200} 2000"/><path d="${d}" stroke="${LAVA2}" stroke-width="8" fill="none" stroke-linecap="round" stroke-dasharray="40 80" stroke-dashoffset="${-t*120}" opacity=".8"/>`}
  const temp=Math.round(eOut((t-.8)/2)*1000);
  return `${pintas(r,0,0,1080,700,G2,50,1.5)}<path d="M0 1620 L200 1500 L420 800 L660 800 L880 1500 L1080 1620 V1920 H0Z" fill="${G3}"/><path d="M540 800 L660 800 L880 1500 L700 1500Z" fill="${G4}" opacity=".6"/>${rios}
  <ellipse cx="540" cy="790" rx="130" ry="26" fill="${LAVA}"/><ellipse cx="540" cy="700" rx="${300+Math.sin(t*3)*20}" ry="160" fill="${LAVA}" opacity=".12"/>
  ${txt(540,430,'MAGMA AQUI FORA',44,{cor:G1,op:pop(t,.3)})}${txt(540,520,'= LAVA',96,{peso:900,cor:LAVA2,op:pop(t,.6)})}
  <g transform="translate(180 1060)" opacity="${cl((t-.8)*3)}"><rect x="-22" y="-200" width="44" height="240" rx="22" fill="none" stroke="${W}" stroke-width="6"/><circle cy="60" r="40" fill="${RED}"/><rect x="-10" y="${30-200*cl(temp/1000)}" width="20" height="${200*cl(temp/1000)+20}" fill="${RED}"/>
  ${txt(70,-120,'+' + temp.toLocaleString('pt-BR') + ' °C',52,{peso:900,anc:'start'})}</g>`}};
function pintas(r,x0,y0,w,h,cor,n,rr=3){return Array.from({length:n},()=>`<circle cx="${(x0+r()*w).toFixed(0)}" cy="${(y0+r()*h).toFixed(0)}" r="${(1+r()*rr).toFixed(1)}" fill="${cor}" opacity=".5"/>`).join('')}

// ---------- elenco ----------
const POSE={normal:[10,-10],risada:[40,-40],choque:[150,-150],medo:[130,-130],duvida:[15,-130],pensando:[15,-140],convencido:[10,-80],estrela:[160,-160]};
function ator(k,j,n,f,st,b,expl){const {c,i,falando}=st,fala=k===c.personagem,ts=f-c.inicio,ph=j*2.1,env=fala&&falando?envAt(i,ts):0;
 const ex=fala?c.expressao:'normal',[p1,p2]=POSE[ex]||POSE.normal,amp=fala&&falando?(Math.abs(p1)>90?10:24):3;
 let dy=0,cab=fala&&falando?5*Math.sin(f/9+ph)-env*4:2*Math.sin(f/20+ph),sx=1,sy=1+.012*Math.sin(f/10+ph);
 if(fala&&falando)dy=-Math.abs(Math.sin(f/5))*8*(.4+env);
 if(fala&&['choque','estrela','medo'].includes(ex)&&ts<20){const u=ts/20;dy-=110*Math.sin(Math.PI*cl((ts-3)/14));if(ts<3)sy=.92}
 if(ex==='risada')dy-=Math.abs(Math.sin(f/2.6))*(fala?14:6);
 const cor=fala||expl?W:G1,sombra=fala||expl?G2:G3,x=expl?880:[[420],[230,560],[170,400,620]][n-1][j],pe=expl?1880:1500,esc=expl?.55:(k==='pipoca'?.85:1.15);
 const ent=back((f-b.inicio-j*4)/10);
 const fig=k==='pipoca'?cao({cab:fala&&falando?-6*Math.sin(f/5):2*Math.sin(f/15),rabo:Math.sin(f/(fala?2.5:5))*20,abre:env,cor,sombra,pula:fala&&ex==='choque'&&ts<20?110*Math.sin(Math.PI*cl((ts-3)/14)):0})
  :pessoa(k,{bE:p1+amp*Math.sin(f/6+ph),bD:p2-amp*Math.sin(f/5+1+ph),cab,cor,sombra});
 const flip=k==='pipoca'&&x<540&&!expl?-1:1;
 return `<g transform="translate(${x} ${(pe+(k==='pipoca'?0:dy)).toFixed(1)}) scale(${(esc*ent*sx*flip).toFixed(4)} ${(esc*ent*sy).toFixed(4)})">${fig}</g>`}
function estado(f){const t=D.timeline;if(f>=t.loop.inicio)return null;let i=t.cenas.findIndex(c=>f>=c.inicio&&f<c.fim);const falando=i>=0;if(i<0)i=t.cenas.findLastIndex(c=>c.inicio<=f);if(i<0)i=0;return {c:t.cenas[i],i,falando}}
// legenda: maiúsculas, até 2 linhas curtas, trocando conforme o tempo da fala
function pedacos(s){const ws=s.toUpperCase().split(/\s+/),out=[];let cur='';for(const w of ws){if(cur&&(cur+' '+w).length>30){out.push(cur);cur=w}else cur=cur?cur+' '+w:w;if(/[.!?]$/.test(w)&&cur.length>12){out.push(cur);cur=''}}if(cur)out.push(cur);return out}
const NOME={caetano:'CAÊ',mae:'MAMÃE',duda:'DUDA',vovo:'VOVÓ',pipoca:'PIPOCA'};
function legenda(s,u,quem){const ps=pedacos(s),tot=ps.reduce((a,p)=>a+p.length,0);let acc=0,k=ps.length-1;for(let j=0;j<ps.length;j++){acc+=ps[j].length;if(u*tot<acc){k=j;break}}return `<div id="leg">${quem?`<span class="quem">${quem}</span><br>`:''}${ps[k]}</div>`}
const DEFS=`<defs><radialGradient id="mantoG" cx=".5" cy="1" r=".9"><stop offset="0" stop-color="${LAVA}" stop-opacity=".9"/><stop offset="1" stop-color="${LAVA}" stop-opacity="0"/></radialGradient>
<filter id="brilho" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur in="SourceGraphic" stdDeviation="10" result="b"/><feComponentTransfer in="b" result="b2"><feFuncA type="linear" slope=".6"/></feComponentTransfer><feMerge><feMergeNode in="b2"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<marker id="seta" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="${W}"/></marker></defs>`;
const cabecalho=(f)=>{const nb=B.length,b=B.findIndex(b=>f>=b.inicio&&f<b.fim+D.timeline.gap);return `${txt(60,120,'CURIOSIDADES / VULCÃO',24,{anc:'start',cor:G2,esp:3})}
 ${Array.from({length:nb},(_,i)=>`<rect x="${640+i*34}" y="104" width="22" height="8" rx="4" fill="${i===b?W:G3}"/>`).join('')}${txt(1020,120,`${String(Math.max(1,b+1)).padStart(2,'0')} / ${String(nb).padStart(2,'0')}`,24,{anc:'end',cor:G2})}`};
// troca de cena: corte seco com 4 quadros de interferência
function interferencia(f){const cortes=B.slice(1).map(b=>b.inicio);let q=-1;for(const k of cortes)if(f>=k-1&&f<k+3)q=f-k+1;if(q<0)return '';const r=rng(Math.floor(f*7)+3);
 return `<svg style="position:absolute;inset:0;z-index:6" width="1080" height="1920">${Array.from({length:14},()=>`<rect x="${(r()-.5)*200}" y="${r()*1920}" width="1080" height="${4+r()*40}" fill="${W}" opacity="${(r()*.35).toFixed(2)}"/>`).join('')}</svg>`}
function capa(t){const c=D.roteiro.capa;return `${DEFS}<rect width="1080" height="1920" fill="${BG}"/>${CEN.lava(t+2,0,0).replace(/<g transform="translate\(180 1060\)"[\s\S]*$/,'').replace(/<text[^>]*>MAGMA AQUI FORA<\/text>|<text[^>]*>= LAVA<\/text>/g,'')}
 <g transform="translate(300 1700) scale(1.1)">${pessoa(c.personagem==='pipoca'?'caetano':c.personagem,{bE:160,bD:-160,cab:Math.sin(t*3)*4})}</g>
 ${txt(540,300,c.linha1,Math.min(110,1000/(c.linha1.length*.78)),{peso:900})}${txt(540,430,c.linha2,Math.min(130,1000/(c.linha2.length*.78)),{peso:900,cor:LAVA2})}<rect x="300" y="450" width="480" height="8" fill="${RED}"/>`}
window.renderFrame=f=>{const p=document.getElementById('palco'),st=estado(f);
 if(f<10||!st){p.innerHTML=`<svg width="1080" height="1920"><g filter="url(#brilho)">${capa(f<10?f/30:(f-D.timeline.loop.inicio)/30)}</g></svg>`;return}
 const {c,i,falando}=st,b=B.find(b=>i>=b.ini&&i<=b.fimCena),expl=EXPL.includes(b.cenario),tb=(f-b.inicio)/30,ts=(f-c.inicio)/30;
 const elenco=expl?[c.personagem]:b.elenco,atores=(expl?[]:elenco).map((k,j)=>ator(k,j,elenco.length,f,st,b,expl)).join('');
 const z=1+.03*cl((f-b.inicio)/Math.max(1,b.fim-b.inicio)),fx=expl?540:[[420],[230,560],[170,400,620]][elenco.length-1][Math.max(0,elenco.indexOf(c.personagem))];
 p.innerHTML=`<svg width="1080" height="1920">${DEFS}<rect width="1080" height="1920" fill="${BG}"/><g filter="url(#brilho)"><g transform="translate(${fx} 1300) scale(${z.toFixed(4)}) translate(${-fx} -1300)">${(CEN[b.cenario]||CEN.sala)(tb,i-b.ini,ts,c)}${atores}</g></g>${cabecalho(f)}</svg><div style="position:absolute;left:0;right:0;top:1420px;bottom:0;z-index:2;background:linear-gradient(transparent,rgba(5,5,7,.85) 35%)"></div>
 ${legenda(c.fala,falando?cl((f-c.inicio)/Math.max(1,c.fim-c.inicio)):1,expl?NOME[c.personagem]:'')}${interferencia(f)}`};
window.renderCapa=()=>{document.getElementById('palco').innerHTML=`<svg width="1080" height="1920"><g filter="url(#brilho)">${capa(2.5)}</g></svg>`};
