// Peças do estilo plano: formas sem contorno com sombreado de 3 tons de borda dura (base, sombra embaixo/direita, luz em cima/esquerda).
let _uid=0;
function tri(d,[base,sombra,luz],{s=16,l=10,t=''}={}){const id='t'+(++_uid);
 return `<g ${t?`transform="${t}"`:''}><defs><clipPath id="c${id}"><path d="${d}"/></clipPath><mask id="m${id}"><path d="${d}" fill="#fff"/><path d="${d}" transform="translate(${l} ${l})" fill="#000"/></mask></defs>
 <g clip-path="url(#c${id})"><path d="${d}" fill="${sombra}"/><path d="${d}" transform="translate(${-s} ${-s*.8})" fill="${base}"/></g><path d="${d}" fill="${luz}" mask="url(#m${id})"/></g>`}
const elip=(cx,cy,rx,ry)=>`M${cx-rx} ${cy}a${rx} ${ry} 0 1 0 ${2*rx} 0a${rx} ${ry} 0 1 0 ${-2*rx} 0Z`;
const rret=(x,y,w,h,r)=>`M${x+r} ${y}h${w-2*r}a${r} ${r} 0 0 1 ${r} ${r}v${h-2*r}a${r} ${r} 0 0 1 ${-r} ${r}h${-(w-2*r)}a${r} ${r} 0 0 1 ${-r} ${-r}v${-(h-2*r)}a${r} ${r} 0 0 1 ${r} ${-r}Z`;
const pintas=(n,x0,y0,w,h,cor,op=.25,r0=3,r1=9,seed=1)=>{let s=seed;const r=()=>(s=(s*16807)%2147483647)/2147483647;return Array.from({length:n},()=>`<circle cx="${(x0+r()*w).toFixed(0)}" cy="${(y0+r()*h).toFixed(0)}" r="${(r0+r()*(r1-r0)).toFixed(1)}" fill="${cor}" opacity="${op}"/>`).join('')};
// paletas de 3 tons
const T={pele:['#f6c49a','#d9906a','#ffe2c4'],peleM:['#c98b5e','#9a5e3c','#e6b080'],laranja:['#ff8a2a','#d9542a','#ffc45a'],rosa:['#ff5d7a','#c93a6a','#ff9aa8'],azul:['#3f7cf0','#2a4fb8','#7fb2ff'],
 verde:['#3fbf8f','#22806e','#8fe8b8'],marrom:['#6a3a1c','#45230f','#9a5e30'],preto:['#2a2030','#150f1c','#4a3a50'],rosaC:['#e0557f','#a8355f','#ff8fb0'],branco:['#f4f1ff','#b8b4e0','#ffffff'],
 jeans:['#2c4a9e','#1c2f6e','#4a6fd0'],calca:['#2f8a5a','#1d5e3e','#4fb27a'],cinza:['#e9e9ef','#b4b2c8','#ffffff']};
// olhos grandes: branco, pupila, brilho; expressões
function olho(x,y,{abre=1,olhar=0,expr='normal',r=30}={}){if(expr==='risada')return `<path d="M${x-r*.8} ${y+6} Q${x} ${y-r*.9} ${x+r*.8} ${y+6}" fill="none" stroke="#2a2030" stroke-width="10" stroke-linecap="round"/>`;
 const ry=r*1.15*abre,big=expr==='choque'?1.15:1;if(abre<.15)return `<path d="M${x-r*.8} ${y} Q${x} ${y+r*.5} ${x+r*.8} ${y}" fill="none" stroke="#2a2030" stroke-width="9" stroke-linecap="round"/>`;
 const pr=expr==='choque'?r*.3:r*.48;
 return `<ellipse cx="${x}" cy="${y}" rx="${r*big}" ry="${ry*big}" fill="#fff"/><ellipse cx="${x}" cy="${y+ry*.35}" rx="${r*big}" ry="${ry*big*.55}" fill="#dfe3f5" opacity=".6" clip-path="none"/>
 <circle cx="${x+olhar*r*.35}" cy="${y+r*.1}" r="${pr}" fill="#2a2030"/><circle cx="${x+olhar*r*.35-pr*.35}" cy="${y-pr*.3}" r="${pr*.38}" fill="#fff"/>
 ${expr==='convencido'?`<path d="M${x-r-2} ${y-ry-4} h${2*r+4} v${ry*.95} h${-2*r-4}Z" fill="currentColor"/>`:''}`}
// contorno de luz colorida do cenário no lado oposto à luz principal (luz de recorte)
function recorte(d,cor,r=12,op=.85,t=''){const id='r'+(++_uid);return `<g ${t?`transform="${t}"`:''}><defs><mask id="${id}"><path d="${d}" fill="#fff"/><path d="${d}" transform="translate(${-r} ${r*.3})" fill="#000"/></mask></defs><path d="${d}" fill="${cor}" opacity="${op}" mask="url(#${id})"/></g>`}
// estrelinha de 4 pontas e bolinhas desfocadas
const brilho4=(x,y,r,cor='#fff',op=1)=>`<path d="M${x} ${y-r} Q${x+r*.15} ${y-r*.15} ${x+r} ${y} Q${x+r*.15} ${y+r*.15} ${x} ${y+r} Q${x-r*.15} ${y+r*.15} ${x-r} ${y} Q${x-r*.15} ${y-r*.15} ${x} ${y-r}Z" fill="${cor}" opacity="${op}"/>`;
const bokeh=(n,x0,y0,w,h,cor,seed=4)=>{let s=seed;const r=()=>(s=(s*16807)%2147483647)/2147483647;return Array.from({length:n},()=>`<circle cx="${(x0+r()*w).toFixed(0)}" cy="${(y0+r()*h).toFixed(0)}" r="${(10+r()*38).toFixed(0)}" fill="${cor}" opacity="${(.05+r()*.12).toFixed(2)}"/>`).join('')};
// família "feijãozinho": cabeça grande, corpo arredondado, membros curtos, olhos enormes (pés em 0,0)
const FAM={caetano:{pele:T.pele,roupa:T.laranja,perna:T.jeans,cab:T.marrom,cabelo:'kid',h:.85},mae:{pele:T.peleM,roupa:T.rosa,perna:T.calca,cab:T.preto,cabelo:'coque',h:1},
 duda:{pele:T.pele,roupa:T.azul,perna:T.preto,cab:T.rosaC,cabelo:'longo',h:.95},vovo:{pele:T.pele,roupa:T.verde,perna:T.verde,cab:T.cinza,cabelo:'vo',h:.95}};
function olhoG(x,y,{abre=1,olhar=0,expr='normal',r=44,pele='#f6c49a'}={}){
 if(expr==='risada')return `<path d="M${x-r*.75} ${y+8} Q${x} ${y-r} ${x+r*.75} ${y+8}" fill="none" stroke="#2a1a3a" stroke-width="13" stroke-linecap="round"/>`;
 if(abre<.15)return `<path d="M${x-r*.75} ${y+4} Q${x} ${y+r*.45} ${x+r*.75} ${y+4}" fill="none" stroke="#2a1a3a" stroke-width="12" stroke-linecap="round"/>`;
 const ry=r*1.12*abre,pr=expr==='choque'?r*.38:r*.62,px=x+olhar*r*.28,py=y+(expr==='choque'?0:r*.12);
 return `<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${ry}" fill="#fff"/><path d="M${x-r} ${y} A${r} ${ry} 0 0 0 ${x+r} ${y}Z" fill="#d6d9f2" opacity=".55"/>
 <circle cx="${px}" cy="${py}" r="${pr}" fill="#2a1a3a"/><circle cx="${px}" cy="${py}" r="${pr*.62}" fill="#120a1c"/>
 <circle cx="${px-pr*.38}" cy="${py-pr*.38}" r="${pr*.34}" fill="#fff"/><circle cx="${px+pr*.35}" cy="${py+pr*.3}" r="${pr*.14}" fill="#fff"/>
 ${expr==='convencido'?`<path d="M${x-r-3} ${y-ry-3} H${x+r+3} V${y-ry*.05} Q${x} ${y+ry*.15} ${x-r-3} ${y-ry*.05}Z" fill="${pele}"/>`:''}`}
function pessoa(k,o={}){const c=FAM[k],{expr='normal',abre=0,pisca=1,olhar=0,cab=0,bE=25,bD=-25,dy=0,sx=1,sy=1,luz='#7fe6ff'}=o;
 const braco=(x,ang,lado)=>{const d=rret(x-22,-365,44,112,22);return `<g transform="rotate(${ang} ${x} -345)">${tri(d,c.roupa,{s:12,l:7})}${tri(elip(x,-245,27,27),c.pele,{s:9,l:5})}${lado>0?recorte(d,luz,9,.7):''}</g>`};
 const corpoD='M-78 -400 Q-138 -250 -112 -122 Q0 -78 112 -122 Q138 -250 78 -400 Q0 -446 -78 -400Z';
 const pernas=c.cabelo==='vo'?tri('M-118 -190 Q0 -215 118 -190 L128 -66 Q0 -46 -128 -66Z',c.roupa,{s:18})+tri(rret(-56,-80,40,80,20),c.pele,{s:8})+tri(rret(16,-80,40,80,20),c.pele,{s:8})
  :tri(rret(-60,-120,50,120,25),c.perna,{s:12})+tri(rret(10,-120,50,120,25),c.perna,{s:12});
 const sap=[-36,36].map(x=>tri(elip(x,-14,46,24),c.cabelo==='vo'?['#7a4a3a','#4a2a20','#a86a50']:['#ffffff','#c8c4e8','#ffffff'],{s:9})).join('');
 const cabeca=rret(-150,-690,300,280,130);
 const cabelo={kid:tri('M-152 -560 Q-160 -720 -40 -728 L-18 -775 L12 -728 L58 -770 L70 -722 Q160 -706 152 -560 Q110 -650 30 -655 Q-70 -660 -152 -560Z',c.cab,{s:16}),
  coque:tri(elip(0,-735,62,56),c.cab,{s:12})+tri('M-154 -540 Q-160 -715 0 -718 Q160 -715 154 -540 Q120 -660 0 -660 Q-120 -660 -154 -540Z',c.cab,{s:16}),
  longo:tri('M-160 -560 Q-168 -730 0 -730 Q168 -730 160 -560 L168 -330 L104 -330 L106 -560 Q50 -650 -20 -648 Q-100 -645 -106 -560 L-104 -330 L-168 -330Z',c.cab,{s:16}),
  vo:tri(elip(0,-735,56,50),c.cab,{s:12})+tri('M-152 -545 Q-158 -712 0 -715 Q158 -712 152 -545 Q118 -640 50 -628 Q0 -662 -50 -628 Q-118 -640 -152 -545Z',c.cab,{s:14})}[c.cabelo];
 const b0=-470;const boca=expr==='risada'||abre>.55?`<path d="M-46 ${b0} Q0 ${b0+26+abre*55} 46 ${b0}Z" fill="#4a1030"/><path d="M-30 ${b0+10} Q0 ${b0+10+abre*36} 30 ${b0+10}Z" fill="#ff7a90"/><path d="M-40 ${b0} H40 L36 ${b0+8} H-36Z" fill="#fff"/>`:
  abre>.12?`<ellipse cx="0" cy="${b0+6}" rx="${16+abre*12}" ry="${6+abre*24}" fill="#4a1030"/>`:expr==='duvida'?`<path d="M-26 ${b0+4} L26 ${b0-8}" stroke="#4a1030" stroke-width="10" stroke-linecap="round"/>`:
  expr==='convencido'?`<path d="M-30 ${b0} Q5 ${b0+16} 32 ${b0-10}" fill="none" stroke="#4a1030" stroke-width="10" stroke-linecap="round"/>`:expr==='choque'?`<ellipse cx="0" cy="${b0+8}" rx="20" ry="26" fill="#4a1030"/>`:`<path d="M-26 ${b0-2} Q0 ${b0+20} 26 ${b0-2}" fill="none" stroke="#4a1030" stroke-width="10" stroke-linecap="round"/>`;
 const sob=(x,s)=>{const r=expr==='choque'?s*-14:expr==='duvida'?(s>0?-20:10):expr==='convencido'?s*12:expr==='risada'?s*-6:0,y=expr==='choque'?-622:-605;return `<path d="M${x-26} ${y} Q${x} ${y-12} ${x+26} ${y}" transform="rotate(${r} ${x} ${y})" fill="none" stroke="${c.cab[1]}" stroke-width="13" stroke-linecap="round"/>`};
 const rosto=`${olhoG(-58,-545,{abre:pisca,olhar,expr,pele:c.pele[0]})}${olhoG(58,-545,{abre:pisca,olhar,expr,pele:c.pele[0]})}${sob(-58,-1)}${sob(58,1)}
  <ellipse cx="-102" cy="-482" rx="26" ry="14" fill="#ff6f8a" opacity=".45"/><ellipse cx="102" cy="-482" rx="26" ry="14" fill="#ff6f8a" opacity=".45"/>${boca}
  ${c.cabelo==='vo'?`<g fill="none" stroke="#f0c050" stroke-width="8"><circle cx="-58" cy="-545" r="54"/><circle cx="58" cy="-545" r="54"/></g>`:''}`;
 return `<g transform="translate(0 ${dy}) scale(${c.h*sx} ${c.h*sy})"><ellipse cx="0" cy="2" rx="140" ry="20" fill="#1a0a30" opacity=".3"/>
 ${c.cabelo==='longo'?tri('M-160 -560 L-168 -330 L168 -330 L160 -560Z',c.cab,{s:16}):''}${pernas}${sap}${braco(-98,bE,-1)}${braco(98,bD,1)}
 ${tri(corpoD,c.roupa,{s:26,l:12})}${recorte(corpoD,luz,12,.75)}
 <g transform="translate(0 34) rotate(${cab} 0 -420)">${tri(elip(-152,-540,24,34),c.pele,{s:7})}${tri(elip(152,-540,24,34),c.pele,{s:7})}${tri(cabeca,c.pele,{s:30,l:14})}${recorte(cabeca,luz,14,.7)}${cabelo}${rosto}</g></g>`}
// Pipoca de frente, sentado (pés em 0,0): orelhas caídas, mancha no olho, focinho claro, rabo que abana.
const CAO={pelo:['#e8b46a','#b97a3e','#ffd89a'],mancha:['#9a5a2e','#6e3a1a','#c07a44'],claro:['#fff4e0','#e0c8a8','#ffffff']};
function cao(o={}){const {expr='normal',abre=0,pisca=1,olhar=0,cab=0,rabo=0,luz='#7fe6ff'}=o,P=CAO;
 const corpo='M-95 -250 Q-140 -130 -122 -34 Q0 -4 122 -34 Q140 -130 95 -250 Q0 -292 -95 -250Z',cabeca=rret(-140,-530,280,240,112);
 const orelha=s=>tri(`M${s*-118} -500 Q${s*-215} -470 ${s*-204} -330 Q${s*-190} -282 ${s*-150} -312 Q${s*-138} -400 ${s*-100} -470Z`,P.mancha,{s:10,l:6});
 const b0=-312,boca=expr==='risada'||abre>.12||expr==='choque'?`<path d="M-38 ${b0} Q0 ${b0+20+Math.max(abre,expr==='choque'?.7:.5)*70} 38 ${b0}Z" fill="#4a1030"/><ellipse cx="0" cy="${b0+18+Math.max(abre,.5)*36}" rx="20" ry="${10+Math.max(abre,.5)*14}" fill="#ff7a90"/>`
  :`<path d="M-30 ${b0-4} Q-15 ${b0+12} 0 ${b0-4} Q15 ${b0+12} 30 ${b0-4}" fill="none" stroke="#4a1030" stroke-width="9" stroke-linecap="round"/>`;
 const sob=(x,s)=>{const r=expr==='choque'?s*-16:expr==='risada'?s*-6:0;return `<path d="M${x-22} -478 Q${x} -490 ${x+22} -478" transform="rotate(${r} ${x} -478)" fill="none" stroke="#6e3a1a" stroke-width="11" stroke-linecap="round"/>`};
 return `<g><ellipse cx="0" cy="2" rx="150" ry="20" fill="#1a0a30" opacity=".3"/>
 <g transform="rotate(${rabo} 95 -80)"><path d="M95 -80 Q190 -110 175 -230" stroke="${P.pelo[1]}" stroke-width="40" fill="none" stroke-linecap="round"/><path d="M95 -80 Q185 -112 172 -226" stroke="${P.pelo[0]}" stroke-width="24" fill="none" stroke-linecap="round"/></g>
 ${tri(corpo,P.pelo,{s:24,l:12})}${recorte(corpo,luz,12,.7)}${tri(elip(0,-130,62,84),P.claro,{s:12,l:6})}${tri(elip(-52,-22,44,26),P.claro,{s:9})}${tri(elip(52,-22,44,26),P.claro,{s:9})}
 <g transform="rotate(${cab} 0 -290)">${orelha(1)}${orelha(-1)}${tri(cabeca,P.pelo,{s:28,l:14})}${recorte(cabeca,luz,14,.7)}${tri(elip(58,-430,62,58),P.mancha,{s:10,l:5})}
 ${olhoG(-55,-425,{abre:pisca,olhar,expr,r:40,pele:P.pelo[0]})}${olhoG(55,-425,{abre:pisca,olhar,expr,r:40,pele:P.mancha[0]})}${sob(-55,-1)}${sob(55,1)}
 ${tri(elip(0,-330,78,56),P.claro,{s:12,l:6})}${boca}${tri(elip(0,-362,28,19),['#3a2030','#1a0a14','#6a4a5a'],{s:6,l:4})}<ellipse cx="-8" cy="-368" rx="8" ry="5" fill="#fff" opacity=".7"/>
 <ellipse cx="-100" cy="-345" rx="22" ry="12" fill="#ff6f8a" opacity=".4"/><ellipse cx="100" cy="-345" rx="22" ry="12" fill="#ff6f8a" opacity=".4"/></g></g>`}
