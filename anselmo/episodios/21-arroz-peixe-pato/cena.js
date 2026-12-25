import * as T from 'three';import {filme} from '../../motor/filme.js';import {mk,mat} from '../../motor/anselmo.js';import {Peca,cx,cil,esf,ss,mix,lim,pop,rnd,V} from '../../motor/base.js';
import {CHAO,chao,serra,mata,povo,terracos,tufo,espiga,pato,cesto,quintal,vc} from '../../motor/antigo.js';import {peixe,abelhaG} from '../../motor/sitio.js';import {plantas} from '../../motor/objetos.js';import {lagarta} from '../../motor/estacoes.js';
const {sin,cos,PI,abs,floor}=Math,F=await filme({SEG:72.57,CORTE:77.06}),{ig,em,t}=F,vm='#d8232f',vr='#2c8a3f',az='#1f63b5',lj='#e4572e',mr='#7a4a22',pr='#2a2a2e';
const AG=(o=.7)=>new T.MeshStandardMaterial({color:0x35b2e0,transparent:true,opacity:o,roughness:.06,emissive:0x1f7fb8,emissiveIntensity:.32,depthWrite:false});
// ---- morro com terraços, mata no topo, aldeia no meio, arrozal no pé
const M=F.cena('morro'),TE=terracos(M,{agua:1,topo:0x6d8f3a,face:0x8aa54a,face2:0x7c9842,beira:0xa8683c}),NV=11,Y=TE.y;chao(M,CHAO.grama(),{});serra(M,[0x6fa878,0x7fb488,0x5f9a6a],{h:15,z:-46});
const floresta=mata(M,{n:26,z:-19.6,w:27,s:1.5,y:Y(10)-.1,dz:6});
const liso=(()=>{const g=new T.PlaneGeometry(30,26,60,50);g.rotateX(-PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i)-11.4,d=TE.fr(0,x)-z;p.setXYZ(i,x,Math.min(9.6,Math.max(-.3,d*.5+.95+.25*sin(x*1.3+z*.9))),z)}g.computeVertexNormals();return mk(g,mat(0x8fae4a,{flatShading:true}),M)})();
const casaH=()=>{const p=new Peca().add(cx(1.25,.85,1.0),0xc98a52,[0,.42,0]).add(cx(.3,.55,.04),0x6b3f22,[-.2,.28,.51]).add(cx(.24,.24,.04),0x5a3420,[.32,.5,.51]).add(new T.ConeGeometry(1.12,.9,4),0xd8a846,[0,1.27,0],[0,PI/4,0],[1,1,.86]).add(new T.ConeGeometry(.62,.5,4),0xe8c05e,[0,1.62,0],[0,PI/4,0],[1,1,.86]);return p};
[[-3.2,5],[-1.2,5],[.9,5],[3.0,5],[-2.2,6],[0,6],[2.0,6],[4.1,6],[-4.3,6]].forEach(([x,i],k)=>{const h=casaH().malha(M,x,Y(i),TE.fr(i,x)-1.0,{flatShading:true});h.rotation.y=(rnd(k)-.5)*.5});[5,6].forEach(i=>TE.aguas[i].visible=false);
const arrozM=M.inst(tufo(0x5fbf3f,0x86d957,.5).geo(),vc(),760);{let k=0;for(let i=0;i<11;i++){if(i===5||i===6)continue;for(let j=0;j<2;j++)for(let x=-10.5;x<10.5;x+=.55)arrozM.poe(k++,x+.2*rnd(k),Y(i),TE.fr(i,x)-.45-j*.55,1.05,0,rnd(k)*6)}}
const queda=M.inst(cx(.5,1,.06),AG(.85),24);
// arrozal do pé do morro
const lodo=mk(new T.PlaneGeometry(9,8.4),mat(0x7a5434,{roughness:1}),M,0,.02,7.4);lodo.rotation.x=-PI/2;const agua=mk(new T.PlaneGeometry(9,8.4,1,1),AG(.86),M,0,.16,7.4);agua.rotation.x=-PI/2;agua.castShadow=false;
{const p=new Peca();for(const[x,z,l,r]of[[0,3.15,9.4,0],[0,11.65,9.4,0],[-4.6,7.4,8.8,1],[4.6,7.4,8.8,1]])p.add(new T.CapsuleGeometry(.2,l,5,14),0xb27a4a,[x,.06,z],r?[PI/2,0,0]:[0,0,PI/2]);p.malha(M)}
const MU=[];for(let j=0;j<7;j++)for(let i=0;i<13;i++)MU.push([-4+i*.66,3.8+j*.55]);const muda=M.inst(tufo(0x5fbf3f,0x8fe05a,.5).geo(),vc(),MU.length);
const H=[{roupa:0x26305f,barra:0xe0452f,cabeca:'turbante',pele:0xd9a27a},{roupa:0x1f4f6a,barra:0xf2b52a,cabeca:'turbante',cor2:0xf2b52a,pele:0xc98d62},{roupa:0x2a3566,barra:0x3fb0a0,cabeca:'palha',pele:0xd9a27a},{roupa:0x26305f,barra:0xf06a9a,cabeca:'turbante',cor2:0xf06a9a,pele:0xe0b088}].map(o=>{const p=povo(o);M.add(p.g);return p});
const PX=[0xf08a3c,0xe8452f,0xffc04a,0xf08a3c,0xf6f0e4].map(c=>{const p=peixe(c);M.add(p.g);return p}),PT=[0xffffff,0xf4e2b8,0xffffff,0xc98a52].map(c=>{const p=pato(c);M.add(p.g);return p}),anel=M.inst(new T.TorusGeometry(1,.035,6,34),mat(0xffffff,{transparent:true,opacity:.6}),16),gotas=M.inst(esf(.04,8,6),AG(.95),60);
const cestos=[[-.02,0],[.72,0],[1.46,0]].map(([x],i)=>{const g=new T.Group();M.add(g);cesto([0xc98f4a,0xb9793f,0xd8a24a][i]).malha(g);return g});{const e=espiga(0xf3cf5a,.5);for(let i=0;i<7;i++)e.malha(cestos[0],.11*cos(i*2.4),.12,.11*sin(i*2.4)).rotation.set(.2*sin(i),i,.2*cos(i));for(let i=0;i<4;i++){const p=peixe([0xf08a3c,0xe8452f,0xffc04a,0xf08a3c][i]);p.g.position.set(-.1+.07*i,.27+.03*(i%2),.05*(i%2));p.g.rotation.set(-.9,1.2-i*.7,0);p.g.scale.setScalar(1.15);cestos[1].add(p.g)}const d=pato();d.g.position.set(0,.12,0);d.g.rotation.y=.5;d.g.scale.setScalar(1.15);cestos[2].add(d.g);cestos[2].d=d}
// ---- perfil: três degraus cortados
const E=F.cena('perfil');chao(E,CHAO.grama(),{z:-121.2,y:0});serra(E,[0x6fa878,0x7fb488],{h:10,z:-30});mata(E,{n:14,z:-13,w:26});
const DG=[[-1.55,2.05],[0,1.1],[1.55,.15]],nivel=[];{const p=new Peca();DG.forEach(([x,y],i)=>{const X=x+(i-1)*.0;p.add(cx(i===0?6:1.75,y+4,5),0x9a5f38,[i===0?X-2.12:X,(y-4)/2,-2.5]).add(cx(i===0?6:1.75,.16,5.01),0x5a3722,[i===0?X-2.12:X,y-.08,-2.5]);p.add(new T.CapsuleGeometry(.17,5,6,16),0xb9743f,[X+.72,y+.03,-2.55],[PI/2,0,0],[1,1,.8])});p.add(cx(9,4,5),0x9a5f38,[6.9,-2.0,-2.5]);for(let i=0;i<150;i++){const x=-4+8*rnd(i),y=-3+5*rnd(i+50),l=x<-.7?2:x<.8?1.05:x<2.4?.1:-.05;if(y<l-.25)p.add(new T.IcosahedronGeometry(.045+.06*rnd(i+9),0),i%2?0xb9794a:0x7a4828,[x,y,.0],[i,i,0],[1,.7,.4])}p.malha(E)}
DG.forEach(([x,y],i)=>{const w=i?1.42:5.7,a=mk(cx(w,1,4.96),AG(.6),E,i?x-.1:x-2.2,y,-2.5);a.castShadow=false;a.y=y;nivel.push(a)});const mudaE=E.inst(tufo(0x5fbf3f,0x8fe05a,.6).geo(),vc(),60);{let k=0;DG.forEach(([x,y])=>{for(let j=0;j<4;j++)for(let i=0;i<3;i++)mudaE.poe(k++,x-.55+i*.42,y,-.35-j*.7,1,0,k)})}const cai=E.inst(cx(.11,1,1.1),AG(.85),3);
// ---- aquário: corte do arrozal
const Q=F.cena('aqua');chao(Q,CHAO.grama(),{z:-124.5,y:.9});serra(Q,[0x6fa878,0x7fb488],{h:12,z:-34,y:0});mata(Q,{n:16,z:-13,w:28,y:.8});
{const p=new Peca().add(cx(16,3,4.5),0x7a4b2c,[0,-1.5,-2.25]).add(cx(16,.16,4.52),0x55321f,[0,-.08,-2.25]).add(new T.CapsuleGeometry(.3,16,6,14),0xb27a4a,[0,.85,-4.6],[0,0,PI/2]);for(let i=0;i<160;i++)p.add(new T.IcosahedronGeometry(.04+.05*rnd(i),0),i%2?0x9a6238:0x5a3520,[(rnd(i*3)-.5)*8,-.25-2.4*rnd(i*7),.0],[i,i,0],[1,.7,.4]);p.malha(Q)}
const aq=mk(cx(16,1.0,4.4),AG(.34),Q,0,.5,-2.2);aq.castShadow=false;const sup=mk(new T.PlaneGeometry(16,4.4),AG(.45),Q,0,1.0,-2.2);sup.rotation.x=-PI/2;sup.castShadow=false;
const AR=[];for(let j=0;j<3;j++)for(let i=0;i<9;i++)AR.push([-3.4+i*.85+(j%2)*.4,-.55-j*1.15]);const arrozQ=Q.inst(tufo(0x4fae3a,0x86d957,1.75,9,.2).geo(),vc(),AR.length);const cachos=Q.inst(espiga(0xf3cf5a,1.45).geo(),vc(),AR.length);
const matoQ=[[-.55,-.2],[.95,-.25],[.35,-.35]].map(([x,z])=>{const m=tufo(0xa8c23a,0xc9d84a,.42,8,.7).malha(Q,x,0,z);return m}),bicho=[0,1,2].map(i=>{const g=lagarta();const o=g.isObject3D?g:g.malha(Q);if(!o.parent)Q.add(o);o.scale.setScalar(.42);return o}),PQ=[0xf08a3c,0xe8452f,0xffc04a].map(c=>{const p=peixe(c);Q.add(p.g);return p}),DQ=[0xffffff,0xf4e2b8].map(c=>{const p=pato(c);Q.add(p.g);return p});const pelota=Q.inst(esf(.045,10,8),mat(0x6b4526),40),brilho=Q.inst(esf(.04,8,6),new T.MeshBasicMaterial({color:0xffe36a}),40);
// ---- quintal de hoje com barranco
const Z=F.cena('quintal');quintal(Z,{casaX:-3.6});const TQ=terracos(Z,{n:4,dz:1.15,dy:.55,W:3.4,face:0xa8683c,topo:0x5a3722,beira:0xc98a52});TQ.niveis.forEach(n=>n.position.x=1.9);
const rampa=(()=>{const g=new T.PlaneGeometry(6.9,8,26,34);g.rotateX(-PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i)-2.6,d=TQ.fr(0,x)-z;p.setXYZ(i,x+1.9,Math.min(2.5,Math.max(-.1,d*.5+.66-.34*Math.pow(abs(sin(x*1.9+.4*sin(z*1.3))),3)+.1*rnd(i))),z)}g.computeVertexNormals();return mk(g,mat(0xb8733f,{flatShading:true,side:2}),Z)})();
const touca=Z.inst(tufo(0x74b94a,0xa8c23a,.3,7,.6).geo(),vc(),26);
const horta=[];for(let i=0;i<4;i++)for(let k=0;k<6;k++){const x=-2.3+k*.9,m=plantas[['alface','couve','cebolinha','tomate'][i]]().malha(Z,x+1.9,TQ.y(i),TQ.fr(i,x)-.55);m.e=[1.5,1.05,1.15,1][i];m.i=i;m.k=k;horta.push(m)}
const enx=Z.inst(cx(.16,.035,.7),AG(.95),30);
const L=(x,y)=>[x,y];
// ================= planos
F.plano('ini',0,'morro',['dedo',-.3,8.2,0,.2],[3.5,.42]);
F.plano('mil',em(3.1)-.1,'morro',null,{de:[3.5,10,25],para:[2,9.4,22.5],alvo:[0,5.2,-8]},{longe:1,sombra:12});
F.plano('chi',ig('aqui')-.1,'morro',['lado',-.2,10.4,.1,.1],[3.7,.5],{});
F.plano('mor',em(8.5)-.1,'morro',null,{de:[1.6,2.2,13.6],para:[1.3,2.0,12.9],alvo:[.2,3.9,0]},{longe:1,sombra:12});
F.plano('esc',ig('fizeram')-.15,'morro',null,{de:[2.5,8.4,25],para:[1.5,9.2,23.4],alvo:[0,4.4,-7]},{longe:1,sombra:12,treme:ig('fizeram')+.1});
F.plano('bar',em(13.0)-.1,'perfil',null,{de:[.3,3.6,5.0],para:[-.35,3.35,4.4],alvo:[-1.0,1.75,-.4]},{sombra:6});
F.plano('enc',ig('encheu')-.1,'perfil',null,{de:[1.1,3.2,8.4],para:[.7,3.0,7.8],alvo:[.55,1.35,-.4]},{sombra:7});
F.plano('bom',em(19.7)-.1,'morro',['dedo',0,12.3,0,.6],[2.7],{nega:.25});
F.plano('ond',ig('mas')-.1,'morro',null,{de:[-1.5,3,20],para:[0,13.5,14],alvo:[0,1.5,0],alvo2:[0,10.4,-16]},{longe:1,sombra:14});
F.plano('cim',em(23.5)-.1,'morro',['cima',-.2,TE.fr(9,0)-.7,.1,0,Y(9)],[3.7,.35],{longe:1});
F.plano('beb',em(27.3)-.1,'morro',null,{de:[1.5,13.6,-3.6],para:[.8,13.0,-5],alvo:[0,10.6,-18.5]},{longe:1,chuva:1,chuvaY:8.5,ceu:{cinza:.55},sombra:10});
F.plano('cam',em(30.2)-.1,'morro',null,{de:[0,10.6,25],para:[0,10.2,23],alvo:[0,6.0,-8]},{longe:1,sombra:12});
F.plano('cui',em(35.0)-.1,'morro',['abre',0,10.2,0,0],[4.5]);
F.plano('mud',em(36.4)-.1,'morro',null,{de:[2.6,3.4,11.8],para:[2.0,3.0,11.0],alvo:[-.1,.75,6.0]},{sombra:6});
F.plano('doi',ig('dói')-.1,'morro',['cintura',0,8.2,0,.9],[2.7],{nega:.15});
F.plano('bon',em(42.1)-.25,'morro',['abre',-.1,8.2,.1,0],[3.0]);
F.plano('sol',em(43.9)-.1,'morro',null,{de:[1.6,2.6,11.4],para:[1.2,2.2,10.4],alvo:[0,.45,7.2]},{sombra:5});
F.plano('pei',em(46.8)-.1,'aqua',null,{de:[.7,1.5,4.3],para:[.35,1.2,3.3],alvo:[.1,.75,-.4]},{sombra:5});
F.plano('pat',em(49.3)-.25,'aqua',null,{de:[.6,1.9,3.6],para:[.35,1.75,2.8],alvo:[.08,1.42,-.5]},{sombra:4});
F.plano('adu',em(52.2)-.25,'aqua',null,{de:[.4,1.9,5.2],para:[.2,1.7,4.6],alvo:[0,.75,-.4]},{sombra:5});
F.plano('col',em(54.3)-.1,'morro',['lado',-.8,12.3,.1,0],[4.7,.72]);
F.plano('ter',em(58.6)-.1,'quintal',['lado',-1.75,1.9,.35,.3],[4.6,.55,.5,-.12]);
F.plano('deg',em(60.4)-.1,'quintal',null,{de:[.6,3.6,8.4],para:[1.1,3.3,7.4],alvo:[1.7,1.15,-1.4]},{sombra:7,treme:em(60.6)});
F.plano('agu',em(61.5)-.25,'quintal',null,{de:[-1.1,3.4,5.6],para:[-.5,3.0,4.9],alvo:[1.8,1.0,-1.6]},{sombra:6,chuva:1,ceu:{cinza:.5}});
F.plano('iro',em(65.0)-.1,'quintal',['cintura',-.9,2.4,.05,.8],[2.7,0,.22,-.1],{nega:.2});
F.plano('cmt',ig('comenta')-.1,'morro',['dedo',0,12.3,0,.05],[3.4],{astro:[]});
F.plano('seg',t.seg,'morro',['cima',0,12.3,0,.05],[3.8,0,.2,0,.38]);
F.plano('insc',t.insc,'morro',['cima',0,12.3,0,.05],[3.8,0,.2,0,.38]);
// ================= textos
F.tit('TUDO NA<br>MESMA ÁGUA?',ig('tudo')-.1);F.tit('+ DE 1.000<br>ANOS!',em(3.7)-.2);F.tit('E FIZERAM…',ig('reclamar')-.1);F.tit('UMA ESCADA!',ig('escada')-.25);F.tit('SEM BOMBA!',ig('bomba')-.1,ig('represa')-.35);F.tit('SEM REPRESA!',ig('represa')-.3);F.tit('DE ONDE VEM<br>A ÁGUA?',ig('onde')-.05);F.tit('UM CUIDA<br>DO OUTRO!',ig('cuida')-.15);F.tit('AI, MINHAS<br>COSTAS!',ig('dói'));F.tit('PEIXE E PATO<br>NO ARROZAL!',ig('soltam'));F.tit('QUÁ! QUÁ!',ig('gritando')-.2);F.tit('3 COLHEITAS!',em(54.3)+2.6);F.tit('FAZ DEGRAU!',em(60.6)-.2);F.tit('E A TERRA<br>FICA!',em(63.1)-.1);F.tit('PROBLEMA?!',ig('problema')-.1);F.tit('COMENTA<br>“ARROZ”',ig('comenta'),t.seg);
F.rot('chi','SUL DA CHINA',vm,{b:ig('povo')-.1});F.rot('chi','POVO HANI',az,{a:ig('povo')-.05});F.rot('bar','BARRANQUINHO DE BARRO',mr,{a:ig('barranquinho')-.1});F.rot('enc','ENCHEU UM…',az,{b:em(18.0)-.05});F.rot('enc','…DESCE PRO OUTRO',az,{a:em(18.0)});F.rot('cim','A MATA FICOU',vr,{a:ig('mata')-.1});F.rot('beb','BEBE A CHUVA',az,{b:em(28.8)-.05});F.rot('beb','SOLTA DEVAGARINHO',vr,{a:em(28.8)});
F.rot('cam','MATA',vr,{a:em(31.5)-.05,y:null,p:[0,13.6,-20]});F.rot('cam','ALDEIA',mr,{a:ig('aldeia')-.05,y:null,p:[0,8.6,-10]});F.rot('cam','ARROZ',lj,{a:em(33.8)-.05,y:null,p:[0,2.2,-1]});F.rot('mud','MUDA POR MUDA',vr,{a:em(37.1)-.1});F.rot('pei','COME O BICHO',lj,{a:ig('come')-.05,b:em(48.5)-.35});F.rot('pei','E O MATO',vr,{a:em(48.5)-.3});F.rot('pat','FAZ A MESMA COISA',lj,{b:ig('gritando')-.25});F.rot('adu','ADUBO DE GRAÇA',mr,{a:em(53.7)-.5});
F.rot('col','ARROZ',lj,{a:em(55.6)-.05,b:em(56.3)-.05});F.rot('col','PEIXE',az,{a:em(56.3)-.05,b:em(56.9)-.05});F.rot('col','PATO',vr,{a:em(56.9)-.05,b:em(54.3)+2.55});F.rot('ter','BARRANCO NO TERRENO?',mr);F.rot('agu','A ÁGUA PARA DE CORRER',az,{b:em(63.1)-.15});
F.forte('arroz','peixe','pato','mil','china','hani','escada','barranquinho','água','represa','mata','chuva','aldeia','barro','costas','bicho','mato','gritando','adubo','degrau','terra','problema');
// ================= animação
const TQd=em(60.6)-.25;
F.roda(({x,u,n,é,dur,N,k})=>{
 const esc=é('esc')?ss(.1,1.0,u):1,semT=é('mor');liso.visible=semT||(é('esc')&&esc<1);liso.position.y=é('esc')?-10*esc:0;TE.niveis.forEach((g,i)=>g.visible=!semT);TE.niveis.forEach((g,i)=>g.position.y=i*TE.dy+(é('esc')?-2.4*(1-ss(.1+i*.06,.65+i*.06,u)):0));
 TE.aguas.forEach((a,i)=>{const on=i!==5&&i!==6;a.visible=on&&(!é('esc')||u>1.0+(10-i)*.07)&&!semT});arrozM.visible=!semT&&(!é('esc')||u>1.1);M.children.forEach(c=>{if(c.geometry&&c.position.y>3&&c.position.z<-6&&c!==liso)c.visible=!semT&&(!é('esc')||u>.9)});floresta.position.y=semT?.35:é('esc')?.35*(1-esc):0;
 for(let i=0;i<24;i++){const l=1+floor(i/2.4),X=[-1.7,2.3,-5,5.5][i%4]+.4*sin(i);if(l>10||l===6||l===7||semT||(é('esc')&&u<1.4)){queda.poe(i,0,0,0,0);continue}const h=TE.dy;queda.poe(i,X,l*TE.dy+h/2-.02,TE.fr(l,X)+.13,[1+.1*sin(x*9+i),h*1.05,1])}
 // arrozal do pé
 const col=é('col','cmt','seg','insc','bom');agua.position.y=.16+.006*sin(x*2.2);const sem=é('mud');MU.forEach(([X,Z],i)=>{const r=floor(i/13),c=i%13,b=(é('ini','doi','bon','cui')&&Z>6.6&&abs(X)<1.0)||(é('sol')&&Z>6.3&&abs(X)<1.35),s=sem?pop(.15+(c*.1+r*.05),u,.25)*(r<4?1:0):b?0:1;muda.poe(i,X,.04,Z,s*(1+.03*sin(x*2+i)),0,i,.05*sin(x*1.6+X))});
 H.forEach(h=>h.g.visible=false);const poe=(i,...a)=>{H[i].g.visible=true;return H[i].poe(...a)};
 if(é('chi')){const p=pop(ig('povo')-t.chi-.1,u,.3);if(p>.02){poe(0,.62,10.2,-.15,0,p).gesto(-.2,-2.5+.35*sin(x*9));poe(3,1.35,9.6,-.3,0,p).gesto(0,-.2)}}
 if(é('mor'))[[-.75,8.6],[.15,8.9],[1.05,8.5]].forEach(([X,Z],i)=>poe(i,X,Z,PI+(i-1)*.12).gesto(i===1?-2.3:0,i===0?-2.5+.1*sin(x*5):0));
 if(é('cui')){poe(1,-.68,9.75,.25).gesto(0,-.5);poe(3,.7,9.75,-.25).gesto(-.5,0)}
 if(é('mud'))[[-1.3,6.4],[-.1,6.7],[1.05,6.35]].forEach(([X,Z],i)=>{const h=poe([0,2,3][i],X+.25*sin(u*.9+i),Z,PI*.94+i*.06,-.08);const m=abs(sin(x*4+i*1.3));h.g.rotation.x=0;h.g.rotation.order='YXZ';h.g.rotation.x=.75+.12*m;h.gesto(-1.25-.35*m,-1.1-.35*(1-m))});
 if(é('doi'))poe(2,1.0,6.6,.3,-.05).gesto(-.3,-.3);
 PX.forEach(({g,r},i)=>{g.visible=false;r.rotation.y=.5*sin(x*12+i)});PT.forEach(({g})=>g.visible=false);for(let i=0;i<16;i++)anel.poe(i,0,-5,0,0);for(let i=0;i<60;i++)gotas.poe(i,0,-5,0,0);let ia=0,ig0=0;const onda=(X,Z,q,s=.45)=>{if(q>0&&q<1&&ia<16)anel.poe(ia++,X,.175,Z,[s*q,s*q,(1-q)],PI/2)},pingo=(X,Z,q)=>{if(q<=0||q>=1)return;for(let j=0;j<8&&ig0<60;j++)gotas.poe(ig0++,X+cos(j*.8)*.34*q,.15+1.0*q*(1-q)*2,Z+sin(j*.8)*.34*q,1-q*.6)};
 const nada=(i,X,Z,a=0,s=1.35)=>{const{g}=PX[i];g.visible=true;g.position.set(X,.13,Z);g.rotation.set(0,a,0);g.scale.setScalar(s)},boia=(i,X,Z,a=0,s=1.5)=>{const{g}=PT[i];g.visible=true;g.position.set(X,.13+.015*sin(x*3+i),Z);g.rotation.set(0,a,.03*sin(x*3));g.scale.setScalar(s);onda(X,Z,(x*.7+i*.37)%1,.55)};
 if(é('ini','bon')){for(const[i,X,Z,f]of n==='ini'?[[0,.42,8.35,0],[1,-1.0,7.4,.45]]:[[0,-.78,7.9,0],[1,.78,7.7,.45]]){const q=((x-planoT(n))*.75+f)%1,g=PX[i].g,h=sin(q*PI);g.visible=h>.04;g.position.set(X+(q-.5)*.55*(i?-1:1),.12+1.15*h,Z);g.rotation.set((q-.5)*2.4,(i?-1:1)*PI/2,0);g.scale.setScalar(1.9);pingo(X-.27*(i?-1:1),Z,q*3);pingo(X+.27*(i?-1:1),Z,(q-.93)*8);onda(X,Z,(q+.1)%1,.6)}boia(0,n==='ini'?.62:.95,n==='ini'?9.0:7.0,-.5,1.7);boia(1,-1.05,6.6,.4,1.6);PT[0].bico(abs(sin(x*8)))}
 if(é('cui','doi')){boia(0,1.35,8.7,-.7);boia(1,-1.4,8.5,.8)}
 if(é('sol')){[[0,-.75,8.3,em(44.6)-.45],[1,-.05,8.75,em(44.6)-.2],[2,.55,8.2,em(44.6)]].forEach(([i,X,Z,q])=>{const f=lim((x-q+.3)/.45);if(x<q-.3)return;nada(i,X+.2*sin(x+i),Z+.15*cos(x+i),i+x*.8,1.9);PX[i].g.position.y=.13+(1-f*f)*2.6;if(f<1)PX[i].g.rotation.x=1.2;pingo(X,Z,(x-q-.15)*1.8);onda(X,Z,(x-q-.15)*1.2,.7)});[[0,-1.0,7.3,em(45.1)],[1,.15,7.1,em(45.1)+.22],[3,1.1,7.3,em(45.1)+.44]].forEach(([i,X,Z,q])=>{const f=lim((x-q+.3)/.45);if(x<q-.3)return;boia(i,X,Z,.3-i*.3,1.7);PT[i].g.position.y+=(1-f*f)*2.8;PT[i].bico(abs(sin(x*9+i)));pingo(X,Z,(x-q-.15)*1.8)})}
 if(col){boia(1,-1.15,9.2,.6,1.4);boia(3,1.45,7.9,-.5,1.4);if(!é('col'))boia(0,.98,9.7,-.4,1.4)}
 cestos.forEach((c,i)=>{const w=[em(55.6),em(56.3),em(56.9)][i],p=é('col')?pop(w-.15,x,.3):0;c.visible=p>.02;c.position.set([-.3,.12,.52][i],0,[12.75,13.15,12.7][i]);c.scale.setScalar(Math.max(.01,p*.92))});cestos[2].d.bico(abs(sin(x*8)));
 // perfil
 {const f=é('bar')?[ss(em(16.0),em(16.0)+1.0,x),0,0]:[1,ss(.9,2.0,u),ss(1.9,2.9,u)];nivel.forEach((a,i)=>{const h=Math.max(.01,.17*f[i]);a.visible=f[i]>.02;a.scale.y=h;a.position.y=a.y+h/2});[[-.76,1.1,.98],[.79,.15,1.98]].forEach(([X,y,q],i)=>{const on=é('enc')?ss(q-.95,q-.45,u):0;cai.poe(i,X+.13,y+1.0-.52*on,-.55,[1,on*1.04+.001,on?1:0])});cai.poe(2,2.36,0,-.55,0)}
 // aquário
 AR.forEach(([X,Z],i)=>{const g=é('adu')?1+.13*ss(.8,1.9,u):1;arrozQ.poe(i,X,-.02,Z,g,.03*sin(x*1.5+i),i,.03*sin(x*1.8+X));cachos.poe(i,X,.05,Z,é('adu')?ss(1.0,1.8,u):0,0,i)});
 {const tb=em(47.8)-t.pei,tm=em(48.5)-t.pei;bicho.forEach((b,i)=>{b.visible=é('pei')&&u<tb+.1+i*.22;b.position.set([-.35,.35,.05][i],[.62,.5,.32][i]+.02*sin(x*4+i),-.05);b.rotation.set(0,.4+i,0)});matoQ.forEach((m,i)=>{const s=é('pei')?1-ss(tm-.15+i*.12,tm+.2+i*.12,u):é('pat','adu')?0:1;m.scale.setScalar(Math.max(.01,s))});
  PQ.forEach(({g,r},i)=>{r.rotation.y=.6*sin(x*14+i);let X=[-1.1,1.15,-.2][i]+.25*sin(x*.9+i*2),Yy=[.55,.42,.24][i]+.05*sin(x*1.7+i),a=i===1?-PI/2:PI/2;if(é('pei')){const al=[-.35,.35,.05][i],h=ss(tb-.5+i*.22,tb+.1+i*.22,u),w=ss(tm-.4+i*.1,tm+.1+i*.1,u);X=mix(X,al-(a>0?.24:-.24),h);Yy=mix(Yy,[.62,.5,.32][i],h);X=mix(X,[-.55,.95,.35][i]-(a>0?.22:-.22),w);Yy=mix(Yy,.2,w)}g.position.set(X,Yy,-.02);g.rotation.set(0,a+.15*sin(x*3+i),0);g.scale.setScalar(1.9)});
  DQ.forEach((d,i)=>{const g=d.g;g.visible=!é('pei');if(é('pat')){g.position.set([-.12,.95][i],.99+.015*sin(x*4+i),[-.35,-1.2][i]);g.rotation.set(0,[.5,-.7][i],0);g.scale.setScalar([1.9,1.5][i]);const q=x>ig('gritando')-.25;d.bico(q?abs(sin(x*11+i)):0)}else{g.position.set(i?1.0:-.8,.99+.015*sin(x*3+i),-.9);g.rotation.set(0,i?-.8:.7,0);g.scale.setScalar(1.6);d.bico(0)}})}
 for(let i=0;i<40;i++){const q=(u*.8-rnd(i)*.9),v=é('adu')&&q>0&&q<1.0,X=[-1.0,1.05,-.15,-.8,1.0][i%5]+.12*sin(i);pelota.poe(i,X,mix([.42,.34,.2,.9,.9][i%5],.03,lim(q)),.03,v?1:é('adu')&&q>=1?.8:0);brilho.poe(i,-1.2+2.4*rnd(i+4),.05+1.2*((u*.6+rnd(i))%1),.04,é('adu')&&u>1.1?.8*sin(PI*((u*.6+rnd(i))%1)):0)}
 // quintal
 const d=é('agu','iro')?1:é('deg')?ss(TQd-t.deg,TQd-t.deg+.6,u):0;rampa.visible=d<1;rampa.position.y=-2.8*d;for(let i=0;i<26;i++){const X=-3+6*rnd(i),dd=.3+3.6*rnd(i+40);touca.poe(i,X+1.9,Math.min(2.4,dd*.5+.55)-.03,TQ.fr(0,X)-dd,d>0?0:1,0,i)}TQ.niveis.forEach((g,i)=>{g.visible=d>0;g.position.y=i*TQ.dy-1.2*(1-d)});horta.forEach(m=>{const s=é('agu','iro')?1:é('deg')?pop(TQd-t.deg+.2+m.i*.07+m.k*.02,u,.3):0;m.visible=s>.02;m.scale.setScalar(Math.max(.01,s*m.e))});
 for(let i=0;i<30;i++){const v=é('ter'),q=(x*.5+rnd(i))%1,X=-2.4+4.8*rnd(i+4);v?enx.poe(i,X+1.9,2.3-2.25*q+.04,TQ.fr(0,X)-4.0*(1-q)*.93-.1+.2,.8*sin(q*PI),.46):enx.poe(i,0,0,0,0)}
});
function planoT(n){return t[n]??0}
