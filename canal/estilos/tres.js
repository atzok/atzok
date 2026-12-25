// Versão 3D da mesma cena (three.js): 'blocos' = brinquedo de plástico, 'massinha' = stop motion.
import * as T from '/three.js';
let R,cache={};
const n3=(x,y,z)=>Math.sin(x*3.1+1.3*Math.sin(y*2.3))*Math.sin(y*2.7+1.1*Math.sin(z*3.3))*Math.sin(z*2.9+1.7*Math.sin(x*2.1));
function caixa(w,h,d,r,ruido=0,seed=0){r=Math.min(r,w/2-.001,h/2-.001,d/2-.001);const g=new T.BoxGeometry(w,h,d,14,14,14),p=g.attributes.position,v=new T.Vector3(),q=new T.Vector3();
 for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);
  // concentra vértices nas bordas para o arredondado sair liso
  for(const[k,L]of[['x',w],['y',h],['z',d]]){const u=v[k]/(L/2),s=Math.sign(u),a=Math.abs(u),m=1-r/(L/2);v[k]=s*(a<.43?a/.43*m:m+(a-.43)/.57*(1-m))*L/2}
  q.set(T.MathUtils.clamp(v.x,-w/2+r,w/2-r),T.MathUtils.clamp(v.y,-h/2+r,h/2-r),T.MathUtils.clamp(v.z,-d/2+r,d/2-r));v.sub(q);if(v.lengthSq()>0)v.normalize().multiplyScalar(r);
  v.add(q);const n=ruido*(n3(v.x*1.6+seed,v.y*1.6,v.z*1.6+seed)+.5*n3(v.x*4+seed,v.y*4,v.z*4));v.multiplyScalar(1+n/Math.max(w,h,d));p.setXYZ(i,v.x,v.y,v.z)}
 g.computeVertexNormals();
 // costura as normais das arestas (vértices duplicados)
 const nn=g.attributes.normal,mapa={};for(let i=0;i<p.count;i++){const k=[p.getX(i),p.getY(i),p.getZ(i)].map(a=>a.toFixed(3)).join();(mapa[k]??=[]).push(i)}
 for(const l of Object.values(mapa))if(l.length>1){v.set(0,0,0);l.forEach(i=>v.add(q.fromBufferAttribute(nn,i)));v.normalize();l.forEach(i=>nn.setXYZ(i,v.x,v.y,v.z))}
 return g}
function texturaDedo(){const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');x.fillStyle='#808080';x.fillRect(0,0,256,256);
 for(let i=0;i<9;i++){const X=rnd(i)*256,Y=rnd(i+20)*256;for(let r=4;r<34;r+=4){x.strokeStyle=r%8?'#8b8b8b':'#6d6d6d';x.lineWidth=2;x.beginPath();x.ellipse(X,Y,r,r*1.4,rnd(i+50)*3,0,6.3);x.stroke()}}
 for(let i=0;i<900;i++){x.fillStyle=`rgba(${rnd(i)>.5?'255,255,255':'0,0,0'},.09)`;x.beginPath();x.arc(rnd(i+1e3)*256,rnd(i+2e3)*256,1+4*rnd(i+3e3),0,6.3);x.fill()}
 const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;return t}
function criar(modo){const M=modo==='massinha',cena=new T.Scene(),mats={},rz=M?.05:0,arr=M?1.7:1;let sd=0;const dedo=M&&texturaDedo();
 const FOSCO=['#6fcb45','#86d955','#ecd59a'];const mat=c=>mats[c]??=!M&&FOSCO.includes(c)?new T.MeshStandardMaterial({color:c,roughness:1,envMapIntensity:.35}):M?new T.MeshStandardMaterial({color:c,roughness:.82,bumpMap:dedo,bumpScale:1.6,envMapIntensity:.3}):new T.MeshPhysicalMaterial({color:c,roughness:.32,clearcoat:.8,clearcoatRoughness:.18,envMapIntensity:.5});
 const add=(pai,geo,cor,x,y,z)=>{const m=new T.Mesh(geo,mat(cor));m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;pai.add(m);return m};
 const bx=(pai,w,h,d,cor,x,y,z,r=.1)=>add(pai,caixa(w,h,d,r*arr,rz*Math.min(1.6,Math.max(w,h)),sd++*1.7),cor,x,y,z);
 const G=(pai,x=0,y=0,z=0)=>{const g=new T.Group();g.position.set(x,y,z);pai.add(g);return g};
 const arco=(pai,r,tb,ang,cor,x,y,z,rot)=>{const m=add(pai,new T.TorusGeometry(r,tb,10,24,ang),cor,x,y,z);m.rotation.z=rot;return m};
 const estrela=(r,d)=>{const s=new T.Shape();for(let i=0;i<10;i++){const a=Math.PI/5*i+Math.PI/2,q=i%2?r*.5:r;s[i?'lineTo':'moveTo'](q*Math.cos(a),q*Math.sin(a))}return new T.ExtrudeGeometry(s,{depth:d,bevelSize:.04,bevelThickness:.04,bevelSegments:3})};
 const bola=(pai,r,cor,x,y,z,sx=1,sy=1,sz=1)=>{const m=add(pai,new T.SphereGeometry(r,24,18),cor,x,y,z);m.scale.set(sx,sy,sz);return m};
 // ambiente para reflexos
 const amb=new T.Scene();amb.background=new T.Color('#d3d9dc');[['#ffffff',9,6,.2,0,9,0],['#fff2d0',.2,8,8,-9,3,2],['#dfefff',.2,6,6,9,2,2]].forEach(([c,w,h,d,x,y,z])=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(1.8)}));m.position.set(x,y,z);amb.add(m)});
 cena.environment=new T.PMREMGenerator(R).fromScene(amb,.04).texture;
 cena.background=new T.Color(M?'#8ecbe0':'#6cc4f7');cena.fog=new T.Fog(cena.background,46,110);
 cena.add(new T.HemisphereLight('#dff2ff','#7fae5a',M?.75:.7));const sol=new T.DirectionalLight(M?'#ffe3b8':'#fff3dc',M?2.5:2.35);sol.position.set(-6,12,9);sol.castShadow=true;sol.shadow.mapSize.set(2048,2048);Object.assign(sol.shadow.camera,{left:-10,right:10,top:13,bottom:-6,near:1,far:40});sol.shadow.bias=-.0006;sol.shadow.normalBias=.03;sol.shadow.radius=M?7:5;cena.add(sol);
 // parque
 bx(cena,40,1,34,M?'#6fb357':'#6fcb45',0,-.5,-6,.1);bx(cena,2.6,.12,18,'#ecd59a',1.4,.02,0,.05);
 for(const[x,y,z,r]of[[-9,-3,-16,8],[7,-4,-19,10],[0,-6,-22,10]])bola(cena,r,M?'#7fbf62':'#86d955',x,y,z,1.4,.9,1);
 const arv=(x,z,s)=>{const g=G(cena,x,0,z);g.scale.setScalar(s);bx(g,.75,3,.75,'#8a5528',0,1.4,0,.15);bx(g,3.1,2.4,2.8,'#3fae4a',0,3.7,0,.5);bx(g,2.1,1.7,2,'#5fcf66',0,5.3,0,.45);bx(g,1.3,1.1,1.2,'#7ede7c',-1.1,4.4,1,.35);return g};
 const arvs=[arv(-4.3,-5,1.15),arv(5.4,-6.5,1.3),arv(-7,-11,1.3)];
 for(const x of[1.2,4.1])bx(cena,.22,4.6,.22,'#e8463c',x,2.3,-6,.06);bx(cena,3.5,.32,.32,'#e8463c',2.65,4.6,-6,.12);const bal=G(cena,2.65,4.5,-6);bx(bal,1.2,.16,.6,'#ffd23f',0,-3,0,.06);for(const x of[-.5,.5])bx(bal,.06,3,.06,'#333344',x,-1.5,0,.02);
 const nuv=[[-3.4,8.9,-13,.8],[3.6,9.6,-15,.95]].map(([x,y,z,s])=>{const g=G(cena,x,y,z);g.scale.setScalar(s);for(const[a,b,r]of[[-1.2,0,.8],[0,.4,1.15],[1.2,0,.85],[.2,-.25,.9]])bola(g,r,'#ffffff',a,b,0,1.1,.85,.8);return g});
 for(let i=0;i<16;i++){const x=-6+12*rnd(i+3),z=-3.5+6*rnd(i+33);if(Math.abs(x-1.4)<1.7)continue;const g=G(cena,x,0,z);if(z<1.5||x<-3.5){bx(g,.07,.4,.07,'#3f9a45',0,.2,0,.03);bola(g,.15,['#ff6fa0','#ffffff','#ffd23f'][i%3],0,.48,0,1,.6,1)}}
 // Caê
 const cae=G(cena),K3='#1a1a22',sk='#f6bd8a',lj='#ff8a1f';
 const perna=x=>{const g=G(cae,x,1.55);bx(g,.58,1.25,.62,'#2f55b8',0,-.6,0,.1);bx(g,.72,.42,1,'#ffffff',0,-1.32,.13,.14);bx(g,.74,.1,1.02,lj,0,-1.45,.13,.04);return g};const pe=perna(-.34),pd=perna(.34);
 bx(cae,1.45,1.6,.95,lj,0,2.2,0,.14);bx(cae,.82,.5,.12,'#e06d0c',0,1.95,.5,.06);
 const raio=add(cae,(()=>{const s=new T.Shape([[-.25,-.12],[-.12,.1],[0,-.05],[.12,.16],[.25,-.12],[.13,-.02],[0,-.2],[-.12,-.04]].map(a=>new T.Vector2(...a)));return new T.ExtrudeGeometry(s,{depth:.04,bevelSize:.02,bevelThickness:.02})})(),'#ffd23f',0,1.96,.57);
 const braco=s=>{const g=G(cae,s*.86,2.85);bx(g,.46,1.15,.52,lj,s*.03,-.48,0,.13);bx(g,.44,.42,.46,sk,s*.03,-1.2,0,.16);return g};const be=braco(-1),bd=braco(1);
 const cab=G(cae,0,3.05);bx(cab,2.6,2.55,2.1,sk,0,1.3,0,.28);for(const s of[-1,1])bx(cab,.26,.55,.45,sk,s*1.38,1.2,0,.12);
 const cb='#5b3417';bx(cab,2.8,.85,2.3,cb,0,2.42,-.05,.26);bx(cab,2.76,1.9,.8,cb,0,1.75,-.85,.24);for(const s of[-1,1])bx(cab,.3,.95,1.5,cb,s*1.28,1.95,-.2,.12);
 [[-.95,.95,-.1],[-.45,.98,.12],[.05,1,-.1],[.55,.96,.12],[1,.93,-.05]].forEach(([x,z,r])=>{const m=add(cab,new T.ConeGeometry(.33,.5,M?12:4),cb,x,2.2,z+.05);m.rotation.set(Math.PI,.78,r)});
 [[-.8,-.25,.35],[-.25,.1,.12],[.35,0,-.12],[.9,-.2,-.35]].forEach(([x,z,r])=>{const m=add(cab,new T.ConeGeometry(.42,.85,M?14:4),cb,x,3.05,z);m.rotation.set(0,.78,r)});
 const fz=1.07;bola(cab,.1,'#e5a26c',0,.98,fz+.02,1.2,.8,.8);for(const s of[-1,1])for(const[a,b]of[[.82,.85],[.98,.76],[.86,.68]])bola(cab,.05,'#c97c55',s*a,b,fz-.01,1,1,.4);
 const sob=[-1,1].map(s=>bx(cab,.62,.16,.16,'#3d220e',s*.51,1.9,fz+.08,.07));
 const olho=(s,ir)=>{const g=G(cab,s*.51,1.45,fz);bx(g,.58,.66,.12,'#ffffff',0,0,0,.055);bola(g,ir,'#3f8f3a',.03,-.03,.06,1,1,.3);bola(g,ir*.58,K3,.03,-.03,.06+ir*.24,1,1,.3);bola(g,ir*.28,'#ffffff',-.04,.06,.07+ir*.33,1,1,.4);return g};
 const abertos=[olho(-1,.2),olho(1,.2)],susto=[olho(-1,.12),olho(1,.12)],fech=[-1,1].map(s=>arco(cab,.27,.055,Math.PI*.8,K3,s*.51,1.3,fz+.03,Math.PI*.1)),est=[-1,1].map(s=>{const g=G(cab,s*.51,1.45,fz);bx(g,.62,.7,.1,'#ffffff',0,0,0,.05);add(g,estrela(.27,.05),'#ffc61a',0,0,.09);return g});
 const bs=arco(cab,.36,.05,Math.PI*.7,K3,0,.88,fz+.02,Math.PI*1.15);
 const bo=G(cab,0,.52,fz);bx(bo,.46,.58,.1,'#6e1626',0,0,0,.045);bx(bo,.3,.16,.08,'#ff6f86',0,-.17,.05,.035);bx(bo,.28,.09,.08,'#ffffff',0,.2,.05,.035);
 const br=G(cab,0,.76,fz),meia=new T.Shape();meia.moveTo(-.48,0);meia.lineTo(.48,0);meia.absarc(0,0,.48,0,-Math.PI,true);const mB=add(br,new T.ExtrudeGeometry(meia,{depth:.06,bevelSize:.03,bevelThickness:.02}),'#6e1626',0,0,-.03);bx(br,.84,.12,.08,'#ffffff',0,-.07,.06,.035);bola(br,.24,'#ff6f86',0,-.32,.02,1,.5,.35);
 // Pipoca (corpo virado para a esquerda, cabeça para a câmera)
 const cao=G(cena),pc='#e9c386',mr='#a8693a';const corpo=G(cao);corpo.rotation.y=-.95;bx(corpo,1.15,1.05,2,pc,0,1.05,-.5,.24);bx(corpo,.7,.12,.8,mr,.1,1.56,-.7,.05);
 const patas=[[-.36,.25],[.36,.25],[-.36,-1.2],[.36,-1.2]].map(([x,z])=>{const g=G(corpo,x,.7,z);bx(g,.36,.75,.4,pc,0,-.33,0,.12);return g});const rabo=G(corpo,0,1.4,-1.4);bx(rabo,.2,.95,.2,pc,0,.4,-.1,.09).rotation.x=-.35;
 const cc=G(cao,-.62,1.25,.62);cc.rotation.y=-.12;bx(cc,1.65,1.45,1.25,pc,0,.72,0,.26);bx(cc,.55,.7,.1,mr,.42,.98,.6,.045);const or=[-1,1].map(s=>{const g=G(cc,s*.84,1.36);bx(g,.26,1,.6,mr,s*.06,-.42,0,.11);return g});
 bx(cc,.72,.42,.36,'#f6dcae',0,.4,.72,.16);bx(cc,.36,.24,.2,'#22150f',0,.58,.9,.09);bx(cc,1.35,.2,1.15,'#e8463c',0,-.02,0,.09);bola(cc,.14,'#ffd23f',0,-.16,.6);
 for(const s of[-1,1]){const g=G(cc,s*.4,.98,.64);bx(g,.4,.5,.1,'#ffffff',0,0,0,.045);bola(g,.14,'#22150f',0,-.02,.05,1,1,.35);bola(g,.045,'#ffffff',-.04,.05,.1)}
 const ling=bx(cc,.22,.36,.08,'#ff6f86',0,.13,.86,.035),bocao=bx(cc,.4,.26,.1,'#6e1626',0,.2,.88,.045);
 const parts=Array.from({length:16},(_,i)=>{const m=add(cena,estrela(.26,.08),['#ffd23f','#ff5d73','#3fb8ff','#ffffff'][i%4],0,0,0);return m});
 const pos=Array.from({length:12},()=>bola(cena,.26,'#fff6e2',0,0,0));
 const cam=new T.PerspectiveCamera(30,1080/1920,.1,100);
 return{desenhar(p){const j=M?(i)=>(rnd(Math.round(p.t*12)*7+i)-.5)*.035:()=>0,X=x=>(x-540)/128;
  cae.position.set(X(p.cx)+.22,p.cy/128,.2);cae.scale.set(p.csx,p.csy,p.csx);cae.rotation.set(j(1),.22+(p.t>1&&p.t<2?.16:0)+j(2),-p.crot*Math.PI/180+j(3));
  be.rotation.set(j(4)*2,0,-p.bE*Math.PI/180);bd.rotation.set(j(5)*2,0,-p.bD*Math.PI/180);pe.rotation.z=-p.pE*.0175;pd.rotation.z=-p.pD*.0175;
  cab.rotation.set((p.expr==='estrela'?-.12:.02)+j(6),j(7),.6*p.crot*.0175+j(8));
  const f=p.pisca||p.expr==='risada';abertos.forEach(o=>o.visible=!f&&p.expr==='normal');susto.forEach(o=>o.visible=p.expr==='choque');fech.forEach(o=>o.visible=f);est.forEach(o=>o.visible=p.expr==='estrela');
  bs.visible=p.expr==='normal';bo.visible=p.expr==='choque';br.visible=p.expr==='estrela'||p.expr==='risada';sob.forEach((s,i)=>{const alt=p.expr==='normal'?0:.08;s.position.y=1.9+alt;s.rotation.z=(i?-1:1)*(alt?.2:.06)});
  cao.position.set(X(p.dx)-.12,p.dy/128,.9);cao.scale.set(p.dsx*.92,p.dsy*.92,p.dsx*.92);cao.rotation.z=-p.drot*.0175+j(9);patas.forEach((g,i)=>g.rotation.x=p.corre*.8*Math.sin(p.t*17+(i%3?0:3.14))*(p.t>.5)+(p.dy>60&&p.corre<.5?(i<2?-.6:.6):0));
  rabo.rotation.z=p.rabo*.03;or.forEach((g,i)=>g.rotation.z=(i?1:-1)*Math.min(.75,p.dy/260+Math.abs(p.drot)*.02));bocao.visible=p.dexpr==='choque';ling.visible=!bocao.visible;cc.rotation.x=j(10);
  bal.rotation.x=.25*Math.sin(p.t*2.5);arvs.forEach((a,i)=>a.rotation.z=.015*Math.sin(p.t*2+i)+j(20+i)*.3);nuv.forEach((n,i)=>n.position.x=[-3.4,3.6][i]+p.t*.12);
  parts.forEach((m,i)=>{const e=p.estouro;m.visible=e>0&&e<1.15;if(!m.visible)return;const a=i/16*6.283+rnd(i)*.3,k=outC(clamp(e/1.1)),v=3.2+2.4*rnd(i+40);m.position.set(Math.cos(a)*v*k*.85,5.4+Math.sin(a)*v*k-1.6*e*e,-.8+2.4*rnd(i+70)*k);m.rotation.set(e*2+i,e*3,e*4);m.scale.setScalar(Math.max(.01,outBack(clamp(e/.2))*(1-seg(e,.7,1.15))*1.25))});
  pos.forEach((m,i)=>{const[a,x]=p.poeira[i%2];m.visible=a>0&&a<.5;if(m.visible){const k=outC(a/.5),s=i%4<2?-1:1;m.position.set(X(x)+s*(.8+k*(.5+.25*(i%3))),.2+.3*k*(i%3),.8);m.scale.setScalar(1-a/.5+.01)}});
  const z=p.zoom;cam.position.set(p.treme/90+.25*Math.sin(p.t*.7),5.6,24.5/z);cam.lookAt(p.treme/120,4.75,0);
  R.toneMappingExposure=M?.95:1;R.render(cena,cam)}}}
export function render3d(modo,p){if(!R){R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(1080,1920,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.NeutralToneMapping??T.NoToneMapping}
 (cache[modo]??=criar(modo)).desenhar(p);return R.domElement}
