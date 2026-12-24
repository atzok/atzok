import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {Reflector} from 'three/examples/jsm/objects/Reflector.js';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';import {OutputPass} from 'three/examples/jsm/postprocessing/OutputPass.js';import {N8AOPass} from 'n8ao';
const W=1.3,D=2.8,H=2.4,OW=1080,OH=1920;
let seed=7;const R=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k;
const P=(t,a,d)=>cl((t-a)/d),ss=k=>k*k*(3-2*k),eo=k=>1-Math.pow(1-k,3);
const back=k=>{const c=1.5;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)};
const bounce=k=>{if(k>=1)return 1;if(k<.55)return (k/.55)**2;k=(k-.775)/.225;return 1-.07*(1-k*k)};
// ---------- texturas
function tex(w,h,f,rx=1,ry=1){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rx,ry);t.anisotropy=4;return t}
const marble=()=>tex(384,512,(g,w,h)=>{g.fillStyle='#cdbfa9';g.fillRect(0,0,w,h);for(let i=0;i<150;i++){const x=R()*w,y=R()*h,r=15+R()*70,c=['130,108,84','232,222,204','160,132,98','112,98,84','214,190,150'][i%5];const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,`rgba(${c},${.12+R()*.3})`);q.addColorStop(.6,`rgba(${c},.1)`);q.addColorStop(1,`rgba(${c},0)`);g.fillStyle=q;g.save();g.translate(x,y);g.rotate(-.7);g.scale(1,.45);g.translate(-x,-y);g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
 g.lineWidth=1.5;for(let i=0;i<14;i++){g.strokeStyle=`rgba(105,82,60,${.15+R()*.3})`;g.beginPath();let x=R()*w,y=R()*h;g.moveTo(x,y);for(let j=0;j<8;j++){x+=20+R()*18-6;y-=R()*34-6;g.lineTo(x,y)}g.stroke()}});
const speck=(base,cs,n=900,s=512,a=.12)=>tex(s,s,(g,w,h)=>{g.fillStyle=base;g.fillRect(0,0,w,h);for(let i=0;i<n;i++){g.fillStyle=cs[i%cs.length];g.globalAlpha=a*R();g.beginPath();g.ellipse(R()*w,R()*h,4+R()*46,3+R()*22,R()*3,0,7);g.fill()}});
const wood=(a,b)=>tex(256,512,(g,w,h)=>{g.fillStyle=a;g.fillRect(0,0,w,h);for(let i=0;i<130;i++){g.strokeStyle=b;g.globalAlpha=.05+R()*.2;g.lineWidth=1+R()*2;let x=R()*w;g.beginPath();g.moveTo(x,0);g.bezierCurveTo(x+12*R(),h*.3,x-12*R(),h*.6,x+6*R(),h);g.stroke()}});
const rattan=tex(256,256,(g,w,h)=>{g.fillStyle='#6e4f2c';g.fillRect(0,0,w,h);g.lineCap='round';const n=8,s=w/n;for(const[c,l]of[['#a97f4b',11],['#e0ba83',7]]){g.strokeStyle=c;g.lineWidth=l;for(let i=-n;i<=2*n;i++){g.beginPath();g.moveTo(i*s,0);g.lineTo(i*s+w,h);g.moveTo(i*s,0);g.lineTo(i*s-w,h);g.stroke()}g.lineWidth=l*.7;for(let i=0;i<=n;i++){g.beginPath();g.moveTo(0,i*s);g.lineTo(w,i*s);g.stroke()}}},4,6);
const kilim=tex(512,1024,(g,w,h)=>{g.fillStyle='#a8452c';g.fillRect(0,0,w,h);const s=16;const dia=(cx,cy,n,c)=>{g.fillStyle=c;for(let j=-n;j<=n;j++){const k=n-Math.abs(j);g.fillRect(cx-(k+.5)*s,cy+(j-.5)*s,(2*k+1)*s,s)}};
 g.fillStyle='#efe1c4';g.fillRect(0,0,w,s*3);g.fillRect(0,h-s*3,w,s*3);g.fillRect(0,0,s*3,h);g.fillRect(w-s*3,0,s*3,h);for(let i=0;i<h/s;i+=4){dia(s*3,i*s+s*2,1,'#a8452c');dia(w-s*3,i*s+s*2,1,'#a8452c')}
 for(const cy of[190,512,834]){dia(w/2,cy,9,'#efe1c4');dia(w/2,cy,7,'#c98a2b');dia(w/2,cy,5,'#a8452c');dia(w/2,cy,3,'#efe1c4');dia(w/2,cy,1,'#8a2f1e')}for(const cy of[351,673])for(const x of[130,382])dia(x,cy,3,'#c98a2b');
 for(let i=0;i<9000;i++){g.fillStyle=i%2?'#fff':'#000';g.globalAlpha=.05;g.fillRect(R()*w,R()*h,5,1.5)}});
const arte=k=>tex(256,320,(g,w,h)=>{g.fillStyle=k?'#e8663c':'#f3d9a8';g.fillRect(0,0,w,h);const c=k?['#f6c445','#1c4fa8','#e58fa6','#2d7a5a','#f7ead1']:['#1c4fa8','#e8663c','#f0a92e','#2d7a5a','#d86a8a'];for(let i=0;i<9;i++){g.fillStyle=c[i%5];g.beginPath();g.ellipse(40+R()*180,50+R()*230,24+R()*42,16+R()*26,R()*3,0,7);g.fill()}g.strokeStyle='#23303f';g.lineWidth=5;g.beginPath();g.moveTo(128,320);g.quadraticCurveTo(110,180,140,60);g.stroke()});
const conc=speck('#a59c90',['#7d756b','#c2b9ac','#8e8478'],700,512,.25);
// ---------- materiais
const M=(c,r=.6,m=0,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m,...o});
const brass=M('#c39a4e',.28,1),chrome=M('#c9ced2',.18,1),white=M('#f1efea',.22),plast=M('#e9e6dc',.45),blue=M('#1746a0',.5),blueD=M('#123a8a',.55),must=M('#cf8a1e',.38),oak=M('#fff',.55,0,{map:wood('#b98450','#6d4522')}),oldwood=M('#fff',.6,0,{map:wood('#8d7761','#4d3e31')}),terr=M('#b5623a',.8),leaf=M('#3f8f3a',.6,0,{side:2}),leaf2=M('#6fb04a',.6,0,{side:2}),amberB=M('#4a2408',.15),label=M('#efe6d6',.7),black=M('#1a1a1c',.95),dark=M('#2a2a2c',.6),rope=M('#e6d6b6',.9),soil=M('#38271c',1);
const glassM=new THREE.MeshStandardMaterial({color:'#dbeeea',roughness:.05,metalness:.1,transparent:true,opacity:.13,side:2,depthWrite:false});
const curtM=new THREE.MeshStandardMaterial({color:'#f07c00',envMapIntensity:.25,roughness:.5,transparent:true,opacity:.87,side:2,emissive:'#e06a00',emissiveIntensity:.28,depthWrite:false});
// ---------- cena
const scene=new THREE.Scene();scene.background=new THREE.Color('#d9cfc2');
const ren=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});ren.setPixelRatio(1);
ren.toneMapping=THREE.ACESFilmicToneMapping;ren.shadowMap.enabled=true;ren.shadowMap.type=THREE.PCFSoftShadowMap;
const pm=new THREE.PMREMGenerator(ren);scene.environment=pm.fromScene(new RoomEnvironment(),.04).texture;
const cam=new THREE.PerspectiveCamera(60,9/16,.02,40);
let comp,ao;const hemi=new THREE.HemisphereLight('#fff6ea','#b08a6a',.7);scene.add(hemi);
const sun=new THREE.DirectionalLight('#fff1dc',2);sun.position.set(1.9,5.2,1.3);sun.target.position.set(.45,.4,-1.5);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-2.2,right:2.2,top:2.6,bottom:-2.6,near:.5,far:10});sun.shadow.radius=5;sun.shadow.bias=-.0006;sun.shadow.normalBias=.012;scene.add(sun,sun.target);
const lamp=new THREE.PointLight('#ffe2b0',0,5,1.6);lamp.position.set(.65,2.05,-1.3);scene.add(lamp);
const winL=new THREE.PointLight('#dcecff',1,3,1.5);winL.position.set(.25,1.7,-2.4);scene.add(winL);
const scon=new THREE.PointLight('#ffc981',0,2,1.6);scon.position.set(.2,1.93,-.85);scene.add(scon);
const G=(...c)=>{const g=new THREE.Group();c.length&&g.add(...c);return g};
const me=(g,m,x=0,y=0,z=0,sh=true)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=sh&&!m.transparent;o.receiveShadow=true;return o};
const box=(w,h,d,m,x,y,z,r=.008)=>me(r?new RoundedBoxGeometry(w,h,d,2,Math.min(r,w/2.1,h/2.1,d/2.1)):new THREE.BoxGeometry(w,h,d),m,x,y,z);
const cyl=(r1,r2,h,m,x,y,z,s=28)=>me(new THREE.CylinderGeometry(r1,r2,h,s),m,x,y,z);
const sph=(r,m,x,y,z)=>me(new THREE.SphereGeometry(r,28,20),m,x,y,z);
const tube=(pts,r,m,s=30)=>me(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(...p))),s,r,10),m);
const lathe=(pts,m,x,y,z)=>me(new THREE.LatheGeometry(pts.map(p=>new THREE.Vector2(...p)),40),m,x,y,z);
const add=(o,p=scene)=>{p.add(o);return o};
const rot=(o,x=0,y=0,z=0)=>{o.rotation.set(x,y,z);return o};
// casca: janela na parede ESQUERDA, z -2.2..-2.6, y 1.4..2.0
const shellM=M('#fff',.95,0,{map:conc}),outer=M('#efe7da',.9);
const wallBox=(w,h,d,x,y,z)=>{const o=add(box(w,h,d,shellM,x,y,z,0));o.castShadow=false;return o};
const T=.1;
[[1.4,0,D,D/2],[H-2,2,D,D/2],[.6,1.4,2.2,1.1],[.6,1.4,.2,2.7]].forEach(([h,y0,d,zc])=>wallBox(T,h,d,-T/2-.012,y0+h/2,-zc));
wallBox(T,H,D,W+T/2+.012,H/2,-D/2);wallBox(W+2*T+.024,H,T,W/2,H/2,-D-T/2-.012);
const floorBase=wallBox(W+2*T+.024,.1,D+T,W/2,-.065,-D/2);
add(box(9,.1,9,M('#cbbfb0',1),W/2,-.2,-D/2,0));
const front=add(G());front.add(box(.22,H,T,outer,.0,H/2,T/2,0),box(.22,H,T,outer,W,H/2,T/2,0));front.add(box(.05,2.1,.13,white,.13,1.05,T/2),box(.05,2.1,.13,white,W-.13,1.05,T/2),box(.04,2.05,.86,white,W-.12,1.03,.52));
const caps=add(G(box(T,.02,D+.2,outer,-T/2-.012,H+.01,-D/2,0),box(T,.02,D+.2,outer,W+T/2+.012,H+.01,-D/2,0),box(W+.2,.02,T,outer,W/2,H+.01,-D-T/2-.01,0)));
caps.children.forEach(o=>o.castShadow=false);front.children.forEach(o=>o.castShadow=false);const ceil=add(G());for(let i=0;i<13;i++){const b=box(.096,.02,D+.3,M('#eeedea',.4),.05+i*.1,H+.012,-D/2+.1,.006);b.castShadow=false;ceil.add(b)}
for(const x of[.015,W-.015]){const b=box(.03,.03,D,white,x,H-.012,-D/2);b.castShadow=false;ceil.add(b)}{const b=box(W,.03,.03,white,W/2,H-.012,-D+.015);b.castShadow=false;ceil.add(b)}
const sky=M('#fff',1,0,{emissive:'#a9d4ff',emissiveIntensity:1.0});
add(G(me(new THREE.PlaneGeometry(.4,.6),sky,-.09,1.7,-2.4).rotateY(Math.PI/2),...[1.42,1.7,1.98].map(y=>box(.05,.035,.4,white,-.02,y,-2.4)),...[-2.215,-2.585].map(z=>box(.05,.6,.03,white,-.02,1.7,z)),box(.03,.6,.02,white,-.03,1.7,-2.4)));
// ---------- azulejos instanciados
function cells(us,vs,skip){const a=[];for(let i=0;i<us.length-1;i++)for(let j=0;j<vs.length-1;j++){const u0=us[i],u1=us[i+1],v0=vs[j],v1=vs[j+1],u=(u0+u1)/2,v=(v0+v1)/2;if(skip&&skip(u,v))continue;a.push({u,v,w:u1-u0,h:v1-v0,r:R(),r2:R(),r3:R()})}return a}
const rng=(a,b,s)=>{const o=[a];let x=a;while(x+s<b-1e-6){x+=s;o.push(+x.toFixed(4))}o.push(b);return o};
const win=(u,v)=>u>2.2&&u<2.6&&v>1.4&&v<2;
const ux=new THREE.Vector3(),q=new THREE.Quaternion(),q2=new THREE.Quaternion(),e=new THREE.Euler(),m4=new THREE.Matrix4(),sc=new THREE.Vector3();
const FACE={L:{n:[1,0,0],at:c=>[0,c.v,-c.u],r:[0,Math.PI/2,0]},R:{n:[-1,0,0],at:c=>[W,c.v,-c.u],r:[0,-Math.PI/2,0]},B:{n:[0,0,1],at:c=>[c.u,c.v,-D],r:[0,0,0]},F:{n:[0,1,0],at:c=>[c.u,0,-c.v],r:[-Math.PI/2,0,0]}};
class Tiles{constructor(cs,face,mats,gap,th,tilt=0,off=0){this.f=FACE[face];this.gap=gap;this.th=th;this.off=off;this.g=add(G());this.m=mats.map((m,k)=>{const l=cs.filter((_,i)=>i%mats.length===k);const im=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1),m,l.length);im.receiveShadow=true;im.castShadow=false;im.frustumCulled=false;im.userData=l;this.g.add(im);return im});cs.forEach(c=>{c.tx=(c.r2-.5)*tilt;c.ty=(c.r3-.5)*tilt});this.b=new THREE.Quaternion().setFromEuler(new THREE.Euler(...this.f.r))}
 up(fn){for(const im of this.m){im.userData.forEach((c,i)=>{const s=fn?fn(c):{s:1};const p=this.f.at(c),n=this.f.n,o=(s.o||0)+this.off;ux.set(p[0]+n[0]*o,p[1]+n[1]*o-(s.d||0),p[2]+n[2]*o);q.copy(this.b);e.set(c.tx+(s.rx||0),c.ty+(s.ry||0),s.rz||0);q2.setFromEuler(e);q.multiply(q2);const k=Math.max(s.s,1e-4);sc.set((c.w-this.gap)*k,(c.h-this.gap)*k,this.th*Math.min(k,1));m4.compose(ux,q,sc);im.setMatrixAt(i,m4)});im.instanceMatrix.needsUpdate=true}}}
const marbs=[0,1,2,3].map(()=>M('#fff',.2,0,{map:marble()})),creamT=M('#ddd3c1',.25),floorOld=[0,1].map(()=>M('#fff',.42,0,{map:speck('#b99d80',['#8f7257','#d2ba9d','#a88a6c'],300,256,.3)}));
const zO=[0,.2,.6,1,1.4,1.8,2.2,2.6,2.8],yO=[0,.2,.8,1.4,2,2.4];
const old=[new Tiles(cells(zO,yO,win),'L',marbs,.006,.012,.004),new Tiles(cells(zO,yO),'R',marbs,.006,.012,.004),new Tiles(cells([0,.65,1.3],rng(0,2.4,.3)),'B',[creamT],.007,.012,.003),new Tiles(cells(rng(0,1.3,.44),rng(0,2.8,.44)),'F',floorOld,.008,.012)];
const grO=M('#5d4637',.9);const grOld=add(G());const pl=(w,h,m,x,y,z,ry,rx=0)=>{const o=me(new THREE.PlaneGeometry(w,h),m,x,y,z,false);o.rotation.set(rx,ry,0);return o};
const wallPl=(m,o)=>[pl(D,1.4,m,o,.7,-D/2,Math.PI/2),pl(D,.4,m,o,2.2,-D/2,Math.PI/2),pl(2.2,.6,m,o,1.7,-1.1,Math.PI/2),pl(.2,.6,m,o,1.7,-2.7,Math.PI/2),pl(D,H,m,W-o,1.2,-D/2,-Math.PI/2),pl(W,H,m,W/2,1.2,-D+o,0)];
grOld.add(...wallPl(grO,.001),pl(W,D,grO,W/2,.001,-D/2,0,-Math.PI/2));
const whT=M('#f6f2ea',.12),z2=rng(0,2.8,.2),y2=rng(0,2.4,.2),x2=[0,.05,.25,.45,.65,.85,1.05,1.25,1.3];
const nw=[new Tiles(cells(z2,y2,win),'L',[whT],.008,.012,.012),new Tiles(cells(z2,y2),'R',[whT],.008,.012,.012),new Tiles(cells(x2,y2),'B',[whT],.008,.012,.012)];
const grT=M('#c8693f',.9),grL=M('#d9cdbd',.9);const grN=[new Tiles(cells(z2,y2,win),'L',[grL],0,.004),new Tiles(cells(z2,y2),'R',[grT],0,.004),new Tiles(cells(x2,y2),'B',[grT],0,.004)];
const terM=['#b9775a','#c28264','#ae6d51'].map(c=>M(c,.6,0,{map:speck('#fff',['#b98a70','#ffe9d8','#d9b49a'],120,256,.3)}));
const nf=new Tiles(cells(rng(0,1.3,.3),rng(0,2.8,.3)),'F',terM,.009,.014),ngf=new Tiles(cells(rng(0,1.3,.3),rng(0,2.8,.3)),'F',[M('#b9a48c',.95)],0,.004);
// ---------- ANTES
const A={};const an=(k,g)=>(A[k]=add(g),g);
{const g=an('pia',G());g.add(box(.42,.36,.72,M('#ece7dd',.35),.21,.63,-.9),box(.012,.27,.34,M('#e4ddd0',.3),.428,.6,-.725),box(.012,.27,.34,M('#e4ddd0',.3),.428,.6,-1.075),box(.02,.03,.33,chrome,.436,.75,-.725),box(.02,.03,.33,chrome,.436,.75,-1.075),box(.012,.05,.7,oldwood,.425,.79,-.9));
 const t=M('#f3eee3',.3);g.add(box(.45,.03,.1,t,.225,.835,-.58),box(.45,.03,.12,t,.225,.835,-1.22),box(.11,.03,.76,t,.055,.835,-.9),box(.06,.03,.76,t,.42,.835,-.9),box(.3,.02,.56,t,.25,.76,-.9));
 g.add(cyl(.025,.025,.006,chrome,.24,.775,-.9),tube([[.06,.84,-.95],[.06,1.0,-.95],[.1,1.06,-.95],[.17,1.05,-.95],[.18,1.0,-.95]],.011,chrome),
 cyl(.032,.034,.17,M('#127a86',.3),.07,.935,-1.1),cyl(.015,.02,.04,black,.07,1.04,-1.1),cyl(.02,.02,.1,plast,.09,.9,-1.22),cyl(.01,.012,.03,black,.09,.965,-1.22),
 box(.24,.07,.17,M('#3a2c26',.7),.2,.885,-.6,.015),rot(box(.05,.12,.08,M('#d8a32a',.9),.24,.97,-.57),.2,0,.2),cyl(.018,.018,.16,plast,.15,.97,-.6),cyl(.022,.022,.1,M('#a9c3cc',.1),.3,.95,-.64),rot(cyl(.006,.006,.18,M('#e24a4a',.5),.3,1,-.64),.2,0,.2),rot(cyl(.006,.006,.18,M('#3a78d8',.5),.31,1,-.63),-.2,0,-.2))}
{const g=an('espelho',G());g.add(rot(box(.13,.55,.24,plast,.065,1.55,-.66),0,0,.0),box(.012,.5,.24,oldwood,.136,1.57,-.66),box(.012,.5,.36,M('#cfd6d6',.08,.9),.03,1.53,-.98));rot(g,.03)}
const vaso=(novo)=>{const c=M(novo?'#fbfaf6':'#ece7da',.12),g=G();const b=lathe([[0,0],[.13,0],[.135,.02],[.1,.12],[.105,.2],[.17,.33],[.185,.385],[.18,.4],[.145,.4],[.12,.34],[.06,.27],[0,.255]],c,.44,0,-1.5);b.scale.x=1.32;b.material=c.clone();b.material.side=2;g.add(b,box(.24,.36,.2,c,.24,.18,-1.5,.04));
 const oval=(r,h,m)=>{const o=cyl(r,r,h,m,0,0,0,48);o.scale.x=1.32;return o};
 const s=me(new THREE.TorusGeometry(.157,.024,12,48),c,.44,.412,-1.5);s.rotation.x=Math.PI/2;s.scale.set(1.32,1,.5);g.add(s);
 if(novo){const l=oval(.18,.018,c);l.position.set(.44,.435,-1.5);g.add(l);const l2=oval(.165,.012,c);l2.position.set(.44,.448,-1.5);g.add(l2)}else{const p=G(oval(.178,.014,c));p.children[0].position.x=.235;p.position.set(.205,.43,-1.5);p.rotation.z=1.75;g.add(p);const w=cyl(.09,.09,.004,M('#a9c9cf',.05),.44,.3,-1.5);w.scale.x=1.3;g.add(w)}return g};
an('vaso',vaso(false));
const tq=an('caixa',G());tq.position.set(0,1.62,-1.5);{const m=M('#e9e5d8',.35);tq.add(box(.17,.34,.36,m,.09,0,0,.035),box(.185,.04,.375,m,.092,.17,0,.018),cyl(.016,.016,.01,dark,.18,.1,.12).rotateZ(Math.PI/2),tube([[.09,-.16,-.17],[.13,-.2,-.24],[.09,-.05,-.36],[.02,.05,-.42]],.008,plast))}
const cano=an('cano',G());cano.add(cyl(.024,.024,1.05,M('#ddd6c6',.4),.05,.93,-1.5),cyl(.032,.032,.05,M('#cfc7b5',.4),.05,1.42,-1.5),cyl(.032,.032,.05,M('#cfc7b5',.4),.05,.44,-1.5));
{const g=an('misc',G());g.add(box(.012,.09,.07,plast,.008,1.42,-1.25),box(.012,.09,.07,plast,.008,.98,-1.68),cyl(.013,.013,.05,chrome,.03,1.42,-1.78).rotateZ(Math.PI/2));const p=box(.03,.26,.1,M('#e8b312',1),.045,1.27,-1.8,.014);g.add(p);
 g.add(cyl(.02,.03,.07,M('#6a6c6e',.4,.6),.035,2.12,-1.35).rotateZ(Math.PI/2),box(.03,.02,.3,chrome,W-.05,1.5,-1.2));const r=box(.5,.022,.36,M('#6d6871',1),.95,.022,-1.68,.01);g.add(r);const k=box(.42,.014,.95,black,.86,.02,-.72,.006);g.add(k);g.add(cyl(.09,.075,.26,M('#1f5a3c',.4),.12,.14,-1.27),cyl(.093,.093,.02,M('#17452e',.4),.12,.275,-1.27));
 g.add(cyl(.014,.014,.02,chrome,.95,1.75,-D+.015).rotateX(Math.PI/2),box(.02,.2,.12,dark,W-.03,1.32,-2.4),rot(box(.05,.17,.06,M('#ef5a34',.4),W-.06,1.4,-2.4),.2))}
const chuv=(m,g)=>{g.add(cyl(.03,.03,.012,m,.65,2.08,-D+.018).rotateX(Math.PI/2),tube([[.65,2.08,-D],[.65,2.1,-D+.12],[.65,2.07,-D+.22]],.011,m));return g};
{const g=an('chuveiro',chuv(chrome,G()));g.add(cyl(.05,.09,.05,plast,.65,2.03,-D+.23),tube([[.68,2.02,-D+.2],[.74,1.7,-D+.12],[.72,1.2,-D+.1],[.76,.85,-D+.14],[.83,.8,-D+.18]],.007,plast,50),cyl(.03,.03,.03,chrome,.65,1.1,-D+.02).rotateX(Math.PI/2))}
const boxG=(m)=>{const g=G();g.add(box(W-.02,.045,.035,m,W/2,1.95,-1.93),box(W-.02,.025,.04,m,W/2,.022,-1.93),box(.025,1.93,.03,m,.02,.98,-1.93),box(.025,1.93,.03,m,W-.02,.98,-1.93));const a=me(new THREE.BoxGeometry(.64,1.88,.008),glassM,.34,.98,-1.94,false),b=me(new THREE.BoxGeometry(.64,1.88,.008),glassM,.95,.98,-1.92,false);g.add(a,b,box(.006,1.88,.012,M('#a9c4bf',.2),.655,.98,-1.94),sph(.014,plast,.68,1.02,-1.9));return g};
an('box',boxG(white));
const bulb=an('bulbo',G());bulb.position.set(.62,H,-1.3);const bulbM=M('#fff8e6',.3,0,{emissive:'#ffdf9a',emissiveIntensity:0});bulb.add(tube([[0,0,0],[.01,-.08,0],[0,-.15,0]],.005,black),cyl(.022,.026,.06,plast,0,-.17,0),sph(.042,bulbM,0,-.24,0));bulb.children[2].castShadow=false;
// ---------- piadas
const refl=(w,h)=>{const r=new Reflector(new THREE.PlaneGeometry(w,h),{textureWidth:640,textureHeight:900,color:0xc4c8c8});r.rotation.y=Math.PI/2;return r};
const bigM=add(G());bigM.add(box(.02,1.12,1.34,brass,.0,0,0),refl(1.28,1.06));bigM.children[1].position.x=.012;
const tub=add(G());{const c=M('#fbfaf6',.12,0,{side:2});const sh=(s,y,h)=>{const o=lathe([[.55*s,0],[.8*s,.05],[.95*s,.3],[1*s,h],[1.05*s,h+.02],[1.05*s,h]],c,0,y,0);return o};const o=sh(.42,.06,.5);o.scale.set(1,1,1.9);const b=cyl(.24,.24,.02,c,0,.08,0);b.scale.z=1.9;tub.add(o,b);for(const[x,z]of[[.22,.5],[-.22,.5],[.22,-.5],[-.22,-.5]])tub.add(sph(.05,brass,x,.05,z));tub.add(tube([[0,.45,-.82],[0,.75,-.82],[0,.8,-.72],[0,.74,-.64]],.018,brass))}
const pano=add(G());{pano.add(box(.03,.13,.17,M('#4aa3d8',1),0,0,0,.014))}
// reforma: tijolos + cano que entra
const tij=add(G());for(let j=0;j<13;j++)for(let i=0;i<(j%2?2:3);i++){const b=box(.05,.074,.155,M(['#b5563a','#a94c33','#c1654a'][(i*2+j)%3],.9),.012,.05+j*.08,-1.5+(i-(j%2?.5:1))*.165,.006);b.userData={k:j*2.5+i};tij.add(b)}
const mas=add(box(.016,1.08,.54,M('#b9b0a2',.95),0,.55,-1.5,.002));
const canoN=add(cyl(.024,.024,1.0,M('#7a5a3a',.4),0,.55,-1.5));
const polido=add(pl(W,D,M('#d8cdbb',.02,.35),W/2,.012,-D/2,0,-Math.PI/2));
const falso=add(box(.03,1.7,1.1,M('#fff',.15,0,{map:marble()}),0,0,0,.004));
// ---------- DEPOIS
const N={};const nn=(k,g)=>(N[k]=add(g),g);
{nn('vaso',vaso(true));const g=nn('tanque',G()),c=M('#fbfaf6',.12);g.add(box(.17,.34,.36,c,.1,.58,-1.5,.03),box(.185,.035,.375,c,.1,.765,-1.5,.014),cyl(.022,.022,.012,chrome,.1,.786,-1.5));const p=G(cyl(.05,.05,.1,white,.09,.86,-1.3).rotateX(Math.PI/2),tube([[.0,.92,-1.3],[.09,.92,-1.3],[.09,.86,-1.3]],.006,brass));g.add(p)}
const faixa=nn('faixa',G());{const f=box(.004,.78,1,M('#1746a0',.55),0,0,0,0);f.name='f';faixa.add(f)}
const rolo=add(G(cyl(.04,.04,.24,M('#2a62c9',.9),0,0,0),tube([[0,-.13,0],[.04,-.16,0],[.08,-.05,0],[.08,-.3,0]],.007,chrome),cyl(.014,.014,.16,M('#e24a2a',.5),.08,-.36,0)));
const portas=[];{const g=nn('gab',G());g.add(box(.42,.6,.02,blue,.22,.5,-.55),box(.42,.6,.02,blue,.22,.5,-1.25),box(.42,.02,.72,blueD,.22,.21,-.9),box(.02,.6,.72,blueD,.02,.5,-.9),box(.46,.03,.76,blue,.23,.815,-.9),box(.02,.04,.7,blue,.42,.78,-.9),box(.38,.015,.68,oak,.21,.5,-.9));for(const z of[-.57,-1.23])for(const x of[.05,.4])g.add(box(.04,.2,.04,blueD,x,.1,z));
 g.add(cyl(.05,.05,.12,M('#efe6d6',1),.25,.57,-.75),cyl(.05,.05,.12,M('#e58f5a',1),.25,.57,-1.05));
 for(const s of[1,-1]){const d=G();const w=.345;d.position.set(.43,.5,s>0?-.553:-1.247);const c=-s*w/2;d.add(box(.02,.55,.045,blue,0,0,-s*.0225),box(.02,.55,.045,blue,0,0,-s*(w-.0225)),box(.02,.05,w,blue,0,.25,c),box(.02,.05,w,blue,0,-.25,c),me(new THREE.BoxGeometry(.006,.46,w-.08),M('#fff',.85,0,{map:rattan}),0,0,c),sph(.013,brass,.02,.02,-s*(w-.022)));d.userData.s=s;portas.push(d);g.add(d)}}
{const g=nn('cuba',G());const y=.83;g.add(box(.36,.02,.5,must,.24,y+.012,-.9),box(.03,.13,.5,must,.4,y+.065,-.9,.012),box(.07,.13,.5,must,.085,y+.065,-.9,.012),box(.36,.13,.03,must,.24,y+.065,-.665,.012),box(.36,.13,.03,must,.24,y+.065,-1.135,.012),cyl(.024,.024,.008,chrome,.25,y+.026,-.9));const t=nn('torn',G());t.add(cyl(.02,.022,.2,brass,.075,y+.23,-.9),tube([[.075,y+.27,-.9],[.13,y+.28,-.9],[.19,y+.27,-.9],[.2,y+.22,-.9]],.012,brass),rot(box(.07,.012,.016,brass,.1,y+.34,-.9),0,0,.2))}
const garrafa=(x,y,z,s=1)=>{const g=G(cyl(.032,.032,.11,amberB,0,.055,0),cyl(.0325,.0325,.05,label,0,.05,0),cyl(.012,.03,.02,amberB,0,.12,0),cyl(.01,.01,.03,black,0,.143,0),box(.045,.008,.012,black,.012,.16,0));g.position.set(x,y,z);g.scale.setScalar(s);return g};
const vasinho=(x,y,z,s,n,l=leaf,lon=.14)=>{const g=G(cyl(.05,.038,.075,terr,0,.0375,0),cyl(.054,.054,.018,terr,0,.07,0),cyl(.045,.045,.006,soil,0,.078,0));const ps=[];for(let i=0;i<n;i++){const a=i*2.4+R(),t=.35+R()*.75,k=new THREE.ShapeGeometry(folha(lon*(.6+R()*.5),.045));k.rotateX(-Math.PI/2+t);k.rotateY(a);k.translate(Math.sin(a)*.02,.085+R()*.05,Math.cos(a)*.02);ps.push(k)}if(n)g.add(me(mergeGeometries(ps),l));g.position.set(x,y,z);g.scale.setScalar(s);return g};
function folha(l,w){const s=new THREE.Shape();s.moveTo(0,0);s.quadraticCurveTo(w,l*.35,0,l);s.quadraticCurveTo(-w,l*.35,0,0);return s}
const jiboia=(x,y,z,ns,len)=>{const ps=[];for(let i=0;i<ns;i++){const a=i/ns*6.28+.3,L=len*(.5+R()*.6);for(let j=0;j<L/.045;j++){const d=j*.045,r=.06+Math.min(d,.05);const k=new THREE.ShapeGeometry(folha(.06,.042));k.rotateX(2.7+R()*.5);k.rotateY(a+(j%2?.9:-.9)+R()*.4);k.translate(Math.sin(a)*r+(R()-.5)*.03,.05-d,Math.cos(a)*r+(R()-.5)*.03);ps.push(k)}}const m=me(mergeGeometries(ps),leaf2);m.position.set(x,y,z);return m};
{const a=nn('prat1',G());a.add(box(.13,.025,1.6,oak,.07,1.13,-.98),garrafa(.075,1.143,-.38,1.05),garrafa(.075,1.143,-.48,.95),garrafa(.075,1.143,-1.2,.9));const q=G(box(.015,.26,.2,oak,0,.13,0),me(new THREE.PlaneGeometry(.17,.23),M('#fff',.7,0,{map:arte(1)}),.0085,.13,0));q.children[1].rotation.y=Math.PI/2;q.position.set(.045,1.143,-1.36);q.rotation.z=.1;a.add(q,vasinho(.075,1.143,-1.55,1,16),jiboia(.09,1.2,-1.68,4,.25),vasinho(.075,1.143,-1.7,.85,10,leaf2));
 const p=G(sph(.028,M('#c79a62',.7),0,.026,0),sph(.017,M('#c79a62',.7),0,.055,.026));p.children[0].scale.set(.9,.85,1.5);p.position.set(.08,1.143,-1.07);a.add(p);
 const b=nn('prat2',G());b.add(box(.13,.025,.6,oak,.07,1.56,-1.42),garrafa(.07,1.573,-1.17,1),garrafa(.07,1.573,-1.26,.8));const r=q.clone();r.children[1].material=M('#fff',.7,0,{map:arte(0)});r.position.set(.045,1.573,-1.42);b.add(r,vasinho(.075,1.573,-1.62,.95,14),jiboia(.09,1.62,-1.66,4,.3))}
{const g=nn('esp',G());g.add(box(.12,.62,.62,oak,.07,1.55,-.76,.01));const r=refl(.52,.52);r.position.set(.134,1.55,-.76);g.add(r);for(const s of[1,-1])g.add(box(.02,.62,.05,oak,.137,1.55,-.76+s*.285,.004),box(.02,.05,.62,oak,.137,1.55+s*.285,-.76,.004))}
const globoM=M('#fff',.3,0,{emissive:'#ffe3b0',emissiveIntensity:0}),spM=M('#fff',.4,0,{emissive:'#ffd08a',emissiveIntensity:0});
{const g=nn('globo',G());g.add(cyl(.07,.07,.035,brass,.62,H-.02,-1.3),cyl(.016,.016,.06,brass,.62,H-.06,-1.3));const s=sph(.095,globoM,.62,H-.175,-1.3);s.castShadow=false;g.add(s)}
{const g=nn('arand',G());g.add(cyl(.05,.05,.02,brass,.015,2.02,-.76).rotateZ(Math.PI/2),cyl(.01,.01,.08,brass,.05,2.02,-.76).rotateZ(Math.PI/2),cyl(.03,.03,.11,brass,.1,2.0,-.76),cyl(.026,.026,.004,spM,.1,1.943,-.76))}
nn('box',boxG(chrome));{const g=nn('chuveiro',chuv(brass,G()));g.add(cyl(.09,.095,.014,brass,.65,2.05,-D+.23),cyl(.025,.025,.03,brass,.65,1.1,-D+.02).rotateX(Math.PI/2),box(.012,.05,.012,brass,.65,1.1,-D+.045))}
const vara=nn('vara',G());vara.add(cyl(.013,.013,W-.03,brass,W/2,2.06,-1.8).rotateZ(Math.PI/2),cyl(.028,.028,.02,brass,.02,2.06,-1.8).rotateZ(Math.PI/2),cyl(.028,.028,.02,brass,W-.02,2.06,-1.8).rotateZ(Math.PI/2));
const cortG=new THREE.PlaneGeometry(1,1.92,110,8),cort=nn('cort',G());const cortMe=me(cortG,curtM,0,1.09,-1.8,false);cort.add(cortMe);cortMe.renderOrder=3;const arg=[];for(let i=0;i<9;i++){const a=me(new THREE.TorusGeometry(.02,.0035,8,20),brass,0,2.055,-1.8);a.rotation.y=Math.PI/2;arg.push(a);cort.add(a)}
const pend=(x,z,y,sam)=>{const g=G();const v=G(cyl(.09,.065,.13,terr,0,0,0),cyl(.095,.095,.025,terr,0,.06,0));for(let i=0;i<4;i++){const a=i*1.571+.4;v.add(tube([[0,H-y,0],[Math.sin(a)*.05,.3,Math.cos(a)*.05],[Math.sin(a)*.1,.06,Math.cos(a)*.1],[Math.sin(a)*.075,-.07,Math.cos(a)*.075],[0,-.12,0]],.004,rope))}v.add(cyl(.006,.012,.16,rope,0,-.2,0));
 if(sam){const ps=[];for(let i=0;i<24;i++){const a=i*2.4,L=.2+R()*.14;for(let j=1;j<13;j++){const f=j/13,rr=L*f,yy=.09+(.3+.12*(i%3))*f-.62*f*f;for(const s of[1,-1]){const k=new THREE.ShapeGeometry(folha(.09*(1.08-f),.03));k.rotateX(-Math.PI/2+.45);k.rotateY(a+s*1.25);k.translate(Math.sin(a)*rr,yy,Math.cos(a)*rr);ps.push(k)}}}v.add(me(mergeGeometries(ps),M('#5cab45',.7,0,{side:2,emissive:'#1d4a18',emissiveIntensity:.5})))}else v.add(jiboia(0,.07,0,9,.5),vasinho(0,.0,0,1.3,12,leaf2));
 v.position.y=y-H;g.add(v);g.position.set(x,H,z);return add(g)};
const pl1=pend(.36,-1.7,1.98,true),pl2=pend(1.08,-1.7,1.9,false);
const esp=add(vasinho(.17,.012,-1.22,1.25,0));{const ps=[];for(let i=0;i<11;i++){const a=i*2.4,k=new THREE.ShapeGeometry(folha(.17+R()*.1,.022));k.rotateX(.18*R());k.rotateY(a);k.translate(Math.sin(a)*.018,.08,Math.cos(a)*.018);ps.push(k)}esp.add(me(mergeGeometries(ps),leaf))}
const tap=add(G(me(new THREE.BoxGeometry(.5,.012,1.0),[0,1,2,3,4,5].map(i=>i===2?M('#fff',1,0,{map:kilim}):M('#a8452c',1)),0,0,0)));{const ps=[];for(let i=0;i<40;i++)for(const s of[1,-1]){const b=new THREE.BoxGeometry(.006,.005,.05);b.translate(-.245+i*.01256,0,s*.52);ps.push(b)}tap.add(me(mergeGeometries(ps),rope))}tap.position.set(.86,.022,-.78);
// ralo
const RX=.75,RZ=-2.4;const ralo=add(G());{ralo.add(box(.15,.006,.15,chrome,0,.01,0,.002),cyl(.056,.056,.004,M('#1b1b1c',.8),0,.0135,0))}ralo.position.set(RX,.0,RZ);
const cesto=add(G());{cesto.add(me(new THREE.TorusGeometry(.055,.006,10,40),brass,0,0,0).rotateX(Math.PI/2),me(new THREE.CylinderGeometry(.052,.04,.05,28,4,true),M('#d3b06a',.3,.9,{wireframe:true}),0,-.025,0));for(let i=-2;i<3;i++)cesto.add(box(.004,.004,.1-Math.abs(i)*.018,brass,i*.02,0,0,0));cesto.add(tube([[-.02,.0,0],[-.015,.03,0],[.015,.03,0],[.02,0,0]],.003,brass))}
const cab=add(G());for(let i=0;i<14;i++){const p=[];let a=i*2.1,r=.012+R()*.03;for(let j=0;j<8;j++){a+=.8+R()*.4;p.push([Math.sin(a)*r+(R()-.5)*.012,.006+R()*.012,Math.cos(a)*r+(R()-.5)*.012])}cab.add(tube(p,.0011,M('#2b1a10',.6),40))}
const lixo=add(G(me(new THREE.CylinderGeometry(.1,.085,.2,40,1,true),M('#1746a0',.4,0,{side:2}),0,.1,0),cyl(.085,.085,.01,blueD,0,.01,0),me(new THREE.TorusGeometry(.1,.006,10,40),brass,0,.2,0).rotateX(Math.PI/2)));lixo.position.set(1.0,.01,-2.3);
const aguaM=new THREE.MeshStandardMaterial({color:'#bfe4f2',transparent:true,opacity:.42,roughness:.05,metalness:.2,depthWrite:false});
const poca=add(cyl(.34,.34,.004,aguaM,RX,.017,RZ,48));const gotas=add(new THREE.InstancedMesh(new THREE.CylinderGeometry(.0016,.0016,.075,5),new THREE.MeshBasicMaterial({color:'#e6f6ff',transparent:true,opacity:.6}),170));gotas.frustumCulled=false;const gd=[...Array(170)].map(()=>[R()*6.28,Math.sqrt(R())*.085,R()]);
const ondas=[0,1,2].map(()=>{const o=me(new THREE.TorusGeometry(1,.012,6,60),new THREE.MeshBasicMaterial({color:'#fff',transparent:true,opacity:.5}),RX,.021,RZ,false);o.rotation.x=Math.PI/2;return add(o)});
// ---------- boneco
const skin=M('#a86f4a',.6),cam1=M('#e2a02a',.85),calca=M('#2c4a73',.85),cabM=M('#241812',.8),sapM=M('#f2eee6',.6);
const cap=(r,l,m,y)=>me(new THREE.CapsuleGeometry(r,l,8,20),m,0,y,0);
function mao(){const g=G(sph(.042,skin,0,0,0));g.children[0].scale.set(.75,1.1,1);for(let i=0;i<4;i++)g.add(rot(me(new THREE.CapsuleGeometry(.011,.04,4,10),skin,0,-.055,-.027+i*.018)));g.add(rot(me(new THREE.CapsuleGeometry(.012,.03,4,10),skin,.02,-.015,.045),.8));return g}
function perna(){const g=G(cap(.068,.34,calca,-.2),cap(.05,.32,skin,-.58));const s=me(new THREE.CapsuleGeometry(.045,.13,8,16),sapM,0,-.83,.045);s.rotation.x=Math.PI/2;g.add(s);return g}
function braco(){const u=G(cap(.05,.17,cam1,-.1)),f=G(cap(.036,.2,skin,-.12)),h=mao();h.position.y=-.29;f.add(h);f.position.y=-.24;u.add(f);u.userData={f,h};return u}
const bon=add(G());const corpo=G(cap(.15,.32,cam1,1.17),cap(.135,.06,calca,.93));corpo.children[0].scale.z=.72;corpo.children[1].scale.z=.8;const cabeca=G(sph(.118,skin,0,0,0),cyl(.045,.05,.1,skin,0,-.13,0),sph(.018,skin,0,-.015,.118),sph(.022,skin,.115,-.01,0),sph(.022,skin,-.115,-.01,0));cabeca.children[0].scale.set(.92,1.1,1);{const h=me(new THREE.SphereGeometry(.127,28,16,0,6.3,0,1.45),cabM,0,.012,-.012);h.scale.set(.95,1.08,1.02);h.rotation.x=-.28;cabeca.add(h);for(const s of[1,-1])cabeca.add(sph(.013,M('#17110d',.2),s*.042,.015,.108),rot(box(.036,.008,.01,cabM,s*.043,.047,.112),0,0,-s*.15));cabeca.add(box(.05,.007,.008,M('#5c2b20',.7),0,-.055,.108,.003))}cabeca.position.y=1.59;
const pL=perna(),pR=perna(),bL=braco(),bR=braco();pL.position.set(.08,.9,0);pR.position.set(-.08,.9,0);bL.position.set(.19,1.36,0);bR.position.set(-.19,1.36,0);bon.add(corpo,cabeca,pL,pR,bL,bR);
const escova=G(box(.012,.17,.012,M('#e4422e',.4),0,0,0),box(.014,.04,.02,white,0,.08,.012));escova.position.set(0,-.03,.05);escova.rotation.x=1.2;bR.userData.f.add(escova);escova.position.y=-.3;
const perS=add(perna()),maoS=add(G(cap(.036,.34,skin,.24),mao()));
// partículas
const po=add(new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1,1),new THREE.MeshStandardMaterial({color:'#d8cbb8',transparent:true,opacity:.33,roughness:1,depthWrite:false}),60));po.frustumCulled=false;const pd=[...Array(60)].map(()=>[R()*W,R(),-R()*D,R(),R()]);
const feixe=add(me(new THREE.CylinderGeometry(.18,.5,1.9,32,1,true),new THREE.MeshBasicMaterial({color:'#ffb74a',transparent:true,opacity:0,side:2,depthWrite:false,blending:THREE.AdditiveBlending}),.45,1.1,-2.25,false));feixe.rotation.z=.55;
// ---------- linha do tempo (palavras reais da voz)
export const C=[0,3.38,6.08,8.84,10.9,14.24,16.25,17.88,19.86,22.32,25.25,28.18,31.82,35.62,39.39,42.14,45.17,47.18,50.03,52.44,54.36,56.28,58.21,60.92,64.29,67.38,68.6];
const FIM=68.6;
const V=(x,y,z)=>new THREE.Vector3(x,y,z);
const cams={top:[V(1.25,6.1,1.75),V(.66,.35,-1.12),37],topC:[V(1.2,3.5,.1),V(.35,1.25,-1.5),36],wide:[V(1.0,1.62,.42),V(.5,.96,-1.75),92]};
const LK=(a,b,k)=>{cam.position.lerpVectors(a[0],b[0],k);const l=a[1].clone().lerp(b[1],k);cam.fov=lerp(a[2],b[2],k);cam.updateProjectionMatrix();cam.lookAt(l)};
const cp=(p,l,f)=>[V(...p),V(...l),f];
function camera(p,k){const w=cams.wide,push=(d,tx)=>cp([w[0].x-(.12*d),w[0].y-.04*d,w[0].z-.24*d],[w[1].x,w[1].y+(tx||0)+.1*d,w[1].z],w[2]-3*d);
 switch(p){
 case 1:return LK(cams.top,cams.topC,ss(cl(k*1.1)));
 case 2:return LK(cams.top,cams.top,0);
 case 3:return LK(push(0),push(.35,.12),k);
 case 4:return LK(cp([.55,1.35,-.35],[1.3,1.25,-1.05],48),cp([.62,1.33,-.45],[1.3,1.25,-1.0],46),k);
 case 5:return LK(cp([1.17,1.6,.1],[.1,1.3,-1.25],84),cp([1.15,1.58,-.05],[.1,1.33,-1.25],80),k);
 case 6:case 7:return LK(cams.top,cp([1.22,5.9,1.65],[.66,.35,-1.12],37),k);
 case 9:return LK(cp([1.0,1.3,.42],[.62,.6,-1.5],74),cp([1.0,1.2,.36],[.62,.55,-1.5],72),k);
 case 16:return LK(cp([1.05,1.5,-.35],[.2,.88,-.93],50),cp([.98,1.42,-.42],[.2,.9,-.93],46),k);
 case 18:return LK(cp([1.2,1.62,.05],[.35,1.22,-1.0],70),cp([1.2,1.58,-.02],[.35,1.25,-1.0],66),k);
 case 20:return LK(cp([1.05,1.25,-.95],[.42,1.4,-2.1],66),cp([1.02,1.3,-1.1],[.42,1.45,-2.1],64),k);
 case 21:return LK(cp([.98,.62,-1.98],[RX,.0,RZ],48),cp([.95,.5,-2.05],[RX,.0,RZ],44),k);
 case 22:return LK(cp([.8,.66,-1.72],[.87,.12,-2.36],52),cp([.8,.66,-1.72],[.87,.14,-2.36],52),k);
 case 23:return LK(cp([1.05,1.4,.32],[.45,1.45,-1.6],88),cp([1.04,1.4,.2],[.45,1.5,-1.6],86),k);
 case 25:return LK(push(0),push(1),ss(k));
 case 26:{const j=ss(cl(k/.8));return LK(push(1),cams.top,j)}
 default:return LK(push(0),push(.3),k)}}
function cai(o,t,t0,h=1.6,d=.55){o.visible=t>=t0;const k=P(t,t0,d);o.position.y=(o.userData.y0??(o.userData.y0=o.position.y))+(1-bounce(k))*h}
function lado(o,t,t0,dx=1.2,d=.5){o.visible=t>=t0;const k=P(t,t0,d);o.position.x=(o.userData.x0??(o.userData.x0=o.position.x))+(1-back(k))*dx}
const TD=16.35;
export function estado(t){
 const p=C.findIndex((c,i)=>t>=c&&t<(C[i+1]??1e9))+1,a=C[p-1],k=cl((t-a)/((C[p]??FIM)-a));
 const topv=[1,2,6,7].includes(p)||(p===26&&k>.32),fimAntes=p===26&&k>.45;
 camera(p,k);ceil.visible=!topv;front.visible=topv;caps.visible=topv;
 const antes=t<18||fimAntes,dem=t>=TD&&!fimAntes?t-TD:-1;
 // antigos
 const vs=['pia','espelho','vaso','caixa','cano','misc','chuveiro','box','bulbo'];
 vs.forEach((n,i)=>{const o=A[n];const b=o.userData.p||(o.userData.p=o.position.clone());o.position.copy(b);o.scale.setScalar(1);o.rotation.set(n==='espelho'?.03:0,0,0);o.visible=antes;
  if(dem>=0){const d=P(dem,.12*i,.5);o.position.y=b.y+d*d*2.2;o.scale.setScalar(Math.max(1-d,.001));o.visible=d<1&&t<C[7]}});
 A.bulbo.visible=(!topv&&t<C[5]);
 if(p===1){const s=.5+.5*Math.sin(t*3);tq.rotation.x=Math.sin(t*46)*.035*s;tq.rotation.z=-.05*s+Math.sin(t*39)*.02;tq.position.x=.012}
 if(p===3){const s=t-a;bulb.rotation.z=Math.sin(s*5)*.32*Math.exp(-s*.35);bulb.rotation.x=Math.cos(s*4)*.1}
 const liga=p===3?(t<6.4?0:(t<6.62?(Math.floor(t*22)%2?.9:.15):1)):1;
 bulbM.emissiveIntensity=3.2*liga;
 old.forEach((T,ti)=>{T.g.visible=antes||dem>=0&&t<C[7];if(T.g.visible){if(dem>=0)T.up(c=>{const d=Math.max(0,dem-.15-c.r*.55-(ti===3?.25:0));if(!d)return{s:1};return ti===3?{s:1-cl(d/.35),o:d*1.2,rx:d*4}:{s:1-cl((d-.25)/.45),o:d*.35,d:4*d*d,rx:d*5*(c.r2-.3),ry:d*3*(c.r3-.5)}});else if(T.st!==1)T.up();T.st=dem>=0?2:1}});
 grOld.visible=antes&&dem<.3;
 shellM.color.set('#fff');
 // piadas
 bigM.visible=p===5;if(p===5){const d=P(t,11.2,.55);bigM.position.set(.17+(1-back(d))*1.1,1.5,-1.1);A.espelho.visible=t<11.2;A.pia.children.slice(13).forEach(o=>o.visible=true)}
 tub.visible=t>=14.3&&t<17.6;if(tub.visible){const d=P(t,14.3,.5),u=P(t,TD,.5);tub.position.set(.66,.03+(1-bounce(d))*3+u*u*2.5,-.45);tub.scale.setScalar(Math.max(1-u,.001));tub.rotation.set(0,1.12+Math.sin(t*30)*.03*(t>15&&t<16?1:0),.0)}
 pano.visible=p===4;if(p===4){const s=Math.sin((t-a)*9);pano.position.set(W-.03,1.24+Math.cos((t-a)*4.5)*.05,-1.02+s*.16)}
 maoS.visible=p===4||p===22;if(p===4){maoS.position.copy(pano.position);maoS.position.x-=.05;maoS.rotation.set(-1.95,0,.45)}
 // obra
 const o8=t>=C[7]&&t<29.7;tij.visible=o8;mas.visible=o8;canoN.visible=p===8;
 if(o8){canoN.position.x=lerp(.35,-.02,ss(P(t,17.95,.65)));tij.children.forEach(b=>{const t0=18.55+b.userData.k*.022,d=P(t,t0,.22);b.visible=d>0;b.position.x=-.018+(1-back(d))*.7});const m=ss(P(t,19.3,.42));mas.scale.y=Math.max(m,.001);mas.position.y=.01+.54*m;mas.visible=m>0}
 polido.visible=p===9||p===10&&false;perS.visible=false;if(false){const s=t-20.6,sl=s<0?0:Math.min(s,1.3);const w=s<0?ss(P(t,a,.6)):1;perS.position.set(.62+Math.sin(sl*6)*.03,.89+(1-w)*.25+(s>0?Math.min(s*.06,.05):0),-.95-sl*.42+(1-w)*.25);perS.rotation.set(s>0?-.12-sl*.42:0,Math.PI-.35,s>0?Math.sin(s*14)*.06:0)}
 const fw=t>=22.35&&!fimAntes;nf.g.visible=ngf.g.visible=fw;if(fw){const an=t<26;if(an||nf.st!==1){const f=c=>{const d=P(t,22.45+c.v*.5+c.r*.12,.32);return{s:d>0?back(d):0,o:(1-eo(d))*.5}};nf.up(f);ngf.up(c=>({s:t>22.5+c.v*.5+.3?1:0}));nf.st=an?0:1}}
 falso.visible=p===11;if(p===11){const i=back(P(t,25.7,.5)),s=P(t,27.05,.55);falso.position.set(.035+(1-i)*1.2+s*s*1.6,1.15+s*.5-s*s*1.2,-1.05+s*.3);falso.rotation.set(s*1.2,0,-s*2.6)}
 const wv=t>=28.2&&!fimAntes;nw.forEach((T,i)=>{T.g.visible=grN[i].g.visible=wv;if(!wv)return;const an=t<32;if(an||T.st!==1){const dl=c=>28.3+(i===2?1.9+c.v*.18:(c.u*.62+Math.abs(c.v-1.1)*.22))+c.r*.08;T.up(c=>{const d=P(t,dl(c),.3);return{s:d>0?back(d):0,o:(1-eo(d))*.35,ry:(1-d)*1.4}});grN[i].up(c=>({s:t>dl(c)+.16?1:0}));T.st=an?0:1}});
 // novos
 const nv=t>=31&&!fimAntes;Object.values(N).forEach(o=>o.visible=false);pl1.visible=pl2.visible=esp.visible=tap.visible=ralo.visible=cesto.visible=cab.visible=lixo.visible=poca.visible=gotas.visible=rolo.visible=false;ondas.forEach(o=>o.visible=false);
 if(nv){cai(N.vaso,t,32.36);cai(N.tanque,t,33.41,1.2,.5);
  const f=ss(P(t,37.2,1.35));if(f>0){N.faixa.visible=true;const L=1.86*f,m=faixa.children[0];m.scale.z=L;m.position.set(.0095,1.52,-L/2-.01)}rolo.visible=p===14&&t>36.9;if(rolo.visible)rolo.position.set(.055+(1-P(t,36.9,.3))*.5+P(t,38.7,.4)*.8,1.5+Math.sin(t*16)*.27,-1.86*f-.02);
  lado(N.gab,t,39.45,1.4,.6);const ab=ss(P(t,40.75,.45))*(1-ss(P(t,41.55,.4)));portas.forEach(d=>d.rotation.y=-d.userData.s*ab*1.5*-1);
  cai(N.cuba,t,42.98,.9,.5);cai(N.torn,t,43.7,.7,.4);lado(N.prat1,t,45.25,.9,.4);lado(N.prat2,t,45.62,.9,.4);lado(N.esp,t,46.2,.9,.45);
  const s19=t>=C[18];N.box.visible=N.chuveiro.visible=N.vara.visible=s19;if(p===22)N.box.visible=false;
  if(s19){N.cort.visible=p!==22;const c=back(P(t,50.35,1.0)),w=lerp(.16,.62,c),x0=.05,ps=cortG.attributes.position,am=lerp(.05,.026,c),sway=Math.sin(t*1.7)*.006;for(let i=0;i<ps.count;i++){const u=(i%111)/110,v=1-Math.floor(i/111)/8;ps.setX(i,x0+u*w);ps.setZ(i,Math.sin(u*62)*am*(.55+.45*(1-v))+sway*(1-v)*6*u)}ps.needsUpdate=true;cortG.computeVertexNormals();arg.forEach((r,i)=>r.position.x=x0+.02+i/8*(w-.04))}
  ralo.visible=true;cesto.visible=true;cesto.position.set(RX,.018,RZ);cesto.rotation.set(0,0,0);cab.visible=p===21||p===22;cab.position.set(RX,.02,RZ);cab.scale.setScalar(1);
  if(p===20||p===21){gotas.visible=true;const fx=p===20?.65:RX,fz=p===20?-D+.23:RZ-.05;gd.forEach(([an,r,ph],i)=>{const y=2.02-((t*3.6+ph*2)%2);m4.makeTranslation(fx+Math.sin(an)*r*(1+(2-y)*.35),y,fz+Math.cos(an)*r*(1+(2-y)*.35));gotas.setMatrixAt(i,m4)});gotas.instanceMatrix.needsUpdate=true}
  if(p===21){poca.visible=true;poca.scale.setScalar(1);ondas.forEach((o,i)=>{const h=(t*1.1+i/3)%1;o.visible=true;const r=.3*(1-h)+.05;o.scale.set(r,r,.3);o.material.opacity=.4*h});cab.rotation.y=t*2;cab.scale.setScalar(.5+.5*eo(P(t,54.9,.8)))}
  if(p===22){lixo.visible=true;const up=ss(P(t,56.4,.45)),mv=ss(P(t,56.85,.35)),ti=ss(P(t,57.1,.18)),bt=Math.abs(Math.sin(P(t,57.17,.42)*Math.PI*2))*.03,ba=P(t,57.75,.4);const x=lerp(RX,lixo.position.x,mv),y=.018+up*.27-bt,z=lerp(RZ,lixo.position.z,mv);cesto.position.set(x,y,z);cesto.rotation.z=-ti*2.3;maoS.position.set(x-.02,y+.115+ti*.02,z+.0);maoS.rotation.set(.35,-.5,.35);if(t<56.4)maoS.position.y+=(56.4-t)*1.5;const q=P(t,57.25,.3);cab.position.set(x,y-(q>0?.03+q*.25:-.002),z);cab.visible=q<1;if(ba>0)maoS.position.y+=0}
  // plantas e tapete
  const g=t>=59.1;N.globo.visible=g;if(g){const o=N.globo;o.position.y=(1-back(P(t,59.1,.35)))*.5}A.bulbo.visible=!topv&&!g;N.arand.visible=t>=60.3;N.arand.position.x=(1-back(P(t,60.3,.35)))*.6;
  [[pl1,61.05],[pl2,61.35]].forEach(([o,t0],i)=>{o.visible=t>=t0;const s=t-t0;o.scale.y=1;o.position.y=H+(1-back(P(t,t0,.6)))*1.1;o.rotation.z=Math.sin(s*4+i)*.09*Math.exp(-s*.8)+Math.sin(t*1.3+i)*.008});
  cai(esp,t,61.75,1.4,.45);esp.position.x=.56;esp.position.z=-1.27;tap.visible=t>=62.3;const tt=eo(P(t,62.3,.55));tap.scale.set(1,1,Math.max(tt,.01));tap.position.z=-.28-.5*tt;
 }else if(fimAntes)A.bulbo.visible=false;
 if(t>=C[7]&&t<31)A.bulbo.visible=true;
 // boneco
 bon.visible=p===2||p===18||p===9;pL.rotation.set(0,0,0);pR.rotation.set(0,0,0);escova.visible=p===18;if(p===2){const s=ss(P(t,3.5,.5))+Math.sin(t*9)*.03;bon.position.set(.72,.02,-.78);bon.rotation.set(0,0,0);bon.scale.setScalar(.93);bL.rotation.set(0,0,s*1.75);bR.rotation.set(0,0,-s*1.75);bL.userData.f.rotation.set(0,0,-.0+.5*s);bR.userData.f.rotation.set(0,0,-.5*s);cabeca.rotation.set(-.55,Math.sin(t*4)*.5,0);cabeca.position.y=1.59}
 if(p===9){const w=P(t,C[8],.65),s=t-20.62,q=cl(s/.25),f=ss(P(t,21.5,.42)),m=Math.sin(t*19);bon.scale.setScalar(.93);bon.position.set(.66,.02+f*.1,-2.0+w*.55);bon.rotation.set(-q*.16*(1+m*.5)-f*1.25,0,q*m*.09);bL.rotation.set(-t*15*q,0,.5*q);bR.rotation.set(-t*15*q+2.6,0,-.5*q);bL.userData.f.rotation.set(-.3,0,0);bR.userData.f.rotation.set(-.3,0,0);if(!q){bL.rotation.x=Math.sin(w*9)*.4;bR.rotation.x=-Math.sin(w*9)*.4}pL.rotation.x=q?-Math.sin(t*24)*.5*(1-f)-f*.5:Math.sin(w*9)*-.4;pR.rotation.x=q?Math.sin(t*24)*.5*(1-f)-f*.25:Math.sin(w*9)*.4;cabeca.rotation.set(q*.1,0,0);cabeca.position.y=1.59}
 if(p===18){const s=Math.sin(t*26);bon.scale.setScalar(.93);bon.position.set(.8,.015,-.92);bon.rotation.set(0,-Math.PI/2+.35,0);bL.rotation.set(-.55,0,.12);bL.userData.f.rotation.set(-.7,0,0);bR.rotation.set(-.72,0,-.1);bR.userData.f.rotation.set(-2.12,0,.6+s*.07);cabeca.rotation.set(.12,.12+s*.03,s*.02)}
 // luz
 const quente=t>=59.1&&!fimAntes?P(t,59.1,.4):0,ent=p===20?1:0;
 lamp.intensity=topv?0:(p===3?liga*2.6:t<C[7]?1.5:t<59.1?1.1:1.1+quente*1.3);lamp.color.set(t<C[7]?'#f3f1e4':'#ffdca6');globoM.emissiveIntensity=quente*1.25;const ar=t>=60.35&&!fimAntes?P(t,60.4,.3):0;scon.intensity=ar*1.1;spM.emissiveIntensity=ar*3;
 sun.intensity=topv?2.6:p===3?.35+liga*.55:ent?.35:p===5||p===4?1.3:1.75;hemi.intensity=topv?.7:p===3?.25+.35*liga:ent?.35:.75;scene.environmentIntensity=topv?.42:p===3?.16+.2*liga:ent?.2:.45;
 winL.color.set(ent?'#ff9a3a':'#dcecff');winL.intensity=ent?4.5:t>=28?1:.6;sky.emissive.set(ent?'#ffb055':'#a9d4ff');curtM.emissiveIntensity=ent?.7:.2;feixe.visible=ent>0;feixe.material.opacity=.16*ss(P(t,52.5,.8));
 ren.toneMappingExposure=topv?.86:1.06;
 // pó
 const pp=dem>=0&&t<18.6?dem:(t>=14.75&&t<15.4?-1:-2);po.visible=pp>=0;if(pp>=0){pd.forEach(([x,y,z,r,v],i)=>{const s=Math.max(.0001,(.05+r*.12)*Math.sin(cl((pp-v*.5)/1.5)*Math.PI));m4.makeScale(s,s,s);m4.setPosition(x,y*.9+pp*.35,z);po.setMatrixAt(i,m4)});po.instanceMatrix.needsUpdate=true}
 return p}
// ---------- overlay 2D
const cv=document.createElement('canvas');cv.width=OW;cv.height=OH;document.body.append(cv);const g2=cv.getContext('2d');
const pj=(x,y,z)=>{const v=V(x,y,z).project(cam);return[(v.x+1)/2*OW,(1-v.y)/2*OH]};
function seta(a,b,k,txt,ox,oy){const[x0,y0]=a,x1=lerp(x0,b[0],k),y1=lerp(y0,b[1],k),an=Math.atan2(b[1]-y0,b[0]-x0);g2.lineCap='round';for(const[c,w]of[['#000',22],['#ffd400',12]]){g2.strokeStyle=c;g2.lineWidth=w;g2.beginPath();g2.moveTo(x0,y0);g2.lineTo(x1,y1);for(const[x,y,s]of[[x0,y0,1],[x1,y1,-1]])for(const d of[.55,-.55]){g2.moveTo(x,y);g2.lineTo(x+s*Math.cos(an+d)*38,y+s*Math.sin(an+d)*38)}g2.stroke()}
 if(k>.4){g2.save();g2.globalAlpha=cl((k-.4)*4);g2.font='92px Anton';g2.textAlign='center';g2.textBaseline='middle';const x=(x0+b[0])/2+ox,y=(y0+b[1])/2+oy;g2.lineWidth=12;g2.strokeStyle='#0a1e4a';g2.strokeText(txt,x,y);g2.shadowColor='#2a8cff';g2.shadowBlur=38;g2.fillStyle='#fff';g2.fillText(txt,x,y);g2.fillText(txt,x,y);g2.restore()}}
let words=[];
export function quadro(t){estado(t);comp.render(0);const p=C.findIndex((c,i)=>t>=c&&t<(C[i+1]??1e9))+1,a=C[p-1];
 g2.imageSmoothingQuality='high';g2.filter='contrast(1.1) saturate(1.14)';g2.drawImage(ren.domElement,0,0,OW,OH);
 // giro com desfoque só nas mudanças de fase
 let b=0;for(const c of[C[5],C[22]])if(t>=c&&t<c+.2)b=1-(t-c)/.2;if(p===26&&t<C[25]+.95)b=Math.sin(cl((t-C[25])/.95)*Math.PI)*.8;
 if(b>.02){const n=7;for(let i=1;i<=n;i++){g2.globalAlpha=1/(i+1);const s=1+b*.035*i;g2.drawImage(ren.domElement,-(s-1)*OW/2+(p===26?0:b*24*i),-(s-1)*OH/2,OW*s,OH*s)}g2.globalAlpha=1}g2.filter='none';
 const v=g2.createRadialGradient(OW/2,OH*.47,OH*.33,OW/2,OH*.5,OH*.68);v.addColorStop(0,'rgba(30,15,5,0)');v.addColorStop(1,'rgba(30,15,5,.26)');g2.fillStyle=v;g2.fillRect(0,0,OW,OH);
 if(p===2){seta(pj(0,2.4,.12),pj(W,2.4,.12),eo(P(t,3.45,.5)),'≈ 1,30 m',0,100);seta(pj(W+.18,2.4,0),pj(W+.18,2.4,-D),eo(P(t,4.1,.5)),'≈ 2,80 m',-150,-40)}
 let w=null;for(let i=0;i<words.length;i++){const n=words[i+1]?.[1]??words[i][2]+.3;if(t>=words[i][1]-.03&&t<Math.min(n-.03,words[i][2]+.35)){w=words[i];break}}
 if(w){const s=w[0].toUpperCase().replace(/[.,:;]/g,'');const z=1+.16*(1-eo(P(t,w[1]-.03,.13)));g2.save();g2.translate(OW/2,OH*.715);g2.scale(z,z);let f=150;g2.font=f+'px Anton';const l=g2.measureText(s).width;if(l>900){f=f*900/l;g2.font=f+'px Anton'}g2.textAlign='center';g2.textBaseline='middle';g2.lineJoin='round';g2.shadowColor='rgba(0,0,0,.5)';g2.shadowBlur=18;g2.shadowOffsetY=8;g2.strokeStyle='#000';g2.lineWidth=f*.17;g2.strokeText(s,0,0);g2.shadowColor='transparent';g2.fillStyle='#ffd900';g2.fillText(s,0,0);g2.restore()}
 return cv}
window.init=async(ws,scale)=>{words=ws;ren.setSize(OW*scale,OH*scale,false);const rt=new THREE.WebGLRenderTarget(OW*scale,OH*scale,{type:THREE.HalfFloatType,samples:4});comp=new EffectComposer(ren,rt);comp.setPixelRatio(1);comp.setSize(OW*scale,OH*scale);ao=new N8AOPass(scene,cam,OW*scale,OH*scale);Object.assign(ao.configuration,{aoRadius:.28,distanceFalloff:.6,intensity:3.2,halfRes:true,gammaCorrection:false,aoSamples:12,denoiseSamples:6,denoiseRadius:10,color:new THREE.Color('#2a1408')});comp.addPass(ao);comp.addPass(new OutputPass());await document.fonts.load('90px Anton','ÇÃ≈');for(const t of[1,20,33,70])0;};
window.fr=(t,q=.93)=>quadro(t).toDataURL('image/jpeg',q);window.err=()=>ren.info.render;
