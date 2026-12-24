import * as T from 'three';import {anselmo,mk,mat} from './anselmo.js';
const palavras=await (await fetch('palavras.json')).json();await document.fonts.load('50px L');
const W=1080,H=1920,FPS=30,V=(x,y,z)=>new T.Vector3(x,y,z);
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.12;document.body.prepend(R.domElement);
const S=new T.Scene();S.background=new T.Color(0x9fd6d2);const cam=new T.PerspectiveCamera(38,W/H,.05,40);
const hemi=new T.HemisphereLight(0xfff4e2,0x8fb0a6,1.5);S.add(hemi);
const sol=new T.DirectionalLight(0xffe2b4,2.7);sol.position.set(-2.4,4.2,4);sol.castShadow=true;sol.shadow.mapSize.set(2048,2048);Object.assign(sol.shadow.camera,{left:-3,right:3,top:3.5,bottom:-1.5,far:14});sol.shadow.bias=-.0006;sol.shadow.normalBias=.015;sol.shadow.radius=4;S.add(sol);
const dentro=new T.PointLight(0xe8fbff,0,2.2,1.4);dentro.position.set(.5,1.45,.1);S.add(dentro);
// ladrilho hidráulico desenhado em canvas
function tex(f,rx,ry){const c=document.createElement('canvas');c.width=c.height=256;f(c.getContext('2d'));const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
const lad=tex(x=>{x.fillStyle='#f6ead2';x.fillRect(0,0,256,256);x.fillStyle='#1f8a86';for(const[a,b]of[[0,0],[256,0],[0,256],[256,256]]){x.beginPath();x.arc(a,b,84,0,7);x.fill()}x.fillStyle='#f6ead2';for(const[a,b]of[[0,0],[256,0],[0,256],[256,256]]){x.beginPath();x.arc(a,b,52,0,7);x.fill()}x.fillStyle='#e4572e';x.save();x.translate(128,128);for(let i=0;i<4;i++){x.rotate(Math.PI/2);x.beginPath();x.ellipse(0,-34,15,32,0,0,7);x.fill()}x.restore();x.fillStyle='#f0a51e';x.beginPath();x.arc(128,128,15,0,7);x.fill();x.strokeStyle='#d9c9a8';x.lineWidth=4;x.strokeRect(0,0,256,256)},16,12);
const azu=tex(x=>{x.fillStyle='#8fd0c9';x.fillRect(0,0,256,256);x.fillStyle='#a9ded6';x.fillRect(6,6,244,244);x.fillStyle='#b9e7df';x.fillRect(6,6,244,20)},24,7);
mk(new T.PlaneGeometry(8,6),mat(0xffffff,{map:lad,roughness:.45}),S,0,0,2).rotation.x=-Math.PI/2;
mk(new T.PlaneGeometry(8,2.2),mat(0xffffff,{map:azu,roughness:.3}),S,0,.95,-1);mk(new T.PlaneGeometry(8,3),mat(0xffe3b3),S,0,3.5,-1);mk(new T.BoxGeometry(8,.07,.05),mat(0xe4572e),S,0,2.05,-.98);
// janela (dia e noite)
const jan=new T.Group();jan.position.set(-.62,2.62,-.98);S.add(jan);const ceu=new T.MeshBasicMaterial({color:0x7cc9ff,toneMapped:false});mk(new T.PlaneGeometry(.92,.8),ceu,jan,0,0,.01).receiveShadow=false;
const mad=mat(0x8a4a28);for(const[w,h,x,y]of[[1.06,.08,0,.43],[1.06,.08,0,-.43],[.08,.9,-.49,0],[.08,.9,.49,0],[.045,.8,0,0]])mk(new T.BoxGeometry(w,h,.09),mad,jan,x,y,.03);
const astro=mk(new T.CircleGeometry(.1,32),new T.MeshBasicMaterial({color:0xffd84a,toneMapped:false}),jan,-.2,.12,.02);astro.castShadow=false;
// planta, prateleira, toalha
const folha=mat(0x3f9a45);const pl=new T.Group();pl.position.set(1.32,0,-.55);S.add(pl);mk(new T.CylinderGeometry(.19,.14,.32,28),mat(0xc8643a),pl,0,.16,0);
for(let i=0;i<13;i++){const a=i*2.4,l=mk(new T.SphereGeometry(.2,14,10),folha,pl,Math.cos(a)*.16,.62+.05*(i%5),Math.sin(a)*.12,[.34,1.35,.1]);l.rotation.set(Math.sin(a)*.6,-a,-Math.cos(a)*.65)}
mk(new T.BoxGeometry(.85,.05,.22),mad,S,.58,1.98,-.87);for(const[x,c,h]of[[.32,0xe4572e,.2],[.47,0xf0a51e,.26],[.62,0xffffff,.17]])mk(new T.CylinderGeometry(.055,.055,h,20),mat(c),S,x,2.005+h/2,-.87);mk(new T.SphereGeometry(.1,20,14),folha,S,.83,2.13,-.87,[1,.9,.9]);
// vaso sanitário com caixa acoplada
const vz=new T.Group();vz.position.set(.5,0,-.62);S.add(vz);const lou=mat(0xfdfbf6,{roughness:.18}),louT=mat(0xfdfbf6,{roughness:.18,transparent:true});
mk(new T.LatheGeometry([[0,0],[.2,0],[.2,.05],[.15,.16],[.17,.32],[.27,.5],[.29,.58],[.25,.6],[.21,.57],[.14,.42],[0,.38]].map(p=>new T.Vector2(...p)),48),lou,vz,0,0,.42,[1,1,1.22]);
mk(new T.BoxGeometry(.34,.5,.34),lou,vz,0,.33,.08);
const ass=mk(new T.TorusGeometry(.245,.032,14,48),mat(0xf0e2c4,{roughness:.3}),vz,0,.615,.42,[1,1.22,.7]);ass.rotation.x=Math.PI/2;
const ag=(o=.62)=>new T.MeshStandardMaterial({color:0x2fa8e6,roughness:.08,transparent:true,opacity:o,depthWrite:false});
const poca=mk(new T.CircleGeometry(.2,40),ag(.85),vz,0,.5,.42,[1,1.2,1]);poca.rotation.x=-Math.PI/2;
const cx=new T.Group();cx.position.set(0,.64,-.12);vz.add(cx);const w=.74,h=.66,d=.36,e=.03;// caixa, origem no fundo
mk(new T.BoxGeometry(w,h,e),mat(0x7fc4d6),cx,0,h/2,-d/2);for(const s of[-1,1])mk(new T.BoxGeometry(e,h,d),lou,cx,s*(w-e)/2,h/2,0);
const fr=mk(new T.BoxGeometry(w,h,e),louT,cx,0,h/2,d/2);
// fundo com furo
const sh=new T.Shape();sh.moveTo(-w/2,-d/2);sh.lineTo(w/2,-d/2);sh.lineTo(w/2,d/2);sh.lineTo(-w/2,d/2);const fu=new T.Path();fu.absarc(.02,0,.085,0,7);sh.holes.push(fu);
const fd=mk(new T.ExtrudeGeometry(sh,{depth:.05,bevelEnabled:false}),lou,cx,0,.0,0);fd.rotation.x=-Math.PI/2;
const tampa=mk(new T.BoxGeometry(w+.07,.065,d+.07),lou,cx,0,h+.034,0);const bot=mk(new T.CylinderGeometry(.045,.045,.03,24),mat(0xc9ced2,{metalness:.7,roughness:.25}),tampa,0,.04,0);
const agua=mk(new T.BoxGeometry(w-.07,1,d-.05),ag(.2),cx);agua.castShadow=false;const sup=mk(new T.PlaneGeometry(w-.07,d-.05,20,8),ag(.55),cx);sup.rotation.x=-Math.PI/2;sup.castShadow=false;
// torneira-boia, ladrão, assento e a borrachinha
const cz=mat(0x5d6f78),bc=mat(0xf4f4ef);mk(new T.CylinderGeometry(.028,.034,.46,20),cz,cx,-.25,.28,-.02);mk(new T.CylinderGeometry(.05,.05,.05,20),cz,cx,-.25,.52,-.02);const boia=mk(new T.CylinderGeometry(.075,.075,.1,28),mat(0xe4572e),cx,-.25,.4,-.02);
mk(new T.CylinderGeometry(.025,.025,.4,20,1,true),mat(0xf4f4ef,{side:2}),cx,.18,.25,-.02);mk(new T.BoxGeometry(.12,.035,.05),bc,cx,.14,.075,-.02);
const an=mk(new T.TorusGeometry(.092,.017,14,44),bc,cx,.02,.062,0);an.rotation.x=Math.PI/2;
const bor=new T.Group();bor.position.set(.125,.085,0);cx.add(bor);const bm=mat(0xc4101c,{roughness:.6});
const bg=new T.CylinderGeometry(.1,.094,.026,56,6);{const p=bg.attributes.position;for(let i=0;i<p.count;i++){const a=Math.atan2(p.getZ(i),p.getX(i)),r=Math.hypot(p.getX(i),p.getZ(i))/.1;p.setY(i,p.getY(i)+r*r*(.013*Math.sin(a*3+.6)+.007*Math.sin(a*5)))}bg.computeVertexNormals()}
mk(bg,bm,bor,-.105,0,0);mk(new T.SphereGeometry(.05,24,16),bm,bor,-.105,.012,0,[1,.6,1]);mk(new T.BoxGeometry(.05,.02,.06),bm,bor,-.005,0,0);
const rac=mat(0x5e0d14);for(let i=0;i<7;i++){const a=i*.9+.35,r=mk(new T.BoxGeometry(.036,.004,.005),rac,bor,-.105+Math.cos(a)*.078,.0165+.005*Math.sin(a*3+.6),Math.sin(a)*.078);r.rotation.y=-a+.3}
const cor=[];for(let i=0;i<9;i++){const o=mk(new T.TorusGeometry(.011,.0035,6,14),mat(0xd0d5d8,{metalness:.6,roughness:.3}),cx,.02,.13+i*.03,0);o.rotation.y=i%2*1.57;cor.push(o)}
// filetes e gotas
const jm=new T.MeshStandardMaterial({color:0x49c0ff,emissive:0x1579b8,emissiveIntensity:.5,roughness:.1});const got=[];const gg=new T.SphereGeometry(.0095,10,8);for(let i=0;i<130;i++){const o=mk(gg,jm,cx);o.castShadow=false;got.push(o)}
const fil=[];for(let i=0;i<5;i++){const o=mk(new T.CylinderGeometry(.005,.008,1,10),new T.MeshStandardMaterial({color:0x6fd0ff,roughness:.1,transparent:true,opacity:.85}),vz);o.castShadow=false;fil.push(o)}
const ond=[0,1,2].map(()=>{const o=mk(new T.RingGeometry(.9,1,40),new T.MeshBasicMaterial({color:0xffffff,transparent:true,depthWrite:false}),vz,0,.505,.42);o.rotation.x=-Math.PI/2;o.castShadow=false;return o});
const seta=new T.Group();cx.add(seta);const sm=new T.MeshBasicMaterial({color:0xffc93c,toneMapped:false});mk(new T.ConeGeometry(.05,.075,4),sm,seta,0,.037,0).rotation.x=Math.PI;mk(new T.BoxGeometry(.034,.09,.034),sm,seta,0,.115,0);
const N=anselmo();N.g.position.set(-.36,0,-.2);S.add(N.g);
// dinheiro descendo
const nt=tex(x=>{x.fillStyle='#5fbf6b';x.fillRect(0,0,256,256);x.strokeStyle='#e9ffe6';x.lineWidth=12;x.strokeRect(16,16,224,224);x.fillStyle='#e9ffe6';x.beginPath();x.ellipse(128,128,58,84,0,0,7);x.fill();x.fillStyle='#2c8a3f';x.font='100px L';x.textAlign='center';x.setTransform(.55,0,0,1,128,164);x.fillText('R$',0,0)},1,1);
const notas=Array.from({length:12},()=>mk(new T.BoxGeometry(.25,.005,.12),mat(0xffffff,{map:nt}),S));
// tempo
const ss=(a,b,t)=>{t=Math.min(1,Math.max(0,(t-a)/(b-a)));return t*t*(3-2*t)},mix=(a,b,k)=>a+(b-a)*k,pop=(a,t)=>{const x=(t-a)/.28;return x<=0?0:x>=1?1:1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2)};
const q=(p,n=0)=>palavras.filter(x=>x.t.replace(/[?!.,]/g,'').toLowerCase()===p)[n].s;
const A0=q('dinheiro')-.15,A1=q('culpa')-.25,A2=q('borrachinha'),A3=q('ressecou'),A4=q('veda'),A5=q('tu')-.25,A6=q('dia'),FIM=palavras.at(-1).e+.8;
const cams=[[0,V(.35,1.72,2.6),V(-.1,1.38,-.3)],[A0-.15,V(.3,1.7,2.35),V(-.1,1.38,-.3)],[A0+.2,V(.8,1.75,4.2),V(.05,1.14,-.3)],[A1,V(.7,1.7,3.9),V(.05,1.14,-.3)],[A1+.65,V(.75,2.05,2.75),V(.12,1.28,-.5)],[A2-.05,V(.85,1.85,1.75),V(.4,1.02,-.7)],[A2+.75,V(.62,1.18,.52),V(.52,.79,-.74)],[A3-.1,V(.5,1.1,.38),V(.52,.77,-.74)],[A4,V(.68,.95,.06),V(.53,.745,-.74)],[A5-.1,V(.4,.93,.06),V(.53,.745,-.74)],[A5+.3,V(0,1.68,2.0),V(-.26,1.46,-.2)],[A6-.1,V(0,1.67,1.85),V(-.26,1.46,-.2)],[A6+.35,V(.85,1.8,4.3),V(.05,1.36,-.3)],[FIM,V(.7,1.72,4.0),V(.05,1.38,-.3)]];
const Pl=[{t:'ÁGUA CORRENDO',a:q('água')-.05,b:A0-.1,c:'#d8232f',p:V(.35,1.1,-.3)},{t:'DINHEIRO INDO EMBORA',a:q('descendo'),b:A1,c:'#2c8a3f',p:V(.4,.3,.05)},{t:'RESSECADA',a:A3+.1,b:A4-.25,c:'#e4572e',p:V(.5,.86,-.74)},{t:'NÃO VEDA',a:A4-.2,b:A5-.1,c:'#d8232f',p:V(.5,.86,-.74)},{t:'DIA E NOITE',a:A6+.2,b:FIM+1,c:'#17706b',p:V(.45,1.72,-.6)}].map(o=>{o.el=document.body.appendChild(Object.assign(document.createElement('div'),{className:'o pill',textContent:o.t}));o.el.style.background=o.c;return o});
const cap=document.getElementById('cap'),tit=document.getElementById('tit'),forte=new Set(['ouvindo','dinheiro','vaso','borrachinha','ressecou','veda','noite']);
window.TOTAL=Math.round(FIM*FPS);
window.quadro=i=>{const t=i/FPS;
 let k=cams.findIndex(c=>c[0]>t);k=k<1?cams.length-1:k;const A=cams[k-1],B=cams[k],q=ss(A[0],B[0],t);cam.position.lerpVectors(A[1],B[1],q);cam.position.x+=Math.sin(t*1.3)*.008;cam.lookAt(A[2].clone().lerp(B[2],q));cam.updateMatrixWorld();
 const ab=ss(A1+.15,A1+.75,t),fe=ss(A5,A5+.4,t),frente=ss(A2-.45,A2,t);
 {const u=ab*(1-ss(A2+.8,A2+1.1,t));tampa.position.set(-.17*u,h+.034+.17*u,.2*u);tampa.rotation.z=.12*u;tampa.rotation.x=.25*u}
 fr.position.y=h/2;louT.opacity=1-.93*frente;louT.depthWrite=frente<.5;fr.castShadow=frente<.5;
 const niv=.43+.004*Math.sin(t*5);agua.scale.y=niv-.05;agua.position.y=.05+(niv-.05)/2;sup.position.y=niv;boia.position.y=niv-.01;
 {const p=sup.geometry.attributes.position;for(let j=0;j<p.count;j++)p.setZ(j,.004*Math.sin(p.getX(j)*22+t*6)+.003*Math.cos(p.getY(j)*30+t*5));p.needsUpdate=true;sup.geometry.computeVertexNormals()}
 bor.rotation.z=-(.05+.025*Math.sin(t*16)*ss(A4-.2,A4+.1,t));bor.position.y=.09;dentro.intensity=1.3*frente*(1-fe);
 got.forEach((o,j)=>{const f=(t*(.9+.5*((j*.37)%1))+j*.618)%1,a=j*2.39996;const on=ss(A4-.3,A4+.1,t);o.visible=j<30+100*on&&t>A2-.5&&t<A5+.2;const r=mix(.2,.07,f);o.position.set(.02+Math.cos(a)*r,.1+.05*(1-f)*Math.abs(Math.sin(j))-.1*Math.pow(f,3),Math.sin(a)*r*.75);o.scale.setScalar((.5+.7*((j*.71)%1))*Math.sin(f*Math.PI))});
 fil.forEach((o,j)=>{const a=-Math.PI/2+(j-2)*.3,len=.1;o.scale.set(1+.35*Math.sin(t*15+j*2),len,1);o.position.set(Math.cos(a)*.155,.5+len/2,.42+Math.sin(a)*.187)});
 ond.forEach((o,j)=>{const f=(t*.9+j/3)%1;o.scale.set(.05+.14*f,(.05+.14*f)*1.2,1);o.material.opacity=.75*(1-f)});
 seta.visible=t>A2+.15&&t<A3-.1;seta.position.set(.02,.17+.025*Math.abs(Math.sin(t*6)),.02);seta.scale.setScalar(Math.max(.001,.8*pop(A2+.15,t)));
 bm.emissive.set(0xff2020);bm.emissiveIntensity=.28*ss(A2,A2+.4,t)*(.6+.4*Math.sin(t*7));
 // dia e noite no final
 const dn=ss(A6+.3,A6+.8,t);ceu.color.set(0x7cc9ff).lerp(new T.Color(0x18205a),dn);astro.material.color.set(dn>.5?0xf6f2d8:0xffd84a);astro.position.y=.12-.62*Math.sin(dn*Math.PI);astro.visible=astro.position.y>-.28;astro.position.x=mix(-.24,.24,dn);
 sol.intensity=mix(2.7,.75,dn);sol.color.set(0xffe2b4).lerp(new T.Color(0x9db4ff),dn);hemi.intensity=mix(1.5,.72,dn);
 // Seu Anselmo age
 const ouve=1-ss(A0-.2,A0+.05,t),din=ss(A0-.15,A0+.15,t)*(1-ss(A1-.2,A1+.05,t)),alc=ss(A1-.05,A1+.2,t)*(1-ss(A2+.8,A2+1.1,t)),dedo=ss(A5-.1,A5+.2,t)*(1-ss(A6-.05,A6+.25,t)),fim=ss(A6-.05,A6+.25,t);
 N.g.rotation.y=.35*ouve+.45*din+1.0*alc+.28*dedo+.2*fim;
 const bal=Math.sin(t*9),E=V(-.3,.84,.1),D=V(.3,.84,.1);D.lerp(V(.27,1.5,.1),ouve);E.lerp(V(-.27,.9,.12),ouve);
 D.lerp(V(.44,1.12+.02*bal,.3),din);E.lerp(V(-.27,.9,.12),din);
 cx.updateMatrixWorld(true);N.g.updateMatrixWorld(true);const pg=(x,z)=>N.g.worldToLocal(tampa.localToWorld(V(x,-.03,z)));D.lerp(pg(-.4,-.06),alc);E.lerp(pg(-.3,.21),alc);
 D.lerp(V(.3+.03*bal,1.4,.33),dedo);E.lerp(V(-.27,.9,.12),dedo);D.lerp(V(.27,.9,.12),fim);E.lerp(V(-.27,.9,.12),fim);
 N.maos(E,D,0,Math.max(ouve,.85*dedo));N.aponta(1,Math.max(din,dedo));N.tr.scale.y=1+.006*Math.sin(t*3);N.tr.rotation.x=.05*dedo+.03*ouve;
 N.h.rotation.y=.15*ouve+.12*Math.sin(t*2)*din+fim*Math.sin((t-A6)*7.5)*.24+.1*alc;N.h.rotation.x=.04+.1*din+.3*alc+.05*dedo*bal*.6;N.h.rotation.z=-.2*ouve+.05*Math.sin(t*2.6)*(1-alc);
 N.expr(ouve>.5?.25:1,[1.1,A0+.9,A1+.4,A5+.7,A6+1.3].some(b=>t>b&&t<b+.11),.007*ouve+.009*din,-.006*din-.008*alc);
 notas.forEach((o,k)=>{const f=(t-A0-.1-k*.2)/.95;o.visible=f>0&&f<1;o.position.set(.5+Math.sin(k*2.1+t*5)*.1*(1-f),mix(2.25,.56,f*f*.5+f*.5),-.2+.05*Math.cos(k*3+t*4)*(1-f)+.03);o.rotation.set(1.1+Math.sin(t*6+k)*.6,t*2+k,Math.sin(t*5+k*2)*.6);o.scale.setScalar(1-.45*ss(.8,1,f))});
 R.render(S,cam);
 let p=-1;palavras.forEach((x,j)=>{if(t>=x.s-.03)p=j});const x=palavras[p];if(x&&t<x.e+.45){const n=x.t.replace(/[?!.,]/g,'');cap.textContent=n[0].toUpperCase()+n.slice(1);cap.style.color=forte.has(n)?'#ffc93c':'#fff';cap.style.transform=`translate(-50%,-50%) scale(${.8+.2*pop(x.s-.03-.03,t)})`}else cap.textContent='';
 tit.textContent='OBTURADOR';const z=t>A2+.25&&t<A3-.1?pop(A2+.25,t):0;tit.style.transform=`translate(-50%,-50%) rotate(-4deg) scale(${z})`;
 Pl.forEach(o=>{const s=t>o.a&&t<o.b?pop(o.a,t):0;const v=o.p.clone().project(cam);o.el.style.left=Math.min(800,Math.max(280,(v.x+1)*540))+'px';o.el.style.top=Math.min(1080,Math.max(300,(1-v.y)*960))+'px';o.el.style.transform=`translate(-50%,-50%) scale(${s})`});
};window.pronto=1;
