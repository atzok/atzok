import * as T from 'three';import {filme} from '../../motor/filme.js';import {mk,mat} from '../../motor/anselmo.js';import {Peca,cx,cil,esf,cap,ss,mix,lim,pop,rnd,V} from '../../motor/base.js';
import {CHAO,chao,serra,mata,povo,tufo,espiga,quintal,corte,vc,cesto} from '../../motor/antigo.js';import {boi,cavalo,chale,igreja,torre} from '../../motor/epoca.js';import {vaca} from '../../motor/rodas.js';import {plantas} from '../../motor/objetos.js';
const {sin,cos,PI,abs,floor}=Math,F=await filme({SEG:78.91,CORTE:83.23}),{em,t}=F,vm='#d8232f',vr='#2c8a3f',az='#1f63b5',lj='#e4572e',mr='#7a4a22',pr='#2a2a2e';
// ---- a vila e a roça: três faixas em profundidade
const M=F.cena('vila');chao(M,CHAO.grama());serra(M,[0x6fa878,0x7fb488,0x5f9a6a],{h:10,z:-52});mata(M,{n:20,z:-31,w:44,s:1.5});
const ZC=[-3.2,-9.6,-16],LX=11,LZ=5.8;const solo=ZC.map(z=>{const m=mk(new T.PlaneGeometry(LX,LZ),mat(0xffffff,{map:CHAO.lavrado(1),roughness:1}),M,0,.03,z);m.material.map.repeat.set(1,1.6);m.rotation.x=-PI/2;return m});
const meioS=[-4.75,-14.45].map(z=>{const m=mk(new T.PlaneGeometry(LX,9.1),mat(0xffffff,{map:CHAO.lavrado(1),roughness:1}),M,0,.035,z);m.material.map.repeat.set(1,2.5);m.rotation.x=-PI/2;return m});
[[-4.6,-23.4,.2],[-1.6,-24,-.1],[4.4,-23.6,-.25],[-7.8,-24.5,.3],[7.6,-24.4,-.3]].forEach(([x,z,r],i)=>{const c=chale(i).malha(M,x,0,z);c.rotation.y=r;c.scale.setScalar(1.15)});igreja().malha(M,1.5,0,-25.5);torre().malha(M,-7.5,2.2,-38).scale.setScalar(1.3);
const ervG=()=>{const p=new Peca();for(let i=0;i<9;i++){const a=i*2.4,r=.13*(i%3+.4)/2;p.add(esf(.085,8,6),i%2?0x3f9a45:0x5fb850,[cos(a)*r*1.4,.1+i*.05,sin(a)*r*1.4],[rnd(i),a,0],[1.2,.7,.6])}for(let i=0;i<4;i++)p.add(cap(.022,.1),0xa8e06a,[.14*cos(i*1.7),.3+.06*i,.14*sin(i*1.7)],[.3,0,.5]);for(let i=0;i<3;i++)p.add(esf(.03,8,6),0xffffff,[.12*cos(i*2.1+1),.42+.03*i,.12*sin(i*2.1+1)]);return p};
const GR=[];for(let j=0;j<30;j++)for(let i=0;i<17;i++)GR.push([-5.1+i*.64+.12*(rnd(i*j)-.5),-.7-j*.62+.1*(rnd(i+j)-.5),i]);
const moita=(c,h)=>{const p=new Peca();for(const[x,z]of[[0,0],[.2,.17],[-.19,.15],[.12,-.2],[-.15,-.17]]){const e=espiga(c,h);e.g.forEach(g=>p.g.push(g.clone().translate(x,0,z)))}return p};
const pasto=ZC.map(z=>{const m=mk(new T.PlaneGeometry(LX,LZ),mat(0xc4e08a,{map:CHAO.grama(3),roughness:1}),M,0,.04,z);m.rotation.x=-PI/2;return m});
const TG=M.inst(moita(0xf8cf4a,.72).geo(),vc(),GR.length),AV=M.inst(moita(0xf0e4ac,.62).geo(),vc(),GR.length),EV=M.inst(ervG().geo(),vc(),GR.length),PA=M.inst(tufo(0x7cc04a,0x9ad45e,.26,7,.6).geo(),vc(),GR.length);
const sebe=[-6.4,-12.8].map(z=>{const g=new T.Group();g.position.z=z;M.add(g);const p=new Peca();for(let i=0;i<26;i++)p.add(new T.IcosahedronGeometry(.24,1),i%2?0x2f8a42:0x3f9d4a,[-5.6+i*.45,.2,0]);p.malha(g,0,0,0,{flatShading:true});return g});
const PV=[{roupa:0x9a6a3c,barra:0x6a4526,cabeca:'capuz',cor2:0x4f7a4a,pele:0xe8b88f,cab:0x6a3f20},{roupa:0x3f6a9a,barra:0xf2e2b8,cabeca:'touca',cor2:0xf6f0e0,pele:0xe8b88f,cab:0xb5753a,saia:.4},{roupa:0xb5452f,barra:0xe8c46a,cabeca:'capuz',cor2:0x6a4a2c,pele:0xd9a27a,cab:0x3a2418},{roupa:0x9a6a3c,barra:0x6a4526,cabeca:'capuz',cor2:0x4f7a4a,pele:0xe8b88f,cab:0x6a3f20,bravo:1}].map(o=>{const p=povo(o);M.add(p.g);return p});
const VC=[0,1,2].map(i=>{const v=i===1?vaca():boi(i?0xc98a52:0x9a5a32);M.add(v.g);return v}),CV=cavalo();M.add(CV.g);const BO=boi(0x8a4f2c);M.add(BO.g);
const bosta=M.inst(new T.TorusGeometry(.1,.06,8,16),mat(0x5a3a1e),18);
const pao=new Peca().add(cap(.14,.22),0xd98a3a,[0,.13,0],[0,0,PI/2],[1,1,1.1]);for(let i=0;i<3;i++)pao.add(cap(.018,.14),0xf6d08a,[-.13+i*.13,.265,.02],[PI/2,0,.5]);const PAO=pao.malha(M);
const MS=new T.Group();M.add(MS);new Peca().add(cx(1.9,.08,.8),0xb98350,[0,.8,0]).add(cx(.1,.8,.1),0x7a4a28,[-.8,.4,.25]).add(cx(.1,.8,.1),0x7a4a28,[.8,.4,.25]).add(cx(.1,.8,.1),0x7a4a28,[-.8,.4,-.25]).add(cx(.1,.8,.1),0x7a4a28,[.8,.4,-.25]).add(new T.CylinderGeometry(.3,.2,.06,30),0xd9c39a,[0,.87,.05]).add(esf(.16,20,12),0xd98a3a,[-.07,.93,.05],[0,0,0],[.9,.7,1]).add(cx(.012,.15,.22),0xfbe8c0,[.075,.96,.05]).add(cil(.09,.075,.2,18),0x8a5a33,[.55,.94,.1]).malha(MS);
const ARD=new T.Group();M.add(ARD);{const p=new Peca().add(cil(.045,.045,2.3,10),0x8a5a33,[0,.62,.7],[PI/2-.1,0,0]).add(cx(.07,.75,.1),0x7a4a28,[0,.42,-.35],[.25,0,0]).add(new T.ConeGeometry(.17,.55,4),0x8f979c,[0,.13,-.12],[1.9,0,0]).add(cx(.34,.3,.03),0xa3abb0,[.15,.22,-.32],[0,.7,.25]);for(const s of[-1,1])p.add(cil(.035,.035,1.25,9),0x8a5a33,[s*.2,.78,-.85],[-1.05,0,s*.1]).add(new T.TorusGeometry(.26,.04,8,24),0x7a4a28,[s*.24,.28,.45],[0,PI/2,0]);p.malha(ARD)}
const TORR=M.inst(new T.IcosahedronGeometry(.14,0),mat(0x5a3722,{flatShading:true}),90);
const COCHO=new T.Group();M.add(COCHO);{const p=new Peca().add(cx(1.1,.36,.5),0x8a5a33,[0,.42,0]).add(cx(1.0,.1,.4),0xf0dfa0,[0,.58,0]).add(cx(.1,.4,.44),0x6b4226,[-.4,.15,0]).add(cx(.1,.4,.44),0x6b4226,[.4,.15,0]);for(let i=0;i<40;i++)p.add(esf(.035,6,5),i%2?0xf3e6b0:0xe0c880,[-.45+.9*rnd(i),.63+.03*rnd(i+3),-.17+.34*rnd(i+7)],[0,0,0],[1.6,.8,.8]);p.malha(COCHO)}
const FOI=new Peca().add(new T.TorusGeometry(.2,.022,6,20,PI*1.15),0xb9c1c6,[0,.2,0],[0,0,-.6],[1,1,.4]).add(cil(.022,.022,.2,8),0x7a4a28,[.05,-.03,0],[0,0,.5]).malha(M);
// ---- corte da raiz
const Q=F.cena('raiz');chao(Q,CHAO.grama(),{z:-124.5});serra(Q,[0x6fa878,0x7fb488],{h:10,z:-34,y:0});mata(Q,{n:14,z:-14,w:28});corte(Q,[[.22,0x4a2c1a],[4,0x7a4b2c,1.1,[0x9a6238,0x5a3520]]],{d:4.5});
const PE=new T.Group();Q.add(PE);{const p=new Peca().add(cil(.02,.035,1.5,10),0x4f9a3d,[0,.75,0]).add(cil(.018,.018,1.7,8),0xa9743f,[.1,.85,-.05]);for(let i=0;i<13;i++){const a=i*2.4,h=.18+i*.1;p.add(esf(.14,12,8),i%2?0x3f9a45:0x5fb850,[cos(a)*.2,h,sin(a)*.16],[.5,a,.3],[1.2,.25,.8])}for(let i=0;i<5;i++)p.add(cap(.036,.2),0x9ade5a,[.24*cos(i*2.1),.55+.18*i,.12+.08*sin(i*2.1)],[0,0,.4*(i%2?1:-1)]);for(let i=0;i<4;i++)p.add(esf(.055,10,8),0xffffff,[.2*cos(i*1.8+1),.8+.2*i,.16]);p.malha(PE)}
const RZ=[[[0,0],[.03,-.5],[-.05,-1.1],[.04,-1.75]],[[0,-.1],[-.35,-.35],[-.75,-.55],[-1.05,-.95]],[[0,-.15],[.35,-.35],[.7,-.65],[1.0,-1.1]],[[0,-.5],[-.3,-.85],[-.5,-1.25]],[[.02,-.6],[.3,-.95],[.45,-1.4]]].map(l=>new T.CatmullRomCurve3(l.map(([x,y])=>V(x,y,.03))));{const p=new Peca();RZ.forEach((c,i)=>p.add(new T.TubeGeometry(c,30,i?.022:.036,8),0xf0dcb4));p.malha(Q)}
const NO=[];RZ.forEach((c,i)=>{for(const u of i?[.38,.7,.95]:[.45,.72]){const q=c.getPointAt(u),g=new T.Group();g.position.set(q.x,q.y,.07);Q.add(g);const p=new Peca().add(esf(.095,18,14),0xf28aa0,[0,0,0],[0,0,0],[1,1,.8]);for(const s of[-1,1])p.add(esf(.025,10,8),0xffffff,[s*.033,.02,.068]).add(esf(.014,8,6),0x140c08,[s*.034,.02,.09]);p.add(new T.TorusGeometry(.024,.006,6,12,PI),0x7a2f3a,[0,-.02,.078],[0,0,PI]);p.malha(g);NO.push(g)}});
const AR=Q.inst(esf(.05,12,10),new T.MeshStandardMaterial({color:0xffd23c,emissive:0xffa51e,emissiveIntensity:.7}),48);
// ---- quintal de hoje
const Z=F.cena('hoje');quintal(Z,{casaX:-3.2,cor:0xf6c65a});
const caixote=(c,s)=>new Peca().add(cx(2.5,.3,1.15),c,[0,.15,0]).add(cx(2.36,.05,1.01),s,[0,.3,0]);const VH=new T.Group();Z.add(VH);caixote(0x9a7a5a,0x9a8468).malha(VH,0,0,.9);
const TM=[-.85,-.28,.28,.85].map(x=>{const g=new T.Group();g.position.set(x,.3,.9);VH.add(g);const p=new Peca().add(cil(.016,.016,1.0,8),0xa9743f,[0,.5,0]).add(cil(.014,.02,.75,7),0x9a8440,[.03,.36,0],[0,0,-.1]);for(let i=0;i<10;i++){const a=i*2.4;p.add(esf(.085,9,7),i%3?0xc2a548:0x9f8a3c,[cos(a)*.13,.22+i*.06,sin(a)*.13],[0,a,1.1],[.35,1.25,.15])}p.add(esf(.045),0xb5533a,[.1,.35,.12],[0,0,0],[1,.8,1]).add(esf(.04),0xa8763a,[-.1,.5,.12]);p.malha(g);return g});
const CARA=new T.Group();CARA.position.set(0,.17,1.49);VH.add(CARA);{const p=new Peca();for(const s of[-1,1])p.add(new T.TorusGeometry(.075,.016,8,18,PI),0x3a2418,[s*.2,.03,0],[0,0,PI]).add(cx(.17,.025,.02),0x3a2418,[s*.2,.1,0],[0,0,-s*.25]);p.add(esf(.045,14,10),0x5a2a20,[0,-.055,0],[0,0,0],[1.3,1,.4]);p.malha(CARA)}
const HB=[1.1,-.75,-2.6],CX3=HB.map(z=>caixote(0x9b6237,0x4a2c1a).malha(Z,0,0,z)),CUL=[0,1,2].map(k=>{const g=new T.Group();Z.add(g);if(k===0)for(let i=0;i<10;i++){const m=plantas[i%2?'couve':'alface']().malha(g,-.96+(i%5)*.48,.3,i<5?-.25:.25);m.scale.setScalar(i%2?.75:1.25)}if(k===1)for(let i=0;i<10;i++)ervG().add(cil(.012,.012,1.0,6),0xa9743f,[0,.5,0]).malha(g,-.96+(i%5)*.48,.3,i<5?-.25:.25).scale.setScalar(1.35);if(k===2){const p=new Peca();for(let i=0;i<150;i++)p.add(cil(.011,.011,.34,5),i%3?0xf0cf6a:0xd9b04a,[-1.1+2.2*rnd(i),.34+.06*rnd(i+5),-.44+.88*rnd(i+9)],[PI/2+.3*(rnd(i+2)-.5),0,rnd(i+3)*3]);p.malha(g)}return g});
// ================= planos
F.plano('ini',0,'hoje',['cintura',-.75,2.3,.15,.5],[3.3,.45]);
F.plano('can',em(3.0)-.1,'hoje',null,{de:[.9,1.5,4.6],para:[.5,1.2,3.7],alvo:[0,.75,.9]},{sombra:4});
F.plano('eur',em(5.3)-.1,'vila',null,{de:[5,9.5,15],para:[3.5,9,12.5],alvo:[0,.8,-11]},{longe:1,sombra:16});
F.plano('sab',em(7.1)-.1,'vila',['lado',-.6,2.4,.1,.1],[4.7,.62]);
F.plano('met',em(10.8)-.2,'vila',null,{de:[.4,17,8.5],para:[0,16.4,7],alvo:[0,0,-8.6]},{longe:1,sombra:16});
F.plano('pra',em(13.7)-.1,'vila',null,{de:[.7,2.3,6.3],para:[.4,2.1,5.5],alvo:[0,1.35,2.2]},{sombra:5});
F.plano('ide',em(17.0)-.1,'vila',['cima',0,2.4,0,.1],[2.8]);
F.plano('tre',em(19.3)-.1,'vila',null,{de:[-.4,17.4,9],para:[0,16.6,7.2],alvo:[0,0,-8.6]},{longe:1,sombra:16});
F.plano('tri',em(21.6)-.1,'vila',null,{de:[1.0,2.3,2.2],para:[.6,2.0,1.4],alvo:[.1,1.1,-2.4]},{sombra:6});
F.plano('ave',em(24.0)-.1,'vila',null,{de:[.6,2.8,-3.0],para:[.3,2.4,-3.9],alvo:[-.1,1.1,-8.4]},{sombra:6});
F.plano('nad',em(28.0)-.1,'vila',['abre',0,-13.6,0,.3],[3.6]);
F.plano('gad',em(30.7)-.1,'vila',null,{de:[1.8,3.3,-8.2],para:[1.2,2.9,-9.2],alvo:[0,.8,-15]},{sombra:7});
F.plano('ro1',em(34.4)-.1,'vila',null,{de:[.6,17.2,8.6],para:[0,16.4,7],alvo:[0,0,-8.6]},{longe:1,sombra:16});
F.plano('ro2',em(38.2)-.1,'vila',null,{de:[-7.5,10,1.5],para:[-6.5,9.4,.5],alvo:[0,0,-9.8]},{longe:1,sombra:12});
F.plano('ro3',em(40.1)-.1,'vila',null,{de:[6.5,9.4,-4.5],para:[5.6,8.8,-5.5],alvo:[0,0,-15.6]},{longe:1,sombra:12});
F.plano('con',em(42.3)-.1,'vila',['dedo',0,2.4,0,.3],[2.7]);
F.plano('ant',em(43.2)-.1,'vila',null,{de:[0,17,8],para:[0,16.4,7],alvo:[0,0,-8.6]},{longe:1,sombra:16});
F.plano('ago',em(45.6)-.1,'vila',null,{de:[.3,17,8],para:[0,16.4,7],alvo:[0,0,-8.6]},{longe:1,sombra:16,treme:em(45.6)});
F.plano("rai",em(47.7)-.1,"raiz",["baixo",-.85,-.6,.45,.1],{de:[.4,1.4,6.6],para:[.2,1.1,6.0],alvo:[-.2,.72,-.2]},{sombra:5});
F.plano('bic',em(49.9)-.1,'raiz',null,{de:[.4,-.1,3.6],para:[.15,-.35,2.7],alvo:[0,-.5,0]},{sombra:4});
F.plano('ara',em(54.2)-.1,'vila',null,{de:[6.4,3.3,6.0],para:[6.0,3.0,5.4],alvo:[-1.35,.95,-1.6],alvo2:[-.4,.95,-1.6]},{sombra:8});
F.plano('com',em(58.8)-.1,'vila',['lado',-.85,2.0,.35,.1],[4.4,.62]);
F.plano('qui',em(60.9)-.1,'hoje',['lado',-1.05,2.25,.2,.1],[4.8,.62,.7]);
F.plano('cnt',em(64.3)-.1,'hoje',null,{de:[1.6,5.4,5.6],para:[1.2,5.1,5.0],alvo:[0,.2,-.75]},{sombra:6});
F.plano('rdt',em(69.5)-.1,'hoje',null,{de:[-1.2,5.6,5.6],para:[-.7,5.2,5.2],alvo:[0,.2,-.75]},{sombra:6});
F.plano('iro',em(71.3)-.1,'hoje',['cintura',0,2.6,0,.7],[2.7],{nega:.12});
F.plano('cmt',em(75.0)-.1,'vila',['dedo',0,2.6,0,.05],[3.4],{astro:[]});
F.plano('seg',t.seg,'vila',['cima',0,2.6,0,.05],[3.8,0,.2,0,.38]);
F.plano('insc',t.insc,'vila',['cima',0,2.6,0,.05],[3.8,0,.2,0,.38]);
// ================= textos
F.tit('TOMATE<br>TODO ANO?',em(.6)-.1);F.tit('TERRA<br>CANSADA!',em(4.2)-.2);F.tit('METADE<br>PARADA!',em(10.8)-.1);F.tit('MEIO PRATO!',em(14.5)-.1,em(15.6)-.1);F.tit('RONC… RONC…',em(15.6));F.tit('IDEIA<br>DANADA!',em(17.7)-.1);F.tit('TRÊS!',em(21.1)-.2);F.tit('NADA!',em(29.0)-.1);F.tit('RODA TUDO!',em(35.4)-.1,em(36.6));F.tit('OLHA<br>A CONTA!',em(42.3));F.tit('PEGA ADUBO<br>DO AR!',em(52.0)-.1);F.tit('TANQUE<br>CHEIO!',em(59.7));F.tit('DIVIDE<br>EM 3!',em(62.8)-.1);F.tit('TODO ANO,<br>RODA!',em(70.1)-.3);F.tit('FOLGA?!',em(73.3)-.1,em(73.8)-.05);F.tit('E EU?!',em(73.8));F.tit('COMENTA<br>“RODA”',em(75.0),t.seg);
F.rot('eur','EUROPA, MIL ANOS ATRÁS',vm);F.rot('sab','ELES JÁ SABIAM',az,{b:em(8.8)-.1});F.rot('sab','SÓ QUE DO JEITO CARO',lj,{a:em(8.8)});F.rot('met','DESCANSANDO',mr,{a:em(12.0)-.1,y:null,p:[0,.5,-14]});
F.rot('tri','1º: TRIGO PRO PÃO',lj,{a:em(22.4)-.1});F.rot('ave','2º: AVEIA PRO CAVALO',lj,{a:em(24.8)-.1,b:em(26.2)-.1});F.rot('ave','ERVILHA E FAVA',vr,{a:em(26.2)-.05});F.rot('nad','ESSE DESCANSA',mr,{b:em(29.0)-.15});F.rot('gad','O GADO PASTA…',vr,{a:em(31.1)-.1,b:em(32.7)-.1});F.rot('gad','…E ADUBA DE GRAÇA',mr,{a:em(32.7)});
const zl=[0,.6,0];F.rot('ro1','PÃO → ERVILHA',vr,{a:em(37.3)-.1});F.rot('ro2','ERVILHA → DESCANSA',mr,{a:em(39.3)-.1});F.rot('ro3','DESCANSO → PÃO',lj,{a:em(41.4)-.1});F.rot('ant','ANTES: METADE',mr);F.rot('ago','AGORA: 2 DE CADA 3',vr);F.rot('rai','SERVIÇO ESCONDIDO',mr,{a:em(48.6)-.1});F.rot('bic','MORA NA RAIZ',mr,{b:em(52.0)-.15});F.rot('ara','ARADO DE BOI',mr,{p:[-.2,3,-1.6],a:em(56.3)-.1});F.rot('com','E A AVEIA?',lj,{b:em(59.7)-.05});
F.rot('cnt','FOLHA',vr,{a:em(64.7)-.1,b:em(65.6)-.1});F.rot('cnt','FEIJÃO',lj,{a:em(66.1)-.1,b:em(67.1)-.1});F.rot('cnt','DESCANSO COM PALHA',mr,{a:em(67.5)-.1});
F.forte('tomate','cansada','europa','mil','metade','parada','meia','meio','três','trigo','pão','aveia','ervilha','fava','nada','adubo','roda','descansa','terços','raiz','bichinho','arado','boi','cavalo','combustível','folha','feijão','palha','folga');
// ================= animação
const ZN=z=>z>-6.4?0:z>-12.8?1:2,TIPO={trigo:[1,0,0],misto:[0,1,0],nada:[0,0,1],terra:[0,0,0]};
F.roda(({x,u,n,é,dur})=>{const meio=é('sab','met','pra','ide','ant')||(é('tre')&&x<em(20.1)),ini3=é('tre')?x-em(20.1):9;
 // o que cada ponto da roça mostra
 const est=k=>é('ro1')?(k===0?[TIPO.trigo,TIPO.misto,em(37.3)]:k===1?[TIPO.misto]:[TIPO.nada]):é('ro2')?(k===0?[TIPO.misto]:k===1?[TIPO.misto,TIPO.nada,em(39.3)]:[TIPO.nada]):é('ro3')?(k===0?[TIPO.misto]:k===1?[TIPO.nada]:[TIPO.nada,TIPO.trigo,em(41.4)]):[[TIPO.trigo],[TIPO.misto],[TIPO.nada]][k];
 GR.forEach(([X,Zz,ci],i)=>{let a,s=1;if(meio){a=Zz>-9.5?TIPO.trigo:TIPO.terra;if(Zz<-9.2&&Zz>-9.9)s=0}else{const k=ZN(Zz),e=est(k);a=e[0];if(e[2]){const q=x-e[2]+.25-(X+5)*.03;if(q>0){a=e[1];s=pop(0,q,.35)}else if(q>-.2)s=-q/.2}else if(é('tre'))s=pop(.1+k*.25,ini3,.35);if(abs(Zz+6.4)<.45||abs(Zz+12.8)<.45)s=0}
  if(é('tri')&&((Zz>-2.9&&abs(X)<1.3)))s=0;if(é('ave')&&Zz>-9.2&&Zz<-6.4&&abs(X+.2)<1.5)s=X>.3?s:0;if(é('nad')&&Zz>-15.2&&abs(X)<.7)s=0;if(é('ara'))s=Zz>-3.6?0:s;
  const v=.05*sin(x*1.7+X*.8+Zz*.5),r=rnd(i)*6,mist=a[1]&&X<-.2;TG.poe(i,X,.02,Zz,a[0]*s*1.12,v,r,v);AV.poe(i,X,.02,Zz,mist?s*1.1:0,v,r,v);EV.poe(i,X,.02,Zz,a[1]&&!mist?s*1.15:0,0,r,v*.5);PA.poe(i,X,.02,Zz,a[2]*s*1.1,0,r,v)});
 meioS.forEach(m=>m.visible=meio);solo.forEach(m=>m.visible=!meio);pasto.forEach((m,k)=>{const e=est(k),a=e[2]&&x>e[2]?e[1]:e[0];m.visible=!meio&&a[2]>0&&!(é('tre')&&ini3<.5)});sebe.forEach((g,i)=>{const s=meio?0:é('tre')?pop(i*.15,ini3,.35):1;g.visible=s>.02;g.scale.set(1,Math.max(.01,s),1)});
 PV.forEach(p=>p.g.visible=false);VC.forEach(v=>v.g.visible=false);[CV.g,BO.g,PAO,MS,ARD,COCHO,FOI].forEach(g=>g.visible=false);for(let i=0;i<18;i++)bosta.poe(i,0,-3,0,0);for(let i=0;i<90;i++)TORR.poe(i,0,-3,0,0);const poe=(i,...a)=>{PV[i].g.visible=true;return PV[i].poe(...a)};
 const vaca_=(i,X,Zz,r,pasta=1)=>{const v=VC[i];v.g.visible=true;v.g.position.set(X,0,Zz);v.g.rotation.y=r;v.pasta?.(pasta?.75+.12*sin(x*3+i):0)};
 if(é('sab')){poe(0,.08,1.9,-.2).gesto(-.1,-.6-.2*sin(x*5));poe(1,.7,1.75,-.35).gesto(-.3,0)}
 if(é('pra')){MS.visible=true;MS.position.set(0,0,2.6);poe(3,.02,1.75,0).gesto(-.55,-.55);PV[3].g.rotation.z=.03*sin(x*3)+(x>em(15.6)?.03*sin(x*26):0)}
 if(é('tri')){poe(2,-.3,-2.2,.5).gesto(-.9-.35*sin(x*6),-1.1);poe(1,.62,-2.8,-.5).gesto(-.5,-.5);const p=pop(em(23.5)-.25,x,.35);PAO.visible=p>.02;PAO.position.set(.2,.95+.05*sin(x*3),-1.35);PAO.rotation.y=x*1.2;PAO.scale.setScalar(1.5*Math.max(.01,p));FOI.visible=true;FOI.position.set(-.3,1.05,-1.6);FOI.rotation.z=.4*sin(x*6)}
 if(é('ave')){CV.g.visible=true;CV.g.position.set(-.7,0,-8.0);CV.g.rotation.y=.95;CV.anda(0,0);CV.pasta(.75+.14*sin(x*5));const p=pop(em(26.2)-.15,x,.3);if(p>.02)poe(1,.78,-9.1,-.35,0,p).gesto(-.7,-.7)}
 if(é('nad','gad','ro1','ro2','eur','cmt','seg','insc')){if(é('gad')){const e=ss(-1.4,1.1,u);vaca_(0,mix(-4.4,-.75,e),-13.6,PI/2-.5*e,u>1.2);vaca_(1,mix(5,.95,e),-14.6,-PI/2+.7*e,u>1.3);vaca_(2,mix(-5.5,-.4,e),-16.6,PI/2-.2,u>1.4);[[-1.3,-13.3],[.25,-13.0],[1.6,-13.8],[.1,-15.4],[-.6,-12.9]].forEach(([X,Zz],i)=>bosta.poe(i,X,.08,Zz,1.35*pop(em(32.7)-.1+i*.12,x,.25),PI/2))}else if(!é('nad')){vaca_(0,-1.6,-15,.9);vaca_(1,1.8,-16.6,-.8)}}
 if(é('ro2')&&x>em(39.3)){vaca_(0,-1.2,-9,.9);vaca_(1,1.8,-10.2,-.8)}
 if(é('ara')){const X=-1.9+u*.4,Zz=-1.5;BO.g.visible=true;BO.g.position.set(X+.95,0,Zz);BO.g.rotation.y=PI/2;BO.pasta?.(.12);BO.anda?.(x*6,.8);ARD.visible=true;ARD.position.set(X-.95,0,Zz);ARD.rotation.y=PI/2;poe(0,X-2.15,Zz,PI/2).gesto(-1.0,-1.0);for(let i=0;i<90;i++){const xx=-5+i*.09;if(xx<X-1.0)TORR.poe(i,xx,.1+.06*rnd(i),Zz+.42*(i%2?1:-.4)+.1*rnd(i+3),.9+.7*rnd(i+5),i,i)}}
 if(é('com')){CV.g.visible=true;CV.g.position.set(.92,0,.9);CV.g.rotation.y=-.75;CV.anda(0,0);CV.pasta(.62+.1*sin(x*6));COCHO.visible=true;COCHO.position.set(.18,0,1.75);COCHO.rotation.y=.25}
 // raiz
 PE.rotation.z=.02*sin(x*1.6);NO.forEach((g,i)=>g.scale.setScalar((é('bic')?1.25:1)*(1+.06*sin(x*5+i))));for(let i=0;i<48;i++){const v=é('bic')?ss(1.7,2.1,u):.0,q=(x*.42+rnd(i))%1,g=NO[i%NO.length].position,X0=(rnd(i+9)-.5)*2.4;AR.poe(i,mix(X0,g.x,q*q),mix(1.6,g.y,q),mix(.25,.14,q),v*(q>.95?0:1))}
 // quintal
 const tres=é('qui','cnt','rdt','iro');VH.visible=!tres;TM.forEach((g,i)=>{g.rotation.z=.22*(i%2?1:-1)+.02*sin(x*2+i)});CARA.scale.y=1+.1*sin(x*2.2);
 CX3.forEach((m,i)=>{const s=é('qui')?pop(em(62.8)-.25+i*.3,x,.35):tres?1:0;m.visible=s>.02;m.scale.setScalar(Math.max(.01,s))});const tq=em(70.1)-.25,g=é('rdt')?ss(tq,tq+1.0,x):é('iro')?1:0;
 CUL.forEach((c,k)=>{const s=é('cnt')?pop([64.7,66.1,67.5][k]-.25,x,.35):é('rdt','iro')?1:0;c.visible=s>.02;c.scale.setScalar(Math.max(.01,s));const a=HB[k],b=HB[(k+1)%3];c.position.set(0,1.1*sin(g*PI),mix(a,b,g))});
});
