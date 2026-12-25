import * as T from 'three';
export const mat=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.65,...o});
const V=(x,y,z)=>new T.Vector3(x,y,z);
export function mk(g,m,p,x=0,y=0,z=0,s){const o=new T.Mesh(g,m);o.position.set(x,y,z);if(s)o.scale.set(...s);o.castShadow=o.receiveShadow=true;p.add(o);return o}
const UP=V(0,1,0);
function osso(o,a,b){const d=b.clone().sub(a);o.position.copy(a).addScaledVector(d,.5);o.scale.y=d.length();o.quaternion.setFromUnitVectors(UP,d.normalize())}
const mk0=mk;
// camisa:'estrela' = camiseta vermelha com estrela branca no peito (do episódio 21 em diante); sem nada = camisa xadrez azul (1 a 20)
export function anselmo({camisa}={}){
 const est=camisa==='estrela',VM=0xd3141c;
 const g=new T.Group(),G=g,P=mat(0x84502f,{roughness:.62}),cam=est?mat(VM,{roughness:.85}):mat(0xffffff,{map:xadrez()}),calca=mat(0xb08d57),bran=mat(0xf1eee6,{roughness:.9}),cinza=mat(0xc9c6bf,{roughness:.95}),br=mat(0xffffff,{roughness:.3}),pr=mat(0x1c0f0b,{roughness:.2}),bone=mat(0xd9481f,{roughness:.8}),blusa=cam;
 const pernas=[-1,1].map(s=>{const g=new T.Group();g.position.y=.76;G.add(g);const mk=(a,b,c,x,y,z,e)=>mk0(a,b,c,x,y-.76,z,e);mk(new T.CylinderGeometry(.098,.092,.66,24),calca,g,s*.105,.43,0);mk(new T.CylinderGeometry(.1,.1,.05,24),mat(0x957543),g,s*.105,.12,0);
  mk(new T.SphereGeometry(.075,20,14),P,g,s*.11,.055,.05,[.85,.5,1.6]);mk(new T.CapsuleGeometry(.075,.1,6,20),mat(0x1f6fb5),g,s*.11,.016,.055,[1,1,.2]).rotation.x=Math.PI/2;
  for(const q of[-1,1])mk(new T.CapsuleGeometry(.009,.07,4,8),mat(0xffc93c),g,s*.11+q*.034,.09,.085).rotation.set(.9,0,q*.55);return g});
 const tr=new T.Group();g.add(tr);
 mk(new T.LatheGeometry([[0,0],[.19,0],[.225,.05],[.25,.14],[.245,.24],[.222,.36],[.205,.46],[.15,.545],[.07,.57],[0,.57]].map(p=>new T.Vector2(...p)),48),cam,tr,0,.75,0,[1,1,.92]);
 mk(new T.CylinderGeometry(.212,.2,.05,40),mat(0x4a2a18),tr,0,.755,0,[1,1,.92]);mk(new T.BoxGeometry(.06,.045,.02),mat(0xffc648,{metalness:.6,roughness:.3}),tr,0,.755,.19);
 if(!est)for(let i=0;i<4;i++){const y=[.86,.97,1.08,1.18][i],zz=[.228,.226,.203,.186][i];mk(new T.SphereGeometry(.012,10,8),bran,tr,0,y,zz,[1,1,.5])}
 if(est){mk(estrela(),mat(0xffffff,{roughness:.7,side:2,emissive:0xffffff,emissiveIntensity:.12}),tr,0,.75,0).castShadow=false;mk(new T.TorusGeometry(.082,.016,10,32),mat(0xa80f16,{roughness:.85}),tr,0,1.318,.002).rotation.x=Math.PI/2}else mk(new T.BoxGeometry(.1,.09,.012),mat(0x24588f),tr,.105,1.12,.176).rotation.set(-.14,.5,0);
 mk(new T.CylinderGeometry(.062,.072,.13,20),P,tr,0,1.34,0);if(!est)for(const s of[-1,1]){const c=mk(new T.BoxGeometry(.1,.018,.075),mat(0x24588f),tr,s*.055,1.315,.075);c.rotation.set(.75,0,-s*.5)}
 const h=new T.Group();h.position.set(0,1.38,.02);tr.add(h);
 mk(new T.SphereGeometry(.2,40,30),P,h,0,.17,0,[1,1.1,.95]);mk(new T.SphereGeometry(.12,24,18),P,h,0,.055,.06,[1.1,.75,.95]);
 const cg=new T.IcosahedronGeometry(.027,1),cab=[];for(let j=0;j<6;j++)for(let i=0;i<34;i++){const a=1.32+i/33*(2*Math.PI-2.64),y=.09+j*.032;if(j<2&&(a<1.85||a>4.43))continue;const rr=.2*Math.sqrt(Math.max(.2,1-((y-.17)/.22)**2))+.006;cab.push(new T.Matrix4().makeTranslation(Math.sin(a+(j%2)*.05)*rr,y,Math.cos(a+(j%2)*.05)*rr*.95))}
 {const im=new T.InstancedMesh(cg,cinza,cab.length);cab.forEach((m,i)=>im.setMatrixAt(i,m));im.castShadow=true;h.add(im)}
 // boné com o distintivo da antena
 mk(new T.SphereGeometry(.214,44,22,0,Math.PI*2,0,Math.PI/2),bone,h,0,.258,-.004,[1,.76,1.03]);mk(new T.CylinderGeometry(.215,.215,.018,44),mat(0xb93a15),h,0,.262,-.004);mk(new T.SphereGeometry(.017,14,10),mat(0xb93a15),h,0,.421,-.004,[1,.6,1]);
 const ab=mk(new T.CylinderGeometry(.165,.165,.014,44,1,false,-Math.PI/2,Math.PI),mat(0xb93a15),h,0,.262,.14,[1.08,1,1.2]);ab.rotation.x=.06;
 const di=mk(new T.CircleGeometry(.056,36),mat(0xffffff,{map:antena(),roughness:.8}),h,0,.337,.193);di.rotation.x=-.6;di.castShadow=false;
 // lápis na orelha
 const lp=new T.Group();lp.position.set(.212,.215,.03);lp.rotation.set(1.35,0,-.12);h.add(lp);mk(new T.CylinderGeometry(.009,.009,.17,6),mat(0xffc93c),lp);mk(new T.ConeGeometry(.009,.025,6),mat(0xf0d2a4),lp,0,.097,0);mk(new T.CylinderGeometry(.0095,.0095,.02,8),mat(0xe58a8a),lp,0,-.09,0);
 const olhos=[],sob=[];
 for(const s of[-1,1]){const e=new T.Group();e.position.set(s*.075,.18,.167);e.rotation.y=s*.3;h.add(e);
  mk(new T.SphereGeometry(.037,20,16),br,e,0,0,0,[1.05,.85,.42]);const p=mk(new T.SphereGeometry(.0215,16,14),mat(0x2c160c,{roughness:.2}),e,0,0,.0105,[1,1.05,.4]);mk(new T.SphereGeometry(.006,8,8),mat(0xffffff,{emissive:0xffffff}),p,.007,.009,.02);
  mk(new T.SphereGeometry(.0405,24,12,0,Math.PI*2,0,Math.PI*.37),P,e,0,-.001,0,[1.08,.88,.62]);const bo=mk(new T.TorusGeometry(.036,.006,8,20,Math.PI*.6),P,e,0,-.003,.006,[1,.95,1]);bo.rotation.z=Math.PI*1.2;
  olhos.push({e,p});const b=new T.Group();b.position.set(s*.076,.228,.184);h.add(b);for(let i=0;i<5;i++)mk(new T.SphereGeometry(.0165,12,10),bran,b,(i-2)*.017,.004*Math.cos(i*2),0,[1,.85-.08*Math.abs(i-2),.8]);sob.push(b);
  mk(new T.SphereGeometry(.043,14,12),P,h,s*.202,.15,0,[.5,1.05,.8]);
  // bigode
  const bi=new T.Group();bi.position.set(s*.008,.1,.19);bi.rotation.set(0,s*.35,-s*.3);h.add(bi);for(let i=0;i<5;i++)mk(new T.SphereGeometry(.029-.0036*i,16,12),bran,bi,s*(.012+i*.0185),-.002*i*i*.5,0,[1,.95,.75])}
 mk(new T.SphereGeometry(.028,18,14),P,h,0,.137,.196,[1.3,.88,.85]);mk(new T.CapsuleGeometry(.011,.05,6,12),P,h,0,.172,.184).rotation.x=-.12;
 const bc=mk(new T.CapsuleGeometry(.007,.035,6,12),mat(0x5b2b20),h,0,.052,.183);bc.rotation.z=Math.PI/2;
 // braços por cinemática inversa
 const arms=[-1,1].map(s=>{const o={s,u:mk(new T.CylinderGeometry(.068,.062,1,20),mat(est?VM:0x2f6fae,est?{roughness:.85}:{}),g),l:mk(new T.CylinderGeometry(.035,.043,1,16),P,g),c:mk(new T.SphereGeometry(.047,16,12),P,g),o:mk(new T.SphereGeometry(.068,16,12),mat(est?VM:0x2f6fae,est?{roughness:.85}:{}),g),m:new T.Group()};
  g.add(o.m);mk(new T.SphereGeometry(.05,16,12),P,o.m,0,.03,0,[.95,1.05,.55]);
  o.d=[];for(let i=0;i<4;i++)o.d[i]=mk(new T.CapsuleGeometry(.0125,.05,4,8),P,o.m,-.034+i*.0225,.1-.006*Math.abs(i-1.5),0);
  const pl=mk(new T.CapsuleGeometry(.0135,.04,4,8),P,o.m,-s*.055,.045,.01);pl.rotation.z=s*.7;;return o});
 const maos=(E,D,rE=0,rD=0)=>arms.forEach((o,i)=>{const t=(i?D:E).clone(),a=V(o.s*.2,1.215,0).applyAxisAngle(V(0,0,1),0);const d=t.clone().sub(a);let L=d.length();const m=.27;if(L>2*m*.995){d.setLength(2*m*.995);t.copy(a).add(d);L=d.length()}
  const n=d.clone().normalize(),pole=V(o.s*.75,-.8,-.25);pole.addScaledVector(n,-pole.dot(n)).normalize();const el=a.clone().addScaledVector(d,.5).addScaledVector(pole,Math.sqrt(Math.max(0,m*m-L*L/4)));
  osso(o.u,a,el);osso(o.l,el,t);o.c.position.copy(el);o.o.position.copy(a);o.m.position.copy(t);
  const dir=t.clone().sub(el).normalize().lerp(V(0,1,0),i?rD:rE).normalize();o.m.quaternion.setFromUnitVectors(UP,dir)});
 const aponta=(i,k)=>{const o=arms[i];o.d.forEach((f,j)=>{const idx=i?0:3;const m=j===idx?1+.15*k:1-.62*k;f.scale.y=m;f.position.y=.1-.034*(1-m);f.position.z=j===idx?0:.02*k})};
 return {g,pernas,tr,h,maos,V,aponta,expr(br,pisca,ox=0,oy=0){sob.forEach((b,i)=>{const s=i?1:-1;b.rotation.z=s*(.08+.36*br);b.position.y=.236-.012*br});olhos.forEach(({e,p})=>{e.scale.y=pisca?.14:1;p.position.x=ox;p.position.y=oy-.004})}}
}
// estrela de cinco pontas colada na curva do peito
function estrela(R=.092,yc=.385){const perfil=[[.14,.25],[.24,.245],[.36,.222],[.46,.205],[.545,.15]],raio=y=>{for(let i=1;i<perfil.length;i++)if(y<=perfil[i][0]){const[a,b]=perfil[i-1],[c,d]=perfil[i];return b+(d-b)*(y-a)/(c-a)}return .15},p=[],N=8,v=(x,y)=>{const r=raio(yc+y);p.push(x,yc+y,.92*Math.sqrt(r*r-x*x)+.005)};
 const c=i=>{const a=Math.PI/2+i*Math.PI/5,r=i%2?R*.42:R;return[Math.cos(a)*r,Math.sin(a)*r]};for(let i=0;i<10;i++){const A=c(i),B=c(i+1),q=(a,b)=>v(A[0]*a/N+B[0]*b/N,A[1]*a/N+B[1]*b/N);for(let a=0;a<N;a++)for(let b=0;a+b<N;b++){q(a,b);q(a+1,b);q(a,b+1);if(a+b<N-1){q(a+1,b);q(a+1,b+1);q(a,b+1)}}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.computeVertexNormals();return g}
function cv(f){const c=document.createElement('canvas');c.width=c.height=256;f(c.getContext('2d'));const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
function xadrez(){const t=cv(x=>{x.fillStyle='#3f86c6';x.fillRect(0,0,256,256);x.fillStyle='#1f4f8599';x.fillRect(0,0,110,256);x.fillRect(0,0,256,110);x.fillStyle='#ffffffb0';x.fillRect(176,0,12,256);x.fillRect(0,176,256,12)});t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(12,5);return t}
function antena(){return cv(x=>{x.fillStyle='#fff6e0';x.fillRect(0,0,256,256);x.strokeStyle='#1f4f85';x.lineWidth=14;x.beginPath();x.arc(128,128,118,0,7);x.stroke();x.lineCap='round';x.lineWidth=15;x.beginPath();x.moveTo(128,96);x.lineTo(92,204);x.moveTo(128,96);x.lineTo(164,204);x.moveTo(106,162);x.lineTo(150,162);x.stroke();x.fillStyle='#d9481f';x.beginPath();x.arc(128,88,17,0,7);x.fill();x.strokeStyle='#d9481f';x.lineWidth=13;for(const q of[42,70]){x.beginPath();x.arc(128,88,q,-.65,.65);x.stroke();x.beginPath();x.arc(128,88,q,Math.PI-.65,Math.PI+.65);x.stroke()}})}
