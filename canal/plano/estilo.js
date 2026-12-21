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
// família no estilo plano (pés em 0,0)
const FAM={caetano:{pele:T.pele,roupa:T.laranja,perna:T.jeans,cab:T.marrom,cabelo:'kid',h:.86},mae:{pele:T.peleM,roupa:T.rosa,perna:T.calca,cab:T.preto,cabelo:'coque',h:1},
 duda:{pele:T.pele,roupa:T.azul,perna:T.preto,cab:T.rosaC,cabelo:'longo',h:.95},vovo:{pele:T.pele,roupa:T.verde,perna:T.verde,cab:T.cinza,cabelo:'vo',h:.95}};
function pessoa(k,o={}){const c=FAM[k],{expr='normal',abre=0,pisca=1,olhar=0,cab=0,bE=20,bD=-20,dy=0,sx=1,sy=1}=o;
 const braco=(x,ang,lado)=>`<g transform="rotate(${ang} ${x} -380)"><path d="M${x} -380 L${x} -230" stroke="${c.roupa[0]}" stroke-width="44" stroke-linecap="round"/><path d="M${x+lado*12} -370 L${x+lado*12} -240" stroke="${c.roupa[1]}" stroke-width="14" stroke-linecap="round" opacity=".7"/>${tri(elip(x,-215,27,27),c.pele,{s:8,l:5})}</g>`;
 const pernas=c.cabelo==='vo'?tri('M-95 -200 Q0 -230 95 -200 L110 -60 Q0 -40 -110 -60Z',c.roupa,{s:18})+tri(rret(-50,-70,34,70,17),c.pele,{s:8})+tri(rret(16,-70,34,70,17),c.pele,{s:8}):tri(rret(-52,-210,44,210,22),c.perna,{s:10})+tri(rret(8,-210,44,210,22),c.perna,{s:10});
 const sap=tri(elip(-34,-8,40,20),['#ffffff','#c8c4e8','#ffffff'],{s:8})+tri(elip(34,-8,40,20),['#ffffff','#c8c4e8','#ffffff'],{s:8});
 const cabelo={kid:tri('M-120 -560 Q-130 -680 -40 -700 L-20 -740 L10 -700 L50 -735 L60 -695 Q130 -680 122 -560 Q60 -620 -10 -610 Q-80 -615 -120 -560Z',c.cab,{s:14}),
  coque:tri(elip(0,-705,52,48),c.cab,{s:10})+tri('M-125 -540 Q-130 -690 0 -690 Q130 -690 125 -540 Q80 -630 0 -625 Q-80 -630 -125 -540Z',c.cab,{s:14}),
  longo:tri('M-130 -560 Q-140 -700 0 -700 Q140 -700 130 -560 L135 -360 L80 -360 L82 -560 Q40 -620 -20 -615 Q-80 -610 -82 -560 L-80 -360 L-135 -360Z',c.cab,{s:14}),
  vo:tri(elip(0,-700,48,44),c.cab,{s:10})+tri('M-122 -545 Q-128 -680 0 -682 Q128 -680 122 -545 Q90 -610 40 -600 Q0 -630 -40 -600 Q-90 -610 -122 -545Z',c.cab,{s:12})}[c.cabelo];
 const boca=expr==='risada'||abre>.55?`<path d="M-40 -455 Q0 ${-455+20+abre*60} 40 -455 Z" fill="#5a1630"/><path d="M-28 -446 Q0 ${-446+abre*40} 28 -446Z" fill="#ff7a90" opacity=".9"/>`:
  abre>.15?`<ellipse cx="0" cy="-452" rx="${16+abre*10}" ry="${6+abre*22}" fill="#5a1630"/>`:expr==='duvida'?`<path d="M-26 -450 L26 -462" stroke="#5a1630" stroke-width="9" stroke-linecap="round"/>`:
  expr==='convencido'?`<path d="M-30 -456 Q5 -440 32 -466" fill="none" stroke="#5a1630" stroke-width="9" stroke-linecap="round"/>`:expr==='choque'?`<ellipse cx="0" cy="-450" rx="18" ry="24" fill="#5a1630"/>`:`<path d="M-28 -460 Q0 -436 28 -460" fill="none" stroke="#5a1630" stroke-width="9" stroke-linecap="round"/>`;
 const sob=(x,s)=>{const r=expr==='choque'?s*-12:expr==='duvida'?(s>0?-18:8):expr==='convencido'?s*10:0,y=expr==='choque'?-612:-598;return `<path d="M${x-24} ${y} Q${x} ${y-10} ${x+24} ${y}" transform="rotate(${r} ${x} ${y})" fill="none" stroke="${c.cab[1]}" stroke-width="11" stroke-linecap="round"/>`};
 const rosto=`<g color="${c.pele[0]}">${olho(-44,-540,{abre:pisca,olhar,expr})}${olho(44,-540,{abre:pisca,olhar,expr})}</g>${sob(-44,-1)}${sob(44,1)}
  <ellipse cx="-78" cy="-488" rx="22" ry="12" fill="#ff7f8f" opacity=".45"/><ellipse cx="78" cy="-488" rx="22" ry="12" fill="#ff7f8f" opacity=".45"/>${boca}
  ${c.cabelo==='vo'?`<g fill="none" stroke="#e0b24a" stroke-width="7"><circle cx="-44" cy="-540" r="40"/><circle cx="44" cy="-540" r="40"/><path d="M-4 -545 Q0 -552 4 -545"/></g>`:''}`;
 return `<g transform="translate(0 ${dy}) scale(${c.h*sx} ${c.h*sy})"><ellipse cx="0" cy="4" rx="120" ry="18" fill="#000" opacity=".22"/>
 ${c.cabelo==='longo'?tri('M-128 -560 L-135 -330 L135 -330 L128 -560Z',c.cab,{s:14}):''}${pernas}${c.cabelo==='vo'?'':sap}${braco(-92,bE,-1)}${braco(92,bD,1)}
 ${tri(rret(-95,-420,190,230,70),c.roupa,{s:22,l:12})}
 <g transform="rotate(${cab} 0 -420)">${tri(elip(-128,-520,20,28),c.pele,{s:6})}${tri(elip(128,-520,20,28),c.pele,{s:6})}${tri(rret(-125,-655,250,240,110),c.pele,{s:26,l:12})}${cabelo}${rosto}</g></g>`}
