// Cenários do episódio "dia e noite": Terra girando com lado de dia e de noite, relógio de 24 h, velocidade da Terra, praia à noite.
const CONTS=[[.05,-.35,.34,.24],[.2,-.05,.22,.34],[.55,.2,.26,.2],[.8,-.32,.24,.2],[1,.28,.2,.26],[1.25,-.08,.32,.22],[1.5,.36,.22,.16],[1.72,-.42,.22,.14],[1.88,.05,.16,.2]];
// Terra de frente, girando (rot em voltas); luz do Sol vindo da esquerda. casa: longitude (voltas) de uma casinha marcada.
function terra(cx,cy,r,rot,{casa=null,luzes=true}={}){const id='tr'+(++_uid);let cont='',noite='',casaSvg='';
 for(const [u,v,w,h] of CONTS){const lon=(u/2-rot)*2*Math.PI,c=Math.cos(lon);if(c<.05)continue;const x=cx+r*Math.sin(lon),y=cy+v*r,rw=w*1.4*r*c,rh=h*1.3*r;
  cont+=`<ellipse cx="${(x+8).toFixed(1)}" cy="${y+8}" rx="${rw.toFixed(1)}" ry="${rh}" fill="#1f7a4a"/><ellipse cx="${x.toFixed(1)}" cy="${y}" rx="${rw.toFixed(1)}" ry="${rh}" fill="#4fcf7f"/><ellipse cx="${(x-rw*.25).toFixed(1)}" cy="${y-rh*.3}" rx="${(rw*.45).toFixed(1)}" ry="${rh*.35}" fill="#8fe8a8" opacity=".55"/>`;
  if(luzes&&x>cx+r*.12)for(let k=0;k<5;k++)noite+=`<circle cx="${(x+(k-2)*rw*.3).toFixed(1)}" cy="${(y+((k*37)%5-2)*rh*.18).toFixed(1)}" r="${(4+k%2*2)*c}" fill="#ffe680"/>`}
 if(casa!=null){const lon=(casa-rot)*2*Math.PI,c=Math.cos(lon);if(c>.1){const x=cx+r*Math.sin(lon),y=cy-r*.18,dia=x<cx+r*.08,s=c*1.1;
  casaSvg=`<g transform="translate(${x.toFixed(1)} ${y}) scale(${s.toFixed(3)})"><path d="M-34 0 V-40 L0 -70 L34 -40 V0Z" fill="#ff8a6a"/><path d="M-42 -38 L0 -78 L42 -38" stroke="#c8383a" stroke-width="12" fill="none" stroke-linecap="round"/><rect x="-10" y="-26" width="20" height="26" fill="${dia?'#6a3a1c':'#ffe680'}"/></g>
  <g transform="translate(${x.toFixed(1)} ${y-130*s})"><rect x="-95" y="-44" width="190" height="66" rx="33" fill="#120a30" opacity=".8"/><text y="2" text-anchor="middle" font-weight="900" font-size="44" fill="${dia?'#ffe14d':'#9fb8ff'}">${dia?'DIA':'NOITE'}</text></g>`}}
 return `<defs><clipPath id="${id}"><circle cx="${cx}" cy="${cy}" r="${r}"/></clipPath><linearGradient id="${id}s" x1="0" y1="0" x2="1" y2="0"><stop offset=".46" stop-color="#0a0830" stop-opacity="0"/><stop offset=".6" stop-color="#0a0830" stop-opacity=".78"/></linearGradient>
 <radialGradient id="${id}g"><stop offset=".8" stop-color="#7fe6ff" stop-opacity=".45"/><stop offset="1" stop-color="#7fe6ff" stop-opacity="0"/></radialGradient></defs>
 <circle cx="${cx}" cy="${cy}" r="${r*1.14}" fill="url(#${id}g)"/>${tri(elip(cx,cy,r,r),['#2f6fe0','#1d4ab0','#6fb2ff'],{s:0,l:r*.06})}
 <g clip-path="url(#${id})">${cont}<rect x="${cx-r}" y="${cy-r}" width="${2*r}" height="${2*r}" fill="url(#${id}s)"/>${noite}
 ${[-.55,.1,.5].map((v,i)=>{const sh=((rot*1.3+i*.37)%1)*2*r;return `<rect x="${(cx-r-60+sh).toFixed(1)}" y="${cy+v*r}" width="${r*.5}" height="${r*.07}" rx="${r*.035}" fill="#fff" opacity=".55"/>`}).join('')}</g>
 <circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="#bff0ff" stroke-width="6" opacity=".5"/>${casaSvg}`}
const sol=(x,y,r,t)=>`<circle cx="${x}" cy="${y}" r="${r*2.6+Math.sin(t*2)*15}" fill="url(#solg)"/>${tri(elip(x,y,r,r),['#ffd45a','#ff8a3a','#fff4b0'],{s:r*.18,l:r*.1})}`;
const espaco=t=>`<rect width="1080" height="1920" fill="url(#ceu)"/><circle cx="900" cy="400" r="420" fill="url(#neb2)"/><circle cx="150" cy="1500" r="380" fill="url(#neb)"/>${pintas(140,0,0,1080,1920,'#fff',.7,1.2,3.2,5)}${[[160,600,12],[930,520,16],[860,1500,12],[120,1800,9]].map(([x,y,r],i)=>brilho4(x,y,r*(.6+.4*Math.abs(Math.sin(t*2+i))))).join('')}`;
function relogio(x,y,R,ang,t,ini){const p=back((t-ini)/.4);if(t<ini)return '';
 return `<g transform="translate(${x} ${y}) scale(${p})">${tri(elip(0,0,R,R),['#f4f1ff','#b8b4e0','#ffffff'],{s:R*.1,l:R*.05})}<circle r="${R*.86}" fill="none" stroke="#2a1a3a" stroke-width="6" opacity=".25"/>
 ${Array.from({length:12},(_,i)=>`<rect x="-4" y="${-R*.82}" width="8" height="${R*.14}" rx="4" fill="#2a1a3a" transform="rotate(${i*30})"/>`).join('')}
 <rect x="-7" y="${-R*.55}" width="14" height="${R*.6}" rx="7" fill="#2a1a3a" transform="rotate(${ang/12})"/><rect x="-5" y="${-R*.75}" width="10" height="${R*.8}" rx="5" fill="#ff2f4f" transform="rotate(${ang})"/><circle r="12" fill="#2a1a3a"/></g>`}
const EIXO=(t)=>`<g opacity=".9"><path d="M300 1000 A300 70 0 0 0 780 1000" fill="none" stroke="#ffe14d" stroke-width="10" stroke-dasharray="26 20" stroke-dashoffset="${-t*80}"/><path d="M780 1000 l-8 -40 l40 22Z" fill="#ffe14d" transform="rotate(30 780 1000)"/></g>`;
Object.assign(CEN,{
 terra(t,k,ts){const rot=t*(k===2?.45:.12);return `${espaco(t)}${sol(-40,1000,190,t)}<path d="M150 1000 L1080 860 V1140Z" fill="#fff4b0" opacity=".05"/>${terra(560,1000,310,rot,{casa:k>=1?rot-.2+ts*.08:null})}
  ${k===0?EIXO(t)+etiqueta(560,1440,'a Terra gira',t,{ini:.8,ancora:'middle',tam:52}):''}${k===0?etiqueta(60,760,'Sol',t,{ini:.4}):''}
  ${k===2?relogio(220,1520,150,ts*30*360/6,t,t-ts+.2)+etiqueta(400,1500,'1 volta = 24 h',t,{ini:t-ts+.8,tam:50}):''}`},
 giro(t,k,ts){const cx=540,cy=2350,R=1150,ang=-t*6,obj=[[-30,'casa'],[-18,'arvore'],[-8,'casa'],[2,'arvore'],[12,'predio'],[22,'arvore'],[32,'casa'],[42,'arvore'],[-42,'predio']];
  const peca=(a,tp)=>`<g transform="rotate(${a} ${cx} ${cy}) translate(${cx} ${cy-R})">${tp==='casa'?tri('M-50 0 V-70 L0 -120 L50 -70 V0Z',['#ff8a6a','#c8583a','#ffb89a'],{s:10}):tp==='predio'?tri('M-45 0 V-230 H45 V0Z',['#6a7ae0','#4a52b0','#9aa8ff'],{s:12}):tri(elip(0,-130,60,70),['#2f9a5a','#1d6a40','#5fd08a'],{s:12})+'<rect x="-10" y="-70" width="20" height="70" fill="#6a3a1c"/>'}</g>`;
  const chao=`<g transform="rotate(${ang} ${cx} ${cy})">${tri(elip(cx,cy,R,R),['#3fbf6f','#25875a','#7fe8a0'],{s:0,l:30})}${obj.map(([a,tp])=>peca(a,tp)).join('')}${[-25,5,35].map(a=>`<g transform="rotate(${a} ${cx} ${cy}) translate(${cx} ${cy-R-240})">${nuvem(0,0,.7)}</g>`).join('')}</g>`;
  let barras='';if(k===1){const p1=eOut((ts-1)/1.2),p2=eOut((ts-2.2)/1.5);barras=`${etiqueta(60,620,'avião: 900 km/h',t,{ini:t-ts+.9,cor:'#fff',tam:44})}<rect x="60" y="660" width="${(520*p1).toFixed(0)}" height="40" rx="20" fill="#bff0ff"/>
   ${etiqueta(60,800,'Terra: 1.670 km/h',t,{ini:t-ts+2.1,tam:44})}<rect x="60" y="840" width="${(965*p2).toFixed(0)}" height="40" rx="20" fill="#ffe14d"/>
   <g transform="translate(${60+520*p1} 680) scale(${p1>0?1:0})"><path d="M-10 0 L50 -6 Q70 0 50 6Z M10 -4 L-10 -40 L4 -40 L30 -4Z M10 4 L-10 40 L4 40 L30 4Z M-30 -2 L-40 -20 L-32 -20 L-18 -2Z" fill="#fff"/></g>`}
  return `${espaco(t)}${barras}${chao}${k===0?etiqueta(540,900,'tudo gira junto!',t,{ini:.8,ancora:'middle',tam:54}):''}${k===1?etiqueta(60,1110,'no Equador',t,{ini:t-ts+3,cor:'#9fe8ff',tam:40}):''}`},
 praiaNoite(t,k,ts){return CEN.praia(t,k,ts,true)}});
EXPL.push('terra','giro');Object.assign(LUZ,{terra:'#ffd07a',giro:'#7fe6ff',praiaNoite:'#7fe6ff'});
CAPAS.terra=(t,l1,l2,ator)=>{const fs=s=>Math.min(150,980/(s.length*.74));
 return `${DEFS}${espaco(t)}${sol(-20,1250,230,t)}${terra(560,1300,360,t*.1)}<g transform="translate(960 760)">${tri(elip(0,0,90,90),['#f4f1ff','#b8b4e0','#ffffff'],{s:16,l:8})}<circle cx="-25" cy="-15" r="18" fill="#b8b4e0" opacity=".6"/><circle cx="25" cy="30" r="12" fill="#b8b4e0" opacity=".6"/></g>
 <g transform="translate(560 ${948+Math.sin(t*3)*6}) rotate(${Math.sin(t*2)*4}) scale(.5)">${ator}</g>
 <g transform="translate(${260+Math.sin(t*5)*12} ${900-Math.sin(t*5)*12}) rotate(200) scale(${back((t-.5)/.4)})"><path d="M0 -30 L120 -30 L120 -70 L210 0 L120 70 L120 30 L0 30Z" fill="#ff2f4f"/><path d="M0 10 L120 10 L120 30 L0 30Z M120 30 L120 70 L210 0 L175 0Z" fill="#c01f3a"/></g>
 <text x="540" y="250" text-anchor="middle" font-weight="900" font-size="${fs(l1)}" fill="#fff" style="paint-order:stroke" stroke="#120a30" stroke-width="16">${l1}</text>
 <text x="540" y="${250+fs(l2)*1.02}" text-anchor="middle" font-weight="900" font-size="${fs(l2)}" fill="#ffe14d" style="paint-order:stroke" stroke="#120a30" stroke-width="16">${l2}</text>`};
