// Cenários desenhados em código, 1080x1920, chão em y=1500. Estilo: contorno grosso, cores chapadas.
const CENARIOS=['rua','sala','cozinha','quarto','parque','escola','ciclo','luz','gelo'];
const _K='#16161d',_S=8;
const _r=(x,y,w,h,f,rx=0,sw=_S)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${f}" stroke="${_K}" stroke-width="${sw}"/>`;
const _janela=(x,y,w,h,ceu='#8fd8ff')=>_r(x,y,w,h,ceu,10)+`<path d="M${x+w/2} ${y} v${h} M${x} ${y+h/2} h${w}" stroke="${_K}" stroke-width="${_S}"/><path d="M${x+18} ${y+20} l40 -0 M${x+18} ${y+36} l24 0" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".7"/>`;
const _nuvem=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})" fill="#fff" stroke="${_K}" stroke-width="6"><rect x="0" y="30" width="200" height="60" rx="30"/><rect x="40" y="0" width="90" height="80" rx="40"/><rect x="100" y="14" width="80" height="70" rx="35"/></g>`;
const _arvore=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})">${_r(-22,120,44,180,'#8a5528',6)}${_r(-110,-60,220,200,'#3fae4a',40)}${_r(-70,-120,140,110,'#56c45e',36)}<rect x="-80" y="-40" width="40" height="60" rx="14" fill="#7ed67f"/></g>`;
function _ceu(c1='#8fd8ff',c2='#d8f3ff'){return `<defs><linearGradient id="ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c1}"/><stop offset="1" stop-color="${c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#ceu)"/>`}
function _parede(cor,listra){return `<rect width="1080" height="1500" fill="${cor}"/>${listra?Array.from({length:14},(_,i)=>`<rect x="${i*80}" y="0" width="40" height="1500" fill="${listra}" opacity=".35"/>`).join(''):''}<rect x="0" y="1440" width="1080" height="60" fill="#fff" stroke="${_K}" stroke-width="${_S}"/>`}
function _piso(cor,cor2){return `<rect x="0" y="1500" width="1080" height="420" fill="${cor}" stroke="${_K}" stroke-width="${_S}"/>`+Array.from({length:9},(_,i)=>`<path d="M${i*130} 1500 L${i*130-60} 1920" stroke="${cor2}" stroke-width="8"/>`).join('')}
const _CEN={
rua:()=>_ceu()+_nuvem(80,160)+_nuvem(700,260,.8)+
 [[0,520,200,'#ff9f6b'],[210,640,170,'#6bb7ff'],[700,560,180,'#ffd166'],[890,700,190,'#8fd18a']].map(([x,y,w,c])=>_r(x,y,w,1460-y,c,4)+Array.from({length:Math.floor((1400-y)/120)},(_,i)=>_r(x+30,y+40+i*120,46,60,'#fff7c2',6,5)+_r(x+w-76,y+40+i*120,46,60,'#fff7c2',6,5)).join('')).join('')+
 [[380,'#ff6f61','#ffd9a8'],[560,'#4f8de8','#fff1d6']].map(([x,t,c])=>_r(x+10,1050,160,410,c,4)+`<path d="M${x-10} 1060 L${x+90} 940 L${x+190} 1060Z" fill="${t}" stroke="${_K}" stroke-width="${_S}" stroke-linejoin="round"/>`+_r(x+60,1300,60,160,'#8a5528',6)+_janela(x+30,1120,110,100)).join('')+
 _r(-10,1450,1100,110,'#c9c9d6',0)+Array.from({length:9},(_,i)=>`<path d="M${i*130} 1450 v110" stroke="#9a9aab" stroke-width="6"/>`).join('')+
 `<rect x="-10" y="1560" width="1100" height="370" fill="#4a4a5a" stroke="${_K}" stroke-width="${_S}"/>`+Array.from({length:6},(_,i)=>`<rect x="${i*200+30}" y="1730" width="120" height="22" rx="6" fill="#ffd23f"/>`).join(''),
sala:()=>_parede('#ffe6b8','#ffd28a')+_janela(90,520,300,320)+_r(640,480,300,220,'#fff',6)+`<path d="M670 660 l80 -90 l60 60 l40 -40 l60 70z" fill="#56c45e" stroke="${_K}" stroke-width="5"/><circle cx="880" cy="540" r="26" fill="#ffd23f" stroke="${_K}" stroke-width="5"/>`+
 _r(560,1180,460,200,'#ff6f61',30)+_r(540,1120,90,330,'#e8574a',24)+_r(950,1120,90,330,'#e8574a',24)+_r(600,1280,380,120,'#ff8a7d',20)+_r(600,1100,380,110,'#ff8a7d',24)+
 _r(130,1000,18,440,'#16161d',4)+`<path d="M60 1000 L220 1000 L180 880 L100 880Z" fill="#ffd23f" stroke="${_K}" stroke-width="${_S}" stroke-linejoin="round"/>`+_r(70,1430,140,24,'#8a5528',8)+
 _piso('#c98a52','#a86f3e')+`<ellipse cx="540" cy="1690" rx="420" ry="110" fill="#4fb6c9" stroke="${_K}" stroke-width="${_S}"/><ellipse cx="540" cy="1690" rx="300" ry="70" fill="none" stroke="#fff" stroke-width="8" opacity=".6"/>`,
cozinha:()=>`<rect width="1080" height="1500" fill="#dff4ff"/>`+Array.from({length:12},(_,i)=>Array.from({length:6},(_,j)=>`<rect x="${i*90}" y="${720+j*90}" width="90" height="90" fill="none" stroke="#a9d6ee" stroke-width="5"/>`).join('')).join('')+
 _janela(380,300,320,300)+_r(70,300,240,300,'#ffbf5e',10)+_r(770,300,240,300,'#ffbf5e',10)+`<path d="M190 300 v300 M890 300 v300" stroke="${_K}" stroke-width="6"/>`+
 _r(40,560,400,30,'#c98a52',4)+_r(-10,1100,700,400,'#ffbf5e',6)+_r(-20,1060,720,60,'#f2f2f7',8)+[60,290,520].map(x=>_r(x,1160,180,280,'#ffcf80',8)+_r(x+130,1290,16,40,_K,6,0)).join('')+
 _r(300,980,120,90,'#8fd8ff',20)+_r(330,960,60,30,'#5ab0e0',10)+
 _r(740,700,300,800,'#f2f2f7',30)+`<path d="M740 1000 h300" stroke="${_K}" stroke-width="${_S}"/>`+_r(770,820,20,120,'#c9c9d6',8,5)+_r(770,1060,20,160,'#c9c9d6',8,5)+_r(860,760,70,70,'#ff6f61',8,5)+
 `<rect x="0" y="1500" width="1080" height="420" fill="#fff" stroke="${_K}" stroke-width="${_S}"/>`+Array.from({length:9},(_,i)=>Array.from({length:4},(_,j)=>(i+j)%2?`<rect x="${i*120}" y="${1500+j*105}" width="120" height="105" fill="#4fb6c9"/>`:'').join('')).join(''),
quarto:()=>_parede('#bfe6ff','#a3d8ff')+_janela(680,420,300,300,'#1d2a5a')+`<circle cx="900" cy="500" r="36" fill="#fff36b" stroke="${_K}" stroke-width="5"/>${[[740,470],[790,640],[930,650]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="7" fill="#fff"/>`).join('')}`+
 _r(90,420,220,300,'#ff6f61',10)+`<path d="${'M200 480 l18 40 l44 4 l-34 28 l12 44 l-40 -24 l-40 24 l12 -44 l-34 -28 l44 -4z'}" fill="#ffd23f" stroke="${_K}" stroke-width="5"/>`+
 _r(60,860,360,24,'#8a5528',6)+_r(90,790,60,70,'#4f8de8',10)+_r(170,760,50,100,'#ffd23f',10)+_r(240,800,110,60,'#56c45e',30)+
 _r(480,1160,560,240,'#4f8de8',20)+_r(480,1060,120,400,'#3466c4',16)+_r(620,1120,150,80,'#fff',30)+_r(560,1220,480,160,'#ffd23f',16)+`<path d="M600 1260 h420 M600 1320 h420" stroke="#f0a91c" stroke-width="8"/>`+
 _piso('#9ad3a0','#86c08c')+`<rect x="80" y="1600" width="420" height="200" rx="40" fill="#ff8fb1" stroke="${_K}" stroke-width="${_S}"/>`,
parque:()=>_ceu('#7fd0ff','#e0f6ff')+`<circle cx="880" cy="260" r="90" fill="#ffd23f" stroke="${_K}" stroke-width="${_S}"/>`+_nuvem(90,200)+
 `<path d="M-20 1220 Q270 1080 560 1220 T1100 1200 L1100 1500 L-20 1500Z" fill="#6fcf6a" stroke="${_K}" stroke-width="${_S}"/>`+_arvore(180,1060,1.1)+_arvore(900,1080,1)+
 _r(620,1000,20,460,'#e8463c',4)+_r(820,1000,20,460,'#e8463c',4)+_r(600,980,260,40,'#e8463c',10)+_r(690,1140,80,24,'#ffd23f',8)+`<path d="M700 1020 v120 M760 1020 v120" stroke="${_K}" stroke-width="5"/>`+
 _r(330,1330,300,40,'#c98a52',10)+_r(350,1370,24,90,'#8a5528',4)+_r(586,1370,24,90,'#8a5528',4)+_r(330,1270,300,40,'#c98a52',10)+
 `<rect x="-10" y="1500" width="1100" height="430" fill="#56c45e" stroke="${_K}" stroke-width="${_S}"/><path d="M380 1920 Q480 1700 540 1500 L700 1500 Q660 1700 760 1920Z" fill="#e8d29a" stroke="${_K}" stroke-width="${_S}"/>`+[[120,1650],[900,1600],[220,1820],[960,1820]].map(([x,y])=>`<path d="M${x} ${y} l10 -30 l10 30 l10 -24 l10 24" fill="none" stroke="#2f8a3a" stroke-width="6"/>`).join(''),
ciclo:(f=0)=>{const lbl=(x,y,t,c='#fff')=>`<text x="${x}" y="${y}" text-anchor="middle" font-family="Arial Black,Arial" font-weight="900" font-size="46" fill="${c}" stroke="${_K}" stroke-width="10" paint-order="stroke">${t}</text>`;
 const vapor=Array.from({length:5},(_,i)=>{const t=((f+i*14)%70)/70,x=120+i*55+Math.sin(f/8+i)*18,y=1280-t*560;return `<path d="M${x} ${y} q-18 -22 0 -44 q18 -22 0 -44" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity="${(Math.sin(Math.PI*t)*0.9).toFixed(2)}"/>`}).join('');
 const gotas=Array.from({length:14},(_,i)=>{const t=((f*1.6+i*37)%100)/100,x=640+(i*53)%300,y=830+t*470;return `<path d="M${x} ${y} q-10 18 0 26 q10 -8 0 -26z" fill="#4f8de8" stroke="${_K}" stroke-width="3"/>`}).join('');
 const raios=Array.from({length:8},(_,i)=>{const a=i*Math.PI/4+f/40;return `<path d="M${(170+Math.cos(a)*110).toFixed(0)} ${(260+Math.sin(a)*110).toFixed(0)} L${(170+Math.cos(a)*150).toFixed(0)} ${(260+Math.sin(a)*150).toFixed(0)}" stroke="#ffb31a" stroke-width="12" stroke-linecap="round"/>`}).join('');
 return _ceu('#7fd0ff','#e0f6ff')+raios+`<circle cx="170" cy="260" r="85" fill="#ffd23f" stroke="${_K}" stroke-width="${_S}"/>`+
 `<path d="M520 1300 L760 900 L880 1060 L960 960 L1100 1300Z" fill="#7a8a9a" stroke="${_K}" stroke-width="${_S}" stroke-linejoin="round"/><path d="M700 1000 L760 900 L820 1000 L790 980 L760 1010 L730 980Z" fill="#fff" stroke="${_K}" stroke-width="5"/>`+
 `<g transform="translate(600 640)"><g fill="#9aa6b8" stroke="${_K}" stroke-width="7"><rect x="0" y="60" width="420" height="130" rx="65"/><rect x="70" y="0" width="170" height="160" rx="80"/><rect x="200" y="30" width="160" height="140" rx="70"/></g></g>`+gotas+
 `<path d="M-20 1300 Q120 1270 260 1300 T540 1300 L560 1500 L-20 1500Z" fill="#3fa4e0" stroke="${_K}" stroke-width="${_S}"/><path d="M40 1360 q40 -20 80 0 M240 1400 q40 -20 80 0 M120 1450 q40 -20 80 0" stroke="#fff" stroke-width="7" fill="none" opacity=".7"/>`+vapor+
 `<rect x="-10" y="1500" width="1100" height="430" fill="#56c45e" stroke="${_K}" stroke-width="${_S}"/>`+
 lbl(250,1240,'MAR')+lbl(300,760,'VAPOR ↑')+lbl(810,620,'NUVEM','#ffd23f')+lbl(1000,1240,'CHUVA ↓')},
luz:(f=0)=>{const lbl=(x,y,t,c='#fff',fs=44)=>`<text x="${x}" y="${y}" text-anchor="middle" font-family="Arial Black,Arial" font-weight="900" font-size="${fs}" fill="${c}" stroke="${_K}" stroke-width="10" paint-order="stroke">${t}</text>`;
 const cores=['#e8463c','#ff8a1f','#ffd23f','#56c45e','#4f8de8','#3a4fc4','#8a4fd0'];
 const feixe=cores.map((c,i)=>`<path d="M230 ${640+i*9} L600 ${900+i*9}" stroke="${c}" stroke-width="9"/>`).join('');
 const mol=[[620,930],[760,860],[880,1010],[700,1080],[960,880],[820,1160],[600,1200]];
 const ondas=mol.map(([x,y],i)=>{const t=((f+i*9)%45)/45;return `<circle cx="${x}" cy="${y}" r="${(16+t*90).toFixed(0)}" fill="none" stroke="#2f7cf0" stroke-width="8" opacity="${(1-t).toFixed(2)}"/>`}).join('')+mol.map(([x,y])=>`<circle cx="${x}" cy="${y}" r="16" fill="#fff" stroke="${_K}" stroke-width="5"/>`).join('');
 const raios=Array.from({length:8},(_,i)=>{const a=i*Math.PI/4+f/40;return `<path d="M${(150+Math.cos(a)*105).toFixed(0)} ${(640+Math.sin(a)*105).toFixed(0)} L${(150+Math.cos(a)*145).toFixed(0)} ${(640+Math.sin(a)*145).toFixed(0)}" stroke="#ffb31a" stroke-width="12" stroke-linecap="round"/>`}).join('');
 return _ceu('#5fb4ff','#cfeaff')+raios+`<circle cx="150" cy="640" r="80" fill="#fff6c2" stroke="${_K}" stroke-width="${_S}"/>`+
 `<path d="M230 630 L600 890 L600 960 L230 700Z" fill="#fff" opacity=".85" stroke="${_K}" stroke-width="5"/>`+feixe+ondas+
 `<path d="M-20 1380 Q540 1290 1100 1380 L1100 1500 L-20 1500Z" fill="#6fcf6a" stroke="${_K}" stroke-width="${_S}"/><rect x="-10" y="1500" width="1100" height="430" fill="#56c45e" stroke="${_K}" stroke-width="${_S}"/>`+
 lbl(300,820,'LUZ DO SOL',"#ffd23f")+lbl(300,880,'(todas as cores)','#fff',34)+lbl(800,800,'AR')+lbl(780,1290,'O AZUL SE ESPALHA','#8fd8ff')},
gelo:(f=0)=>{const lbl=(x,y,t,c='#fff',fs=44)=>`<text x="${x}" y="${y}" text-anchor="middle" font-family="Arial Black,Arial" font-weight="900" font-size="${fs}" fill="${c}" stroke="${_K}" stroke-width="10" paint-order="stroke">${t}</text>`;
 const bob=Math.sin(f/12)*8;
 const agua=Array.from({length:30},(_,i)=>{const x=110+(i%6)*52+Math.sin(f/3+i*1.7)*7,y=1080+Math.floor(i/6)*62+Math.cos(f/2.6+i)*7;return `<circle cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" r="13" fill="#2f7cf0" stroke="${_K}" stroke-width="3"/>`}).join('');
 const gel=[[0,0],[56,0],[28,48],[-28,48],[84,48],[0,96],[56,96]].map(([x,y])=>`<circle cx="${180+x}" cy="${920+y+bob}" r="13" fill="#2f7cf0" stroke="${_K}" stroke-width="3"/>`).join('')+`<path d="M180 ${920+bob} L236 ${920+bob} L264 ${968+bob} L236 ${1016+bob} L180 ${1016+bob} L152 ${968+bob}Z" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="8 8"/>`;
 return `<rect width="1080" height="1500" fill="#dff4ff"/>`+
 `<path d="M70 760 L470 760 L440 1440 L100 1440Z" fill="#cfeeff" stroke="${_K}" stroke-width="${_S}" stroke-linejoin="round"/><path d="M84 1000 L456 1000 L440 1440 L100 1440Z" fill="#8fd0ff" stroke="${_K}" stroke-width="5"/>`+agua+
 `<rect x="120" y="${880+bob}" width="210" height="190" rx="22" fill="#eafaff" opacity=".9" stroke="${_K}" stroke-width="${_S}"/>`+gel+
 `<rect x="560" y="700" width="480" height="740" fill="#8fd8ff" stroke="${_K}" stroke-width="${_S}"/><rect x="560" y="900" width="480" height="540" fill="#2f7cf0" stroke="${_K}" stroke-width="${_S}"/>`+
 `<g transform="translate(0 ${bob*0.6})"><path d="M760 900 L790 820 L840 840 L870 900Z" fill="#fff" stroke="${_K}" stroke-width="6" stroke-linejoin="round"/><path d="M760 900 L870 900 L960 1060 L920 1300 L760 1360 L640 1220 L660 1020Z" fill="#cfeeff" opacity=".9" stroke="${_K}" stroke-width="6" stroke-linejoin="round"/></g>`+
 `<rect x="-10" y="1500" width="1100" height="430" fill="#fff" stroke="${_K}" stroke-width="${_S}"/>`+
 lbl(225,740,'GELO','#fff')+lbl(270,1150,'ÁGUA','#fff')+lbl(800,670,'ICEBERG','#fff')+lbl(800,1300,'90% EMBAIXO','#ffd23f',40)+lbl(400,940,'← espaço','#ffd23f',34)},
escola:()=>`<rect width="1080" height="1500" fill="#bfe8c4"/>`+_r(-10,1100,1100,400,'#9ad3a0',0)+_r(110,360,860,480,'#2f6b4f',14)+_r(90,340,900,520,'none',18)+`<rect x="100" y="350" width="880" height="500" rx="14" fill="none" stroke="#c98a52" stroke-width="22"/>`+
 `<g stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"><path d="M200 460 h80 M240 460 v120"/><path d="M340 520 q40 -60 80 0 q40 60 80 0"/><circle cx="700" cy="520" r="60"/><path d="M820 470 l40 100 l40 -100"/><path d="M200 700 h300" opacity=".6"/></g>`+_r(400,860,280,20,'#c98a52',6)+
 `<circle cx="920" cy="200" r="70" fill="#fff" stroke="${_K}" stroke-width="${_S}"/><path d="M920 200 v-44 M920 200 h30" stroke="${_K}" stroke-width="8" stroke-linecap="round"/>`+
 [[40,1240],[760,1240]].map(([x,y])=>_r(x,y,280,40,'#ffbf5e',8)+_r(x+20,y+40,24,220,'#8a5528',4)+_r(x+236,y+40,24,220,'#8a5528',4)+_r(x+60,y-40,120,40,'#4f8de8',6,5)).join('')+
 _piso('#e8d29a','#d4bb7d')}
function cenario(nome,f=0){if(!_CEN[nome])throw new Error('Cenário desconhecido: '+nome);return `<svg viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">${_CEN[nome](f)}</svg>`}
