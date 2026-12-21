// Teste 3D: família como bonecos de vinil (peças arredondadas), quarto à noite, câmera e luz de verdade.
import * as THREE from 'three';import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(1080,1920);R.setPixelRatio(1);
R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.05;R.outputColorSpace=THREE.SRGBColorSpace;
document.body.appendChild(R.domElement);
const S=new THREE.Scene();S.background=new THREE.Color('#1c2340');S.fog=new THREE.Fog('#1c2340',9,18);
const cam=new THREE.PerspectiveCamera(32,1080/1920,0.1,50);
const mat=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:o.r??0.55,metalness:o.m??0,emissive:o.e??0,emissiveIntensity:o.ei??1});
const rbox=(w,h,d,r,m)=>{const g=new THREE.Mesh(new RoundedBoxGeometry(w,h,d,4,r),m);g.castShadow=g.receiveShadow=true;return g};
const caps=(r,l,m)=>{const g=new THREE.Mesh(new THREE.CapsuleGeometry(r,l,6,14),m);g.castShadow=true;return g};
const esf=(r,m,s=[1,1,1])=>{const g=new THREE.Mesh(new THREE.SphereGeometry(r,28,20),m);g.scale.set(...s);g.castShadow=true;return g};

// ---------- quarto ----------
function quarto(){const g=new THREE.Group();
 const chao=new THREE.Mesh(new THREE.PlaneGeometry(14,14),mat('#c98a52',{r:.8}));chao.rotation.x=-Math.PI/2;chao.receiveShadow=true;g.add(chao);
 for(let i=-6;i<7;i++){const t=new THREE.Mesh(new THREE.BoxGeometry(.02,.002,14),mat('#a86f3e'));t.position.set(i*.45,.001,0);g.add(t)}
 const parede=new THREE.Mesh(new THREE.PlaneGeometry(14,7),mat('#9fc8ef',{r:.9}));parede.position.set(0,3.5,-3);parede.receiveShadow=true;g.add(parede);
 const rodape=rbox(14,.16,.06,.02,mat('#fff'));rodape.position.set(0,.08,-2.97);g.add(rodape);
 const lateral=new THREE.Mesh(new THREE.PlaneGeometry(10,7),mat('#8fb9e6',{r:.9}));lateral.rotation.y=Math.PI/2;lateral.position.set(-3.6,3.5,1);lateral.receiveShadow=true;g.add(lateral);
 // janela com céu noturno
 const jan=new THREE.Group();jan.position.set(1.5,2.3,-2.95);g.add(jan);
 const ceu=new THREE.Mesh(new THREE.PlaneGeometry(1.6,1.3),mat('#16204a',{e:'#2a3a8a',ei:.6}));jan.add(ceu);
 const lua=new THREE.Mesh(new THREE.CircleGeometry(.16,32),mat('#fff6c2',{e:'#fff6c2',ei:1.4}));lua.position.set(.4,.3,.01);jan.add(lua);
 [[0,.69,1.8,.1],[0,-.69,1.8,.1],[-.85,0,.1,1.48],[.85,0,.1,1.48],[0,0,.06,1.3],[0,0,1.6,.06]].forEach(([x,y,w,h])=>{const b=rbox(w,h,.12,.03,mat('#ffffff'));b.position.set(x,y,.04);jan.add(b)});
 // cama
 const cama=new THREE.Group();cama.position.set(1.7,0,-1.9);g.add(cama);
 const base=rbox(2.2,.45,1.3,.08,mat('#4f8de8'));base.position.y=.3;cama.add(base);
 const cab=rbox(.16,1.1,1.3,.06,mat('#3466c4'));cab.position.set(-1.1,.6,0);cama.add(cab);
 const lencol=rbox(1.7,.18,1.34,.08,mat('#ffd23f'));lencol.position.set(.25,.6,0);cama.add(lencol);
 const trav=rbox(.5,.18,.8,.09,mat('#ffffff'));trav.position.set(-.75,.65,0);cama.add(trav);
 // tapete, estante, brinquedos, abajur
 const tap=new THREE.Mesh(new THREE.CylinderGeometry(1.1,1.1,.03,48),mat('#ff8fb1',{r:.95}));tap.position.set(-.4,.015,.6);tap.receiveShadow=true;g.add(tap);
 const est=rbox(1.4,.08,.35,.02,mat('#8a5528'));est.position.set(-1.6,1.9,-2.8);g.add(est);
 [['#e8463c',-2.05,.22],['#ffd23f',-1.75,.34],['#56c45e',-1.4,.18]].forEach(([c,x,h])=>{const b=rbox(.2,h,.2,.05,mat(c));b.position.set(x,1.94+h/2,-2.8);g.add(b)});
 const bola=esf(.22,mat('#ff6f61'));bola.position.set(-2.2,.22,-.8);g.add(bola);
 const ab=new THREE.Group();ab.position.set(-2.6,0,-2.2);g.add(ab);
 const haste=caps(.03,1.3,mat('#2a1f33'));haste.position.y=.7;ab.add(haste);
 const cupula=new THREE.Mesh(new THREE.ConeGeometry(.32,.4,32,1,true),mat('#ffd23f',{e:'#ffcf66',ei:.7}));cupula.position.y=1.5;cupula.material.side=THREE.DoubleSide;ab.add(cupula);
 return {g,ceu,lua}}

// ---------- personagens ----------
function rostoTex(){const c=document.createElement('canvas');c.width=c.height=256;const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return {c,t}}
function desenharBoca(cv,abre,modo){const x=cv.getContext('2d');x.clearRect(0,0,256,256);x.lineCap='round';x.lineJoin='round';x.strokeStyle='#2a1f33';x.lineWidth=12;
 if(abre<0.08&&modo!=='risada'){x.beginPath();x.moveTo(78,120);x.quadraticCurveTo(128,168,178,120);x.stroke();return}
 const h=modo==='risada'?Math.max(70,40+abre*80):24+abre*96,w=modo==='medo'?70:110;
 x.fillStyle='#6e1626';x.beginPath();if(modo==='risada'){x.moveTo(128-w/2,96);x.lineTo(128+w/2,96);x.quadraticCurveTo(128+w/2,96+h,128,96+h);x.quadraticCurveTo(128-w/2,96+h,128-w/2,96)}
 else x.ellipse(128,128,w/2,h/2,0,0,Math.PI*2);x.fill();x.stroke();
 x.save();x.clip();x.fillStyle='#ff6f86';x.beginPath();x.ellipse(128,128+h/2,w/3,h/4,0,0,Math.PI*2);x.fill();x.fillStyle='#fff';x.fillRect(128-w/2,modo==='risada'?96:128-h/2,w,modo==='risada'?18:h*0.18);x.restore()}
const CFG={caetano:{alt:1,sk:'#f4bf8e',top:'#ff8a1f',leg:'#2c4a9e',hair:'#5b3417',iris:'#3f8f3a',tipo:'kid'},
 vovo:{alt:1.12,sk:'#f2c7a0',top:'#3fbf8f',leg:'#1f7a58',hair:'#ececf2',iris:'#7a5a3a',tipo:'vo'}};
function boneco(k){const c=CFG[k],a=c.alt,root=new THREE.Group(),corpo=new THREE.Group();root.add(corpo);const sk=mat(c.sk,{r:.5}),top=mat(c.top),leg=mat(c.leg);
 const pernas=[-.11,.11].map(x=>{const p=caps(.09,.3*a,c.tipo==='vo'?sk:leg);p.position.set(x,.27*a,0);corpo.add(p);const s=rbox(.2,.12,.3,.05,mat(c.tipo==='vo'?'#7a4b2a':'#ffffff'));s.position.set(x,.06,.05);corpo.add(s);return p});
 if(c.tipo==='vo'){const saia=new THREE.Mesh(new THREE.CylinderGeometry(.24,.34,.36,32),leg);saia.position.y=.55*a;saia.castShadow=true;corpo.add(saia)}
 const tronco=rbox(.5,.5*a,.32,.12,top);tronco.position.y=.82*a;corpo.add(tronco);
 if(k==='caetano'){const bolso=rbox(.2,.12,.02,.03,mat('#e8730f'));bolso.position.set(0,.74*a,.165);corpo.add(bolso)}
 if(k==='vovo')[.95,.83,.71].forEach(y=>{const b=esf(.025,mat('#ffd23f',{m:.3,r:.3}));b.position.set(.03,y*a,.165);corpo.add(b)});
 const bracos=[-1,1].map(s=>{const piv=new THREE.Group();piv.position.set(s*.3,1.02*a,0);corpo.add(piv);const b=caps(.075,.3*a,top);b.position.y=-.2*a;piv.add(b);const m=esf(.08,sk);m.position.y=-.42*a;piv.add(m);return piv});
 const pesc=new THREE.Group();pesc.position.y=1.08*a;corpo.add(pesc);
 const cab=new THREE.Group();cab.position.y=.36;pesc.add(cab);
 const cabeca=rbox(.72,.7,.62,.2,sk);cab.add(cabeca);
 [-1,1].forEach(s=>{const o=esf(.08,sk,[.6,1,1]);o.position.set(s*.37,-.02,0);cab.add(o)});
 // olhos
 const olhos=[-1,1].map(s=>{const g=new THREE.Group();g.position.set(s*.15,.04,.31);cab.add(g);const b=esf(.095,mat('#ffffff',{r:.2,e:'#ffffff',ei:.28}),[1,1.2,.5]);g.add(b);
  const iris=esf(.055,mat(c.iris,{r:.3}),[1,1,.4]);iris.position.z=.04;g.add(iris);const pu=esf(.03,mat('#16161d',{r:.2}),[1,1,.4]);pu.position.z=.06;iris.add(pu);
  const br=esf(.016,mat('#ffffff',{e:'#ffffff',ei:.6}));br.position.set(-.02,.025,.075);iris.add(br);g.userData={iris};return g});
 const sobr=[-1,1].map(s=>{const b=rbox(.16,.045,.04,.018,mat(c.tipo==='vo'?'#9a9aab':'#3d220e'));b.position.set(s*.15,.21,.32);cab.add(b);return b});
 // bochechas
 [-1,1].forEach(s=>{const cv=document.createElement('canvas');cv.width=cv.height=64;const x=cv.getContext('2d'),gr=x.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,111,134,.7)');gr.addColorStop(1,'rgba(255,111,134,0)');x.fillStyle=gr;x.fillRect(0,0,64,64);
  const t=new THREE.CanvasTexture(cv);const p=new THREE.Mesh(new THREE.PlaneGeometry(.16,.1),new THREE.MeshBasicMaterial({map:t,transparent:true,depthWrite:false}));p.position.set(s*.23,-.1,.312);cab.add(p)});
 // boca
 const bt=rostoTex();const boca=new THREE.Mesh(new THREE.PlaneGeometry(.26,.26),new THREE.MeshBasicMaterial({map:bt.t,transparent:true,depthWrite:false}));boca.position.set(0,-.17,.313);cab.add(boca);
 // cabelo
 const hm=mat(c.hair,{r:.6});
 if(c.tipo==='kid'){const topo=rbox(.78,.24,.68,.1,hm);topo.position.set(0,.32,-.02);cab.add(topo);const fr=rbox(.78,.1,.12,.04,hm);fr.position.set(0,.25,.3);cab.add(fr);
  [[-.2,.48,.3],[0,.52,.1],[.2,.47,-.1],[-.05,.5,-.2]].forEach(([x,y,r])=>{const p=new THREE.Mesh(new THREE.ConeGeometry(.1,.22,5),hm);p.position.set(x,y,0);p.rotation.z=r;p.castShadow=true;cab.add(p)})}
 else{const topo=rbox(.78,.2,.68,.1,hm);topo.position.set(0,.3,-.02);cab.add(topo);const coque=esf(.16,hm);coque.position.set(0,.5,-.05);cab.add(coque);
  const ouro=mat('#c99a2e',{m:.6,r:.3});[-1,1].forEach(s=>{const t=new THREE.Mesh(new THREE.TorusGeometry(.11,.016,10,32),ouro);t.position.set(s*.15,.04,.36);cab.add(t)});
  const ponte=caps(.012,.06,ouro);ponte.rotation.z=Math.PI/2;ponte.position.set(0,.06,.36);cab.add(ponte);
  [.08,.03,-.02].forEach((x,i)=>{});const colar=new THREE.Mesh(new THREE.TorusGeometry(.17,.025,10,32),mat('#ffffff',{r:.2}));colar.rotation.x=Math.PI/2;colar.position.y=1.08*a;corpo.add(colar)}
 return {root,corpo,pesc,cab,bracos,pernas,olhos,sobr,bt,cfg:c}}

// ---------- montagem ----------
const Q=quarto();S.add(Q.g);
S.add(new THREE.HemisphereLight('#bcd8ff','#6b4a3a',0.9));
const lua=new THREE.DirectionalLight('#9fb6ff',1.3);lua.position.set(2.5,5,4);lua.castShadow=true;lua.shadow.mapSize.set(1024,1024);lua.shadow.radius=6;
Object.assign(lua.shadow.camera,{left:-4,right:4,top:4,bottom:-4});S.add(lua);
const abajur=new THREE.PointLight('#ffc070',6,6,1.6);abajur.position.set(-2.6,1.5,-2.1);S.add(abajur);
const frente=new THREE.DirectionalLight('#fff1dc',1.1);frente.position.set(-1,2.5,6);S.add(frente);
const raio=new THREE.DirectionalLight('#e8f0ff',0);raio.position.set(1.5,3,-1);S.add(raio);
const P={caetano:boneco('caetano'),vovo:boneco('vovo')};
P.caetano.root.position.set(-.55,0,.4);P.vovo.root.position.set(.65,0,.2);
Object.values(P).forEach(p=>S.add(p.root));

let D=null;window.setup=d=>{D=d};
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,mix=(a,b,t)=>a+(b-a)*t;
const envAt=(i,t)=>{const a=D.env[i]||[],k=Math.floor(t),r=t-k;return (a[k]||0)*(1-r)+(a[k+1]||0)*r};
function animar(p,k,f,cena,i){const fala=cena&&cena.personagem===k,ts=cena?f-cena.inicio:0,fal=cena&&f<cena.fim&&fala,env=fal?envAt(i,ts):0;
 const outro=k==='caetano'?P.vovo:P.caetano,ang=Math.atan2(outro.root.position.x-p.root.position.x,1.6);
 const expr=fala?cena.expressao:(cena&&ts>8&&cena.expressao==='risada'?'risada':cena&&ts>4&&cena.expressao==='medo'?'medo':'normal');
 let y=0,sy=1,sx=1,rz=Math.sin(f/14+(k==='vovo'?2:0))*.02;
 // pulo de susto
 if(fala&&expr==='medo'){if(ts<5){const q=Math.sin(Math.PI*ts/10);sy=1-.12*q;sx=1+.08*q}else if(ts<20){const t=(ts-5)/15;y=.45*Math.sin(Math.PI*t);sy=1+.1*Math.sin(Math.PI*t);sx=1-.06*Math.sin(Math.PI*t)}else if(ts<27){const q=Math.sin(Math.PI*(ts-20)/7);sy=1-.13*q;sx=1+.1*q}}
 if(expr==='risada')y+=Math.abs(Math.sin(f/3.2))*(fala?.06:.03);
 if(expr==='medo'&&!(fala&&ts<27))p.root.position.x+=Math.sin(f*1.1)*.0025;
 sy*=1+.012*Math.sin(f/9);
 p.corpo.position.y=y;p.corpo.scale.set(sx,sy,sx);p.corpo.rotation.z=rz+(fal?Math.sin(f/9)*.03:0);
 // cabeça: olha para o outro, balança ao falar, ri para trás
 p.pesc.rotation.y=mix(p.pesc.rotation.y,fala?ang*.35:ang*.8,.15);
 p.pesc.rotation.x=(fal?-env*.12+Math.sin(f/7)*.04:Math.sin(f/20)*.02)+(expr==='risada'?-.12-Math.abs(Math.sin(f/3.2))*.08:0)+(expr==='medo'?.06:0);
 p.pesc.rotation.z=fal?Math.sin(f/11)*.06:Math.sin(f/23)*.03;
 // braços
 const amp=fal?.45:.05,[bE,bD]=expr==='medo'?[2.5,-2.5]:expr==='risada'?[.4,-.4]:[.15,-.15];
 p.bracos[0].rotation.z=-(bE+amp*Math.sin(f/6))*1;p.bracos[1].rotation.z=-(bD-amp*Math.sin(f/5+1.3));
 p.bracos[0].rotation.x=fal?Math.sin(f/8)*.3:0;p.bracos[1].rotation.x=fal?Math.sin(f/7+1)*.3:0;
 if(expr==='medo'){p.bracos[0].rotation.z=2.6+Math.sin(f*.8)*.05;p.bracos[1].rotation.z=-2.6-Math.sin(f*.8)*.05}
 // olhos: piscar, susto (grande), risada (fechado)
 const pz=(f+(k==='vovo'?37:0))%86,pisc=pz<1.5?.15:pz<3?.5:1;const big=expr==='medo'?1.25:1;
 p.olhos.forEach((o,j)=>{o.scale.set(big,(expr==='risada'?.18:pisc)*big,1);o.userData.iris.position.x=Math.sin(ang)*.025;o.userData.iris.scale.setScalar(expr==='medo'?.7:1)});
 p.sobr.forEach((b,j)=>{const s=j?1:-1;b.position.y=.21+(expr==='medo'?.06:0)+env*.04+(expr==='risada'?.03:0);b.rotation.z=expr==='medo'?s*-.35:expr==='risada'?s*-.1:0});
 desenharBoca(p.bt.c,fal?cl(env*1.3):(expr==='medo'?.5:0),expr);p.bt.t.needsUpdate=true}
// câmera: planos com movimento suave
function camera(f){const t=D.timeline,c1=t.cenas[0],c2=t.cenas[1];let pos,alvo;
 const larga=[new THREE.Vector3(.05,1.7,8.2),new THREE.Vector3(.05,1.6,0)],
  closeC=[new THREE.Vector3(-.75,1.85,3.6),new THREE.Vector3(-.5,1.72,.4)],closeV=[new THREE.Vector3(.5,2.0,3.9),new THREE.Vector3(.62,1.88,.2)];
 if(f<c1.inicio+28){const q=ease(cl(f/40));pos=larga[0].clone().lerp(new THREE.Vector3(-.1,1.7,7),q);alvo=larga[1]}
 else if(f<c2.inicio){const q=ease(cl((f-c1.inicio-28)/25));pos=new THREE.Vector3(-.1,1.7,7).lerp(closeC[0],q);alvo=larga[1].clone().lerp(closeC[1],q)}
 else{const q=cl((f-c2.inicio)/(c2.fim-c2.inicio));pos=closeV[0].clone().add(new THREE.Vector3(0,0,-.35*q));alvo=closeV[1]}
 // tremida do trovão
 const tr=f<18?(18-f)/18:0;pos.x+=Math.sin(f*2.3)*.04*tr;pos.y+=Math.cos(f*2.9)*.03*tr;cam.position.copy(pos);cam.lookAt(alvo)}
window.renderFrame=f=>{const t=D.timeline;let i=t.cenas.findIndex(c=>f>=c.inicio&&f<c.fim);if(i<0)i=t.cenas.findLastIndex(c=>c.inicio<=f);const cena=t.cenas[Math.max(0,i)];
 P.caetano.root.position.x=-.55;P.vovo.root.position.x=.65;
 for(const [k,p] of Object.entries(P))animar(p,k,f,cena,Math.max(0,i));
 // relâmpago no começo
 const fl=f<3?1:f<6?.4:f<9?.8:0;raio.intensity=fl*6;Q.ceu.material.emissiveIntensity=.6+fl*4;S.background.set(fl?'#3a4680':'#1c2340');
 camera(f);R.render(S,cam);document.getElementById('leg').textContent=cena.fala};
window.pronto=true;
