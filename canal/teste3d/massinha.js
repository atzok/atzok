// Teste "massinha" (stop-motion de massa de modelar): formas orgânicas, textura de dedo, pálpebras, cenário em miniatura e desfoque.
import * as THREE from 'three';import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {BokehPass} from 'three/addons/postprocessing/BokehPass.js';import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(1080,1920);R.setPixelRatio(1);
R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.1;R.outputColorSpace=THREE.SRGBColorSpace;
document.body.appendChild(R.domElement);
const S=new THREE.Scene();S.background=new THREE.Color('#2a2238');
const cam=new THREE.PerspectiveCamera(30,1080/1920,0.1,50);
// ---------- textura de massinha (relevo de dedo) ----------
let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
function texMassa(){const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');x.fillStyle='#808080';x.fillRect(0,0,512,512);
 for(let i=0;i<900;i++){const g=100+rnd()*60;x.fillStyle=`rgba(${g},${g},${g},.45)`;x.beginPath();x.arc(rnd()*512,rnd()*512,2+rnd()*14,0,7);x.fill()}
 x.lineWidth=2;for(let i=0;i<40;i++){const cx=rnd()*512,cy=rnd()*512,r0=8+rnd()*18;for(let k=0;k<6;k++){x.strokeStyle=`rgba(${k%2?150:105},${k%2?150:105},${k%2?150:105},.35)`;x.beginPath();x.ellipse(cx,cy,r0+k*4,(r0+k*4)*.7,rnd()*3,0,5.4);x.stroke()}}
 const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(3,3);return t}
const BUMP=texMassa();
const massa=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:o.r??0.82,metalness:0,bumpMap:o.liso?null:BUMP,bumpScale:(o.b??1.6)*2.6,emissive:o.e??0,emissiveIntensity:o.ei??1});
// deforma levemente a geometria (formas feitas à mão)
function amassar(geo,amp=.025,fq=3){const p=geo.attributes.position,v=new THREE.Vector3(),ph=rnd()*10;
 for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);const n=Math.sin(v.x*fq+ph)*Math.cos(v.y*fq*1.3+ph)*Math.sin(v.z*fq*.9+ph*2);v.multiplyScalar(1+n*amp);p.setXYZ(i,v.x,v.y,v.z)}
 geo.computeVertexNormals();return geo}
const bola=(r,m,s=[1,1,1],amp=.03)=>{const g=new THREE.Mesh(amassar(new THREE.SphereGeometry(r,40,28),amp),m);g.scale.set(...s);g.castShadow=g.receiveShadow=true;return g};
const salsicha=(r,l,m,amp=.03)=>{const g=new THREE.Mesh(amassar(new THREE.CapsuleGeometry(r,l,10,20),amp,6),m);g.castShadow=g.receiveShadow=true;return g};
// ---------- cenário em miniatura ----------
function texPapel(cor1,cor2){const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');x.fillStyle=cor1;x.fillRect(0,0,512,512);
 for(let i=0;i<8;i++){x.fillStyle=cor2;x.fillRect(i*64+20,0,22,512)}for(let i=0;i<40;i++){x.fillStyle='rgba(255,255,255,.5)';x.beginPath();x.arc((i%8)*64+31,Math.floor(i/8)*110+50,7,0,7);x.fill()}
 const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;return t}
function quarto(){const g=new THREE.Group();
 const pt=texPapel('#e9c98f','#ddb574');pt.repeat.set(4,2);
 const parede=new THREE.Mesh(new THREE.PlaneGeometry(12,6),new THREE.MeshStandardMaterial({map:pt,roughness:.95,bumpMap:BUMP,bumpScale:.4}));parede.position.set(0,3,-2.6);parede.receiveShadow=true;g.add(parede);
 const lat=parede.clone();lat.rotation.y=Math.PI/2;lat.position.set(-3.4,3,1);g.add(lat);
 const madeira=new THREE.MeshStandardMaterial({color:'#9a6a3c',roughness:.75,bumpMap:BUMP,bumpScale:.8});
 for(let i=-14;i<14;i++){const t=new THREE.Mesh(new THREE.BoxGeometry(.38,.06,12),madeira.clone());t.material.color.offsetHSL(0,0,(rnd()-.5)*.08);t.position.set(i*.4,-.03,0);t.receiveShadow=true;g.add(t)}
 const tap=bola(1,massa('#c94f6d',{b:2.5}),[1.25,.04,.8],.01);tap.position.set(-.1,.02,.7);g.add(tap);
 // janela com noite
 const jan=new THREE.Group();jan.position.set(1.6,2.3,-2.55);g.add(jan);
 jan.add(Object.assign(new THREE.Mesh(new THREE.PlaneGeometry(1.5,1.2),new THREE.MeshStandardMaterial({color:'#1a2350',emissive:'#26357a',emissiveIntensity:.7})),{}));
 const lua=bola(.14,massa('#fff2b0',{e:'#fff2b0',ei:1.2}),[1,1,.3]);lua.position.set(.4,.28,.05);jan.add(lua);
 [[0,.64,1.7,.12],[0,-.64,1.7,.12],[-.8,0,.12,1.4],[.8,0,.12,1.4],[0,0,.08,1.2]].forEach(([x,y,w,h])=>{const b=salsicha(.06,Math.max(w,h)-.1,massa('#f2efe6'),.02);b.position.set(x,y,.06);if(w>h)b.rotation.z=Math.PI/2;jan.add(b)});
 const cort=[-1,1].map(s=>{const c=bola(.5,massa('#5f7fc4',{b:2}),[.35,1.5,.15],.05);c.position.set(1.6+s*.95,2.25,-2.45);g.add(c)});
 // cama com colcha de crochê
 const cama=new THREE.Group();cama.position.set(1.8,0,-1.6);g.add(cama);
 const base=bola(1,massa('#7a4a2a'),[1.2,.28,.7],.02);base.position.y=.3;cama.add(base);
 const colcha=bola(1,massa('#e0a33a',{b:3}),[1.1,.18,.72],.05);colcha.position.set(.15,.58,0);cama.add(colcha);
 const trav=bola(.3,massa('#f4f1ea'),[1.2,.6,1.6],.06);trav.position.set(-.75,.7,0);cama.add(trav);
 // estante e brinquedos
 const est=salsicha(.05,1.2,massa('#7a4a2a'),.01);est.rotation.z=Math.PI/2;est.position.set(-1.5,1.85,-2.5);g.add(est);
 [['#d8453c',-1.9,.2],['#3f9ad8',-1.55,.15],['#f0c43c',-1.2,.18]].forEach(([c,x,r])=>{const b=bola(r,massa(c),[1,1,1],.06);b.position.set(x,1.9+r,-2.5);g.add(b)});
 const ab=new THREE.Group();ab.position.set(-2.5,0,-1.9);g.add(ab);{const h=salsicha(.04,1.3,massa('#4a3a30'));h.position.y=.7;ab.add(h)}
 const cup=new THREE.Mesh(amassar(new THREE.ConeGeometry(.34,.42,32,1,true),.04),massa('#f0d080',{e:'#ffcf70',ei:.8}));cup.material.side=THREE.DoubleSide;cup.position.y=1.5;ab.add(cup);
 return {g,jan}}
// ---------- personagens de massinha ----------
const CFG={caetano:{a:1,sk:'#e8b48a',top:'#e87a2a',leg:'#34508f',hair:'#5a3418',iris:'#2f6a2a',tipo:'kid'},
 vovo:{a:1.12,sk:'#eebf9b',top:'#3aa37a',leg:'#2a6b55',hair:'#e6e4ea',iris:'#4a3a2a',tipo:'vo'}};
function boneco(k){const c=CFG[k],a=c.a,root=new THREE.Group(),corpo=new THREE.Group();root.add(corpo);
 const sk=massa(c.sk,{b:1.2}),top=massa(c.top,{b:2.4}),leg=massa(c.leg,{b:2});
 // pernas e sapatos
 [-.12,.12].forEach(x=>{const p=salsicha(.085,.22*a,c.tipo==='vo'?sk:leg);p.position.set(x,.28,0);corpo.add(p);const s=bola(.13,massa(c.tipo==='vo'?'#5a3a2a':'#f2efe6'),[1,.6,1.5]);s.position.set(x,.07,.06);corpo.add(s)});
 if(c.tipo==='vo'){const saia=new THREE.Mesh(amassar(new THREE.CylinderGeometry(.27,.4,.42,40,6),.04),leg);saia.position.y=.55;saia.castShadow=true;corpo.add(saia)}
 // tronco em forma de pera
 const tronco=bola(.34,top,[1,1.15*a,.8]);tronco.position.y=.82*a;corpo.add(tronco);
 if(c.tipo==='vo')[.98,.86,.74].forEach(y=>{const b=bola(.03,massa('#f0c43c'));b.position.set(0,y*a,.27);corpo.add(b)});
 else{const est=bola(.09,massa('#f0c43c'),[1,1,.3]);est.position.set(0,.85*a,.27);corpo.add(est)}
 // braços com luvinha
 const bracos=[-1,1].map(s=>{const piv=new THREE.Group();piv.position.set(s*.33,1.06*a,0);corpo.add(piv);const omb=bola(.1,top);piv.add(omb);const b=salsicha(.085,.3*a,top);b.position.y=-.22*a;piv.add(b);
  const m=bola(.11,sk,[1,1.1,.85]);m.position.y=-.46*a;piv.add(m);const pol=bola(.042,sk,[1,1.4,1]);pol.position.set(-s*.09,-.42*a,.03);pol.rotation.z=s*.6;piv.add(pol);return piv});
 const pesc=new THREE.Group();pesc.position.y=1.12*a;corpo.add(pesc);
 const cab=new THREE.Group();cab.position.y=.38;pesc.add(cab);
 // cabeça em ovo, nariz redondo, orelhas
 cab.add(bola(.38,sk,[1,1.05,.92],.04));
 const nariz=bola(.1,sk,[1.1,.9,1]);nariz.position.set(0,-.02,.36);cab.add(nariz);
 [-1,1].forEach(s=>{const o=bola(.08,sk,[.5,1,.8]);o.position.set(s*.38,-.02,0);cab.add(o)});
 // olhos juntinhos com pálpebras
 const olhos=[-1,1].map(s=>{const g=new THREE.Group();g.position.set(s*.105,.12,.3);cab.add(g);g.add(bola(.1,massa('#f6f4ee',{b:.4,e:'#ffffff',ei:.15}),[1,1.15,.7],.01));
  const pu=bola(.035,massa('#1a1416',{b:.2,r:.4}),[1,1,.5],.0);pu.position.z=.07;g.add(pu);const br=bola(.012,new THREE.MeshBasicMaterial({color:'#ffffff'}));br.position.set(-.012,.014,.02);pu.add(br);
  const pal=new THREE.Mesh(amassar(new THREE.SphereGeometry(.108,32,16,0,Math.PI*2,0,Math.PI/2),.02),sk);pal.castShadow=true;pal.scale.set(1,1.15,.75);g.add(pal);
  g.userData={pu,pal};return g});
 const sobr=[-1,1].map(s=>{const b=salsicha(.025,.12,massa(c.tipo==='vo'?'#b0aeb8':'#3a2210',{b:2.5}));b.rotation.z=Math.PI/2;b.position.set(s*.11,.29,.31);cab.add(b);return b});
 // boca esculpida (refeita a cada pose): cavidade escura, dentes de cima e língua
 const boca=new THREE.Group();boca.position.set(0,-.15,.3);boca.rotation.x=-.28;cab.add(boca);
 const bm={cav:massa('#3a1218',{b:.3,r:.5}),den:massa('#f7f3ea',{b:.2,r:.45}),lin:massa('#d85a6a',{b:.4}),lab:massa(c.sk,{b:1})};
 // cabelo em tufos
 const hm=massa(c.hair,{b:3});
 if(c.tipo==='kid'){[[0,.33,0,.22],[-.18,.28,.08,.15],[.18,.29,.07,.16],[-.05,.3,.2,.14],[.1,.36,-.1,.17],[-.2,.2,-.12,.15],[.22,.2,-.1,.15]].forEach(([x,y,z,r])=>{const t=bola(r,hm,[1,.7,1],.08);t.position.set(x,y,z);cab.add(t)});
  const top2=bola(.06,hm,[1,1.8,1],.05);top2.position.set(.02,.47,0);top2.rotation.z=-.3;cab.add(top2)}
 else{[[0,.3,0,.26],[-.22,.2,.05,.15],[.22,.2,.05,.15],[0,.25,.18,.16]].forEach(([x,y,z,r])=>{const t=bola(r,hm,[1,.65,1],.08);t.position.set(x,y,z);cab.add(t)});
  const coque=bola(.15,hm,[1,1,1],.08);coque.position.set(0,.45,-.1);cab.add(coque);
  const ouro=new THREE.MeshStandardMaterial({color:'#b8892a',metalness:.5,roughness:.35});
  [-1,1].forEach(s=>{const t=new THREE.Mesh(new THREE.TorusGeometry(.1,.012,10,32),ouro);t.position.set(s*.105,.12,.39);cab.add(t)});
  const colar=new THREE.Group();colar.position.y=1.1*a;corpo.add(colar);for(let i=0;i<11;i++){const ang=-1.2+i*.24,p=bola(.024,massa('#f8f6f0',{b:.3}));p.position.set(Math.sin(ang)*.2,-Math.cos(ang)*.04-.02,Math.cos(ang)*.17);colar.add(p)}}
 return {root,corpo,pesc,cab,bracos,olhos,sobr,boca,bm,cfg:c}}
function formaBoca(w,h,sorr){const sh=new THREE.Shape();sh.moveTo(-w/2,sorr);sh.quadraticCurveTo(0,-sorr*.4,w/2,sorr);sh.quadraticCurveTo(0,-2*h-sorr*.3,-w/2,sorr);return sh}
const EXT=(d,bv)=>({depth:d,bevelEnabled:true,bevelThickness:bv,bevelSize:bv,bevelSegments:3,curveSegments:20});
function bocaPose(p,ab,larg){const g=p.boca;g.children.forEach(m=>m.geometry.dispose());g.clear();
 const w=.24*larg,h=.012+ab*.11,sorr=.035;
 const cav=new THREE.Mesh(new THREE.ExtrudeGeometry(formaBoca(w,h,sorr),EXT(.03,.012)),p.bm.cav);cav.position.z=-.02;g.add(cav);
 // lábio: contorno de massa da cor da pele
 const lab=new THREE.Mesh(new THREE.ExtrudeGeometry(formaBoca(w+.03,h+.012,sorr+.006),EXT(.012,.01)),p.bm.lab);lab.position.z=-.03;lab.castShadow=true;g.add(lab);
 if(ab>.12){const td=Math.min(.035,h*.45),t=new THREE.Shape();t.moveTo(-w*.4,sorr*.75);t.quadraticCurveTo(0,-sorr*.35,w*.4,sorr*.75);t.lineTo(w*.38,sorr*.7-td);t.quadraticCurveTo(0,-sorr*.4-td,-w*.38,sorr*.7-td);t.closePath();
  const d=new THREE.Mesh(new THREE.ExtrudeGeometry(t,EXT(.01,.006)),p.bm.den);d.position.z=.012;g.add(d)}
 if(ab>.3){const l=new THREE.Mesh(new THREE.SphereGeometry(1,24,14),p.bm.lin);l.scale.set(w*.24,h*.26,.02);l.position.set(0,-h*.78,.006);g.add(l)}}
// ---------- montagem ----------
const Q=quarto();S.add(Q.g);
S.add(new THREE.HemisphereLight('#ffe8cc','#5a4030',.7));
const key=new THREE.DirectionalLight('#ffd9a8',2.2);key.position.set(-2.5,4.5,4);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.radius=4;key.shadow.bias=-.0005;Object.assign(key.shadow.camera,{left:-4,right:4,top:4,bottom:-3});S.add(key);
const rim=new THREE.DirectionalLight('#9fb4ff',1.4);rim.position.set(2.5,3,-3);S.add(rim);
const abajur=new THREE.PointLight('#ffb860',5,6,1.6);abajur.position.set(-2.5,1.5,-1.8);S.add(abajur);
const raio=new THREE.DirectionalLight('#eef3ff',0);raio.position.set(1.6,2.5,-1.5);S.add(raio);
const P={caetano:boneco('caetano'),vovo:boneco('vovo')};P.caetano.root.position.set(-.55,0,.5);P.vovo.root.position.set(.65,0,.25);P.caetano.root.rotation.y=.25;P.vovo.root.rotation.y=-.25;
Object.values(P).forEach(p=>S.add(p.root));
const comp=new EffectComposer(R);comp.addPass(new RenderPass(S,cam));const bokeh=new BokehPass(S,cam,{focus:6,aperture:.008,maxblur:.012});comp.addPass(bokeh);comp.addPass(new OutputPass());
let D=null;window.setup=d=>{D=d};
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const envAt=(i,t)=>{const a=D.env[i]||[],k=Math.floor(t),r=t-k;return (a[k]||0)*(1-r)+(a[k+1]||0)*r};
function animar(p,k,f,cena,i,boil){const fala=cena.personagem===k,ts=f-cena.inicio,fal=fala&&f<cena.fim,env=fal?Math.max(envAt(i,ts),envAt(i,ts+1)):0;
 const outro=k==='caetano'?P.vovo:P.caetano,ang=Math.atan2(outro.root.position.x-p.root.position.x,2)-p.root.rotation.y;
 const expr=fala?cena.expressao:(ts>8&&cena.expressao==='risada'?'risada':ts>4&&cena.expressao==='medo'?'medo':'normal');
 let y=0,sy=1,sx=1;
 if(fala&&expr==='medo'){if(ts<6){const q=Math.sin(Math.PI*ts/12);sy=1-.14*q;sx=1+.1*q}else if(ts<22){const t=(ts-6)/16;y=.5*Math.sin(Math.PI*t);sy=1+.12*Math.sin(Math.PI*t);sx=1-.07*Math.sin(Math.PI*t)}else if(ts<30){const q=Math.sin(Math.PI*(ts-22)/8);sy=1-.15*q;sx=1+.12*q}}
 if(expr==='risada')y+=Math.abs(Math.sin(f/3.5))*(fala?.07:.035);
 p.corpo.position.y=y;p.corpo.scale.set(sx*(1+boil()*.01),sy*(1+.012*Math.sin(f/9)+boil()*.01),sx);p.corpo.rotation.z=(fal?Math.sin(f/9)*.04:Math.sin(f/16)*.015)+boil()*.006;
 p.pesc.rotation.y=fala?ang*.3+Math.sin(f/13)*.08:ang*.85;
 p.pesc.rotation.x=(fal?-env*.14+Math.sin(f/7)*.05:Math.sin(f/20)*.02)+(expr==='risada'?-.15-Math.abs(Math.sin(f/3.5))*.1:0)+(expr==='medo'?.08:0)+boil()*.01;
 p.pesc.rotation.z=(fal?Math.sin(f/11)*.08:Math.sin(f/23)*.03)+boil()*.01;
 const amp=fal?.5:.05;let bE=.42+amp*Math.sin(f/6),bD=-.42-amp*Math.sin(f/5+1.3);
 if(expr==='medo'){bE=2.7+Math.sin(f*.7)*.06;bD=-2.7-Math.sin(f*.7)*.06}if(expr==='risada'){bE=.5+Math.abs(Math.sin(f/3.5))*.3;bD=-bE}
 p.bracos[0].rotation.z=bE;p.bracos[1].rotation.z=bD;p.bracos[0].rotation.x=fal?Math.sin(f/8)*.35:0;p.bracos[1].rotation.x=fal?Math.sin(f/7+1)*.35:0;
 // pálpebras: piscar, susto (bem abertas), risada (fechadas, olhos espremidos)
 const pz=(f+(k==='vovo'?37:0))%84,pisc=pz<2?1:pz<4?.5:0;
 const fech=expr==='medo'?Math.max(-.3,pisc):expr==='risada'?Math.max(.55,pisc):Math.max(.05,pisc);// 0 aberto .. 1 fechado
 p.olhos.forEach((o,j)=>{const {pu,pal}=o.userData;pal.rotation.x=-0.9+fech*(Math.PI/2+0.9);pal.visible=true;
  o.scale.setScalar(expr==='medo'?1.18:1);o.scale.y*=expr==='risada'?.75:1;pu.position.x=Math.sin(ang)*.035;pu.scale.setScalar(expr==='medo'?.7:1)});
 p.sobr.forEach((b,j)=>{const s=j?1:-1;b.position.y=.29+(expr==='medo'?.07:0)+env*.05;b.rotation.z=Math.PI/2+(expr==='medo'?s*.4:expr==='risada'?s*-.15:s*.05)});
 // boca: abre com a voz; risada aberta; medo em "o"
 const ab=expr==='risada'?.8+env*.4:fal?cl(env*1.4):expr==='medo'?.45:.05,larg=expr==='medo'?.75:expr==='risada'?1.15:1;
 bocaPose(p,ab,larg)}
function camera(f){const t=D.timeline,c1=t.cenas[0],c2=t.cenas[1];let pos,alvo,foco;
 const A=new THREE.Vector3(.05,1.75,8.4),A2=new THREE.Vector3(-.1,1.75,7.2),AL=new THREE.Vector3(.05,1.65,0);
 if(f<c1.inicio+28){pos=A.clone().lerp(A2,ease(cl(f/40)));alvo=AL;foco=7}
 else if(f<c2.inicio){const q=ease(cl((f-c1.inicio-28)/25));pos=A2.clone().lerp(new THREE.Vector3(-.85,1.95,3.7),q);alvo=AL.clone().lerp(new THREE.Vector3(-.5,1.85,.5),q);foco=7-q*3.6}
 else{const q=cl((f-c2.inicio)/(c2.fim-c2.inicio));pos=new THREE.Vector3(.35,2.1,4.1-.4*q);alvo=new THREE.Vector3(.62,2.0,.25);foco=3.9-.4*q}
 const tr=f<18?(18-f)/18:0;pos.x+=Math.sin(f*2.3)*.04*tr;pos.y+=Math.cos(f*2.9)*.03*tr;cam.position.copy(pos);cam.lookAt(alvo);bokeh.uniforms.focus.value=foco}
window.renderFrame=f=>{const t=D.timeline;let i=t.cenas.findIndex(c=>f>=c.inicio&&f<c.fim);if(i<0)i=t.cenas.findLastIndex(c=>c.inicio<=f);i=Math.max(0,i);const cena=t.cenas[i];
 seed=1000+Math.floor(f)*13;const boil=()=>rnd()*2-1;
 for(const [k,p] of Object.entries(P))animar(p,k,f,cena,i,boil);
 const fl=f<3?1:f<6?.4:f<9?.8:0;raio.intensity=fl*7;Q.jan.children[0].material.emissiveIntensity=.7+fl*4;
 camera(f);comp.render();document.getElementById('leg').textContent=cena.fala};
window.pronto=true;
