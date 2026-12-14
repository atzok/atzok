const C={
 caetano:{nome:'CAÊ (7)',sk:'#f4bf8e',skd:'#d99a68',top:'#ff8a1f',topd:'#e06d0c',leg:'#2c4a9e',legl:'#3d63c4',th:150,lh:104,iris:'#3f8f3a',freck:1,hair:'kid',hc:['#5b3417','#8a5528','#3d220e'],ex:'risada'},
 mae:{nome:'MAMÃE LU',sk:'#c98b5e',skd:'#a86f45',top:'#ff5d73',topd:'#d9405a',leg:'#2f8a5a',legl:'#3fae73',th:178,lh:150,iris:'#5a3a1e',lips:1,hair:'bun',hc:['#1f1712','#4a3a30','#0d0907'],earring:'#ffd23f',ex:'normal'},
 duda:{nome:'DUDA (13)',sk:'#f4bf8e',skd:'#d99a68',top:'#3f7cf0',topd:'#2c5ec4',leg:'#2a2a3a',legl:'#44445a',th:168,lh:134,iris:'#4a6fd1',hair:'long',hc:['#d94f7a','#f07fa2','#a3355a'],phones:1,ex:'normal',look:1},
 vovo:{nome:'VOVÓ ZIZI',sk:'#f2c7a0',skd:'#d4a07a',top:'#3fbf8f',topd:'#2a9a70',leg:'#1f7a58',legl:'#2fa077',th:170,lh:96,iris:'#7a5a3a',hair:'grand',hc:['#e9e9ef','#ffffff','#b9b9c6'],glasses:1,skirt:1,pearls:1,wr:1,ex:'risada'}};
function hairBack(h,c){const[a,l,d]=c;
 if(h==='bun')return `<circle cx="181" cy="22" r="44" fill="${a}" stroke="${K}" stroke-width="${W}"/><path d="M160 6 q20 -14 40 0" stroke="${l}" stroke-width="7" fill="none" stroke-linecap="round"/><rect x="150" y="54" width="62" height="14" rx="6" fill="#ffd23f" stroke="${K}" stroke-width="5"/>`;
 if(h==='long')return `<path d="M40 110 L40 330 Q40 350 60 350 L110 350 L110 200 L252 200 L252 350 L302 350 Q322 350 322 330 L322 110Z" fill="${a}" stroke="${K}" stroke-width="${W}" stroke-linejoin="round"/><path d="M58 150 v180 M304 150 v180" stroke="${d}" stroke-width="8" opacity=".6"/>`;
 if(h==='grand')return `<circle cx="181" cy="34" r="40" fill="${a}" stroke="${K}" stroke-width="${W}"/><path d="M160 22 q20 -14 40 0 M158 42 q22 -10 46 0" stroke="${d}" stroke-width="5" fill="none"/>`;
 return ''}
function hairFront(h,c){const[a,l,d]=c;
 if(h==='kid')return `<path d="M46 150 L46 84 Q50 32 112 26 L118 2 L152 24 L172 -4 L200 22 L236 0 L246 28 Q312 34 316 92 L316 150 L290 146 L282 104 L250 118 L230 96 L200 120 L176 98 L146 120 L130 100 L102 120 L96 154 Z" fill="${a}" stroke="${K}" stroke-width="${W}" stroke-linejoin="round"/><path d="M92 66 Q130 46 170 52 M196 46 Q240 42 270 60" fill="none" stroke="${l}" stroke-width="9" stroke-linecap="round"/>`;
 if(h==='bun')return `<path d="M48 170 L48 96 Q52 44 120 40 L242 40 Q310 44 314 96 L314 170 Q296 150 292 116 Q250 124 214 96 Q200 120 150 118 Q100 116 70 124 Q66 150 48 170Z" fill="${a}" stroke="${K}" stroke-width="${W}" stroke-linejoin="round"/><path d="M96 70 Q140 54 180 60 M210 58 Q250 56 276 74" fill="none" stroke="${l}" stroke-width="8" stroke-linecap="round"/><g fill="${d}">${[[80,100],[120,90],[240,88],[280,104]].map(p=>`<circle cx="${p[0]}" cy="${p[1]}" r="9"/>`).join('')}</g>`;
 if(h==='long')return `<path d="M44 200 L44 92 Q48 36 120 32 L244 32 Q314 36 318 92 L318 200 L294 196 L290 124 L256 118 Q210 126 200 100 Q186 126 120 120 L74 124 L68 196Z" fill="${a}" stroke="${K}" stroke-width="${W}" stroke-linejoin="round"/><path d="M90 62 Q140 44 190 50 M214 50 Q256 50 282 70" fill="none" stroke="${l}" stroke-width="9" stroke-linecap="round"/>`;
 if(h==='grand')return `<path d="M50 160 L50 98 Q54 52 120 48 L242 48 Q308 52 312 98 L312 160 Q298 140 294 118 Q260 96 226 112 Q200 92 170 110 Q140 92 108 112 Q80 100 68 120 Q64 140 50 160Z" fill="${a}" stroke="${K}" stroke-width="${W}" stroke-linejoin="round"/><path d="M88 80 q30 -16 60 0 M180 74 q30 -16 60 0 M110 100 q16 -10 32 0 M200 98 q16 -10 32 0" stroke="${d}" stroke-width="5" fill="none" stroke-linecap="round"/>`;
 return ''}
const clarear=(h,t=.35)=>'#'+[1,3,5].map(i=>Math.round(parseInt(h.slice(i,i+2),16)*(1-t)+255*t).toString(16).padStart(2,'0')).join('');
function person(k,exName,o={}){const c=C[k],e={...E[exName],eye:{...E[exName].eye}};const P=o.pose||{};if(o.piscando)e.eye={closed:1};else if(o.meioPisc&&!e.eye.star&&!e.eye.sad&&!e.eye.closed)e.eye={...e.eye,half:1};if(o.boca==='aberta')e.m='o';if(o.boca==='media')e.m='media';if(o.boca==='fechada')e.m='smile';if(c.look&&exName==='normal')e.eye={side:6};if(P.olhar!=null&&!e.eye.closed&&!e.eye.sad&&!e.eye.star)e.eye={...e.eye,side:P.olhar*12};
 const id=k+exName,ty=330,th=c.th,ly=ty+th-14,sy=ly+c.lh,H=sy+44,a1=P.bracoE??e.arm[0],a2=P.bracoD??e.arm[1],up=Math.abs(a1)>90||Math.abs(a2)>90;
 const arm=(x,r,px,m)=>`<g transform="rotate(${r} ${px} ${ty+14})"><rect x="${x}" y="${ty+6}" width="46" height="${th-38}" rx="8" fill="${c.top}" stroke="${K}" stroke-width="${W}"/><rect x="${x+4}" y="${ty+th-60}" width="38" height="12" fill="${c.topd}"/>${m==='aberta'?`<g data-mao="aberta"><rect x="${x-4}" y="${ty+th-42}" width="54" height="40" rx="10" fill="${c.sk}" stroke="${K}" stroke-width="${W}"/><path d="M${x+6} ${ty+th-14} v14 M${x+18} ${ty+th-12} v16 M${x+30} ${ty+th-12} v16 M${x+42} ${ty+th-14} v14" stroke="${K}" stroke-width="4" stroke-linecap="round"/></g>`:`<rect data-mao="fechada" x="${x+4}" y="${ty+th-40}" width="38" height="34" rx="9" fill="${c.sk}" stroke="${K}" stroke-width="${W}"/>`}</g>`;
 const ARMS=arm(68,a1,112,P.maoE)+arm(248,a2,250,P.maoD);
 const pE=P.pernaE||0,pD=P.pernaD||0,shoeC=c.skirt?'#7a4b2a':'#fff';
 const legW=c.skirt?40:54,lxE=c.skirt?134:124,lxD=c.skirt?188:184,legC=c.skirt?c.sk:c.leg;
 const perna=(x,r,shoe)=>`<g transform="rotate(${r} ${x+legW/2} ${ly})"><rect x="${x}" y="${ly}" width="${legW}" height="${c.lh}" fill="${legC}" stroke="${K}" stroke-width="${W}"/>${c.skirt?'':`<rect x="${x+6}" y="${ly+4}" width="14" height="${c.lh-8}" fill="${c.legl}" opacity=".8"/>`}${shoe}</g>`;
 const legs=perna(lxE,pE,`<path d="M116 ${sy-8} h64 v32 h-72 q-4 -32 8 -32z" fill="${shoeC}" stroke="${K}" stroke-width="${W}" stroke-linejoin="round"/>${c.skirt?'':`<path d="M114 ${sy+14} h66" stroke="${c.top}" stroke-width="7"/>`}`)+perna(lxD,pD,`<path d="M182 ${sy-8} h64 q12 0 8 32 h-72z" fill="${shoeC}" stroke="${K}" stroke-width="${W}" stroke-linejoin="round"/>${c.skirt?'':`<path d="M184 ${sy+14} h68" stroke="${c.top}" stroke-width="7"/>`}`)+(c.skirt?`<path d="M112 ${ty+th-30} L250 ${ty+th-30} L272 ${ly+52} L90 ${ly+52}Z" fill="${c.leg}" stroke="${K}" stroke-width="${W}" stroke-linejoin="round"/><path d="M100 ${ly+40} L262 ${ly+40}" stroke="${c.legl}" stroke-width="8"/>`:'');
 const shoes='';
 const glasses=c.glasses?`<g fill="none" stroke="#b8862b" stroke-width="7"><circle cx="132" cy="186" r="40"/><circle cx="230" cy="186" r="40"/><path d="M172 186 q9 -8 18 0 M92 180 L60 172 M270 180 L302 172"/></g><g fill="#fff" opacity=".35"><path d="M108 168 l14 -12 l6 6 l-14 12z M206 168 l14 -12 l6 6 l-14 12z"/></g>`:'';
 return `<svg viewBox="-30 -40 420 ${H+50}" width="${(420*0.72)|0}" height="${((H+50)*0.72)|0}"><defs><linearGradient id="gs${id}" x1="0" y1="0" x2=".9" y2="1"><stop offset="0" stop-color="${clarear(c.sk,.3)}"/><stop offset=".5" stop-color="${c.sk}"/><stop offset="1" stop-color="${c.skd}"/></linearGradient><linearGradient id="gt${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${clarear(c.top,.25)}"/><stop offset=".6" stop-color="${c.top}"/><stop offset="1" stop-color="${c.topd}"/></linearGradient><radialGradient id="gb${id}"><stop offset="0" stop-color="#ff6f86" stop-opacity=".75"/><stop offset="1" stop-color="#ff6f86" stop-opacity="0"/></radialGradient><clipPath id="h${id}"><rect x="58" y="56" width="246" height="262" rx="58"/></clipPath><clipPath id="t${id}"><rect x="112" y="${ty}" width="138" height="${th}" rx="18"/></clipPath></defs>
 <ellipse cx="180" cy="${sy+26}" rx="130" ry="14" fill="#000" opacity=".22"/>
 ${hairBack(c.hair,c.hc)}${legs}${shoes}${up?'':ARMS}
 <rect x="112" y="${ty}" width="138" height="${th}" rx="18" fill="url(#gt${id})" stroke="${K}" stroke-width="${W}"/>
 <g clip-path="url(#t${id})"><rect x="214" y="${ty}" width="40" height="${th}" fill="${c.topd}" opacity=".45"/><rect x="112" y="${ty}" width="138" height="20" fill="#000" opacity=".18"/></g>
 ${c.wr?`<path d="M181 ${ty} v${th}" stroke="${c.topd}" stroke-width="6"/>${[30,70,110].map(y=>`<circle cx="194" cy="${ty+y}" r="7" fill="#ffd23f" stroke="${K}" stroke-width="3"/>`).join('')}`:''}
 ${k==='caetano'?`<rect x="142" y="404" width="78" height="44" rx="10" fill="#e8730f" stroke="${K}" stroke-width="5"/><path d="M160 438 l10 -16 l11 12 l10 -18 l10 22" fill="none" stroke="#ffd23f" stroke-width="7" stroke-linejoin="round"/>`:''}
 ${k==='mae'?`<path d="M150 ${ty} l31 34 l31 -34" fill="#fff" stroke="${K}" stroke-width="5" stroke-linejoin="round"/><circle cx="181" cy="${ty+80}" r="14" fill="#ffd23f" stroke="${K}" stroke-width="4"/><path d="M175 ${ty+80} l6 -6 l6 6 l-6 6z" fill="${c.top}"/>`:''}
 ${k==='duda'?`<path d="M140 ${ty+60} q41 30 82 0 v40 q-41 30 -82 0z" fill="#fff" opacity=".9" stroke="${K}" stroke-width="4"/><path d="M162 ${ty+82} l10 10 l18 -20" stroke="${c.top}" stroke-width="7" fill="none"/>`:''}
 <g transform="translate(0 ${P.cabecaY||0}) rotate(${P.cabeca||0} 181 330)"><rect x="42" y="176" width="26" height="54" rx="10" fill="${c.sk}" stroke="${K}" stroke-width="${W}"/><rect x="294" y="176" width="26" height="54" rx="10" fill="${c.sk}" stroke="${K}" stroke-width="${W}"/>
 ${c.earring?`<circle cx="50" cy="240" r="12" fill="none" stroke="${c.earring}" stroke-width="6"/><circle cx="312" cy="240" r="12" fill="none" stroke="${c.earring}" stroke-width="6"/>`:''}
 <rect x="58" y="56" width="246" height="262" rx="58" fill="url(#gs${id})" stroke="${K}" stroke-width="${W}"/>
 <g clip-path="url(#h${id})"><rect x="58" y="292" width="250" height="40" fill="${c.skd}" opacity=".3"/><rect x="72" y="150" width="10" height="56" rx="5" fill="#fff" opacity=".35"/></g>
 ${c.pearls?`<g fill="#fff" stroke="${K}" stroke-width="3">${[130,150,170,190,210,230].map((x,i)=>`<circle cx="${x+1}" cy="${326+Math.abs(i-2.5)*-3+8}" r="8"/>`).join('')}</g>`:''}
 ${hairFront(c.hair,c.hc)}
 ${c.phones?`<path d="M60 300 Q181 380 302 300" fill="none" stroke="#2a2a3a" stroke-width="12"/><rect x="40" y="282" width="34" height="44" rx="10" fill="#ff5d73" stroke="${K}" stroke-width="5"/><rect x="288" y="282" width="34" height="44" rx="10" fill="#ff5d73" stroke="${K}" stroke-width="5"/>`:''}
 ${c.freck?`<g fill="#c97c55">${[[96,228],[110,236],[100,244],[262,228],[248,236],[258,244]].map(p=>`<circle cx="${p[0]}" cy="${p[1]}" r="4.5"/>`).join('')}</g>`:''}
 ${c.wr?`<path d="M96 210 q10 6 20 0 M246 210 q10 6 20 0 M150 288 q31 10 62 0" stroke="${c.skd}" stroke-width="4" fill="none"/>`:''}
 ${1?`<ellipse cx="104" cy="240" rx="30" ry="16" fill="url(#gb${id})"/><ellipse cx="258" cy="240" rx="30" ry="16" fill="url(#gb${id})"/>`:''}
 ${(eye(132,150,e.eye)+eye(230,150,e.eye)).replaceAll('#3f8f3a',c.iris).replaceAll('#f4bf8e',c.sk)}
 ${c.lips&&!e.eye.closed&&!e.eye.sad?`<path d="M102 156 l-10 -8 M106 150 l-6 -12 M256 156 l10 -8 M252 150 l6 -12" stroke="${K}" stroke-width="5" stroke-linecap="round"/>`:''}
 ${brow(132,128+e.b[2]+(P.sobr||0),e.b[0],c.hc[2])}${brow(230,128+e.b[2]+(P.sobr||0),e.b[1],c.hc[2])}
 ${glasses}
 <path d="M176 222 q6 6 12 0" fill="none" stroke="${c.skd}" stroke-width="5" stroke-linecap="round"/>
 ${c.lips?mouth(e.m).replace('fill="none" stroke="'+K+'" stroke-width="9"','fill="none" stroke="#c22d4a" stroke-width="11"'):mouth(e.m)}
 ${e.sweat?`<path d="M300 96 q18 28 0 42 q-18 -14 0 -42z" fill="#8fe3ff" stroke="${K}" stroke-width="5"/>`:''}
 </g>${up?ARMS:''}</svg>`}
function dog(ex,o={}){const sh=['choque','medo'].includes(ex)||o.boca==='aberta'||o.boca==='media';return `<svg viewBox="0 0 300 300" width="216" height="216">
 <ellipse cx="150" cy="282" rx="110" ry="12" fill="#000" opacity=".22"/>
 <path d="M236 170 q40 -30 34 -70" stroke="${K}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M236 170 q40 -30 34 -70" stroke="#e8c48a" stroke-width="10" fill="none" stroke-linecap="round"/>
 <rect x="70" y="150" width="180" height="96" rx="20" fill="#e8c48a" stroke="${K}" stroke-width="${W}"/><rect x="180" y="160" width="50" height="40" rx="12" fill="#a8693a"/>
 ${[84,124,190,226].map(x=>`<rect x="${x}" y="232" width="30" height="44" rx="8" fill="#e8c48a" stroke="${K}" stroke-width="${W}"/>`).join('')}
 <rect x="20" y="40" width="150" height="140" rx="22" fill="#e8c48a" stroke="${K}" stroke-width="${W}"/>
 <path d="M14 50 q-10 70 22 92 l20 -70z" fill="#a8693a" stroke="${K}" stroke-width="${W}" stroke-linejoin="round"/><path d="M176 50 q10 70 -22 92 l-20 -70z" fill="#a8693a" stroke="${K}" stroke-width="${W}" stroke-linejoin="round"/>
 <rect x="104" y="58" width="48" height="56" rx="16" fill="#a8693a"/>
 ${eye(68,78,sh?{big:1,small:1}:{}).replaceAll('#3f8f3a','#4a2c14').replace(/width="56"/g,'width="40"').replace(/x="(\d+)" y="78"/,'x="48" y="78"')}
 ${eye(128,78,sh?{big:1,small:1}:{}).replaceAll('#3f8f3a','#4a2c14').replace(/width="56"/g,'width="40"').replace(/x="(\d+)" y="78"/,'x="108" y="78"')}
 <rect x="76" y="136" width="40" height="26" rx="12" fill="#2a1a12" stroke="${K}" stroke-width="4"/><rect x="84" y="140" width="12" height="7" rx="3" fill="#fff" opacity=".6"/>
 ${sh?`<rect x="84" y="164" width="24" height="18" rx="8" fill="#6e1626" stroke="${K}" stroke-width="4"/>`:`<path d="M84 166 q12 10 24 0" stroke="${K}" stroke-width="5" fill="none"/><rect x="88" y="168" width="18" height="26" rx="9" fill="#ff6f86" stroke="${K}" stroke-width="4"/>`}
 <rect x="40" y="176" width="112" height="16" rx="6" fill="#e8463c" stroke="${K}" stroke-width="5"/><circle cx="96" cy="200" r="11" fill="#ffd23f" stroke="${K}" stroke-width="4"/></svg>`}
