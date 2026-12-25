// Episódios da série "antigamente" (21 em diante): cada lugar é uma cena (grupo) na origem, ligada só no plano dela.
// plano(nome, tempo, cena, ação do Anselmo ou null, câmera, extras). Câmera: [distância, lado, altura, azimute, topo] em volta do Anselmo (régua do plano.js) ou {de,para,alvo,alvo2}.
import * as T from 'three';import {preparar,camera,textos,V,FPS,ss} from './base.js';import {criaInst,luzes,ator} from './palco.js';import {astros,ceu,chuva} from './tempo.js';import {convite} from './convite.js';import {semSol} from './plano.js';
const {sin,abs,cos,PI}=Math;
export async function filme({SEG,CORTE,FOLGA=.95,camisa='estrela'}){const K=await preparar(),{S,cam,R}=K,luz=luzes(S),AS=astros(S,criaInst(S)),chv=chuva(S,criaInst(S),560),P0=K.palavras;AS.noite(false);
 const iy=P0.findIndex(p=>p.t==='inscreve')-1;P0.slice(iy).forEach(p=>{p.s+=FOLGA;p.e+=FOLGA});const FIM=P0.at(-1).e+.95;
 const ig=(a,k=0)=>{const r=P0.filter(p=>p.t.toLowerCase().replace(/[^\p{L}'-]/gu,'')===a)[k];if(!r)throw new Error('sem palavra '+a+' '+k);return r.s},em=q=>P0.reduce((a,p)=>Math.abs(p.s-q)<Math.abs(a.s-q)?p:a).s; // em(12.4): começo da palavra mais perto desse segundo
 const t={seg:SEG,salva:ig('salva'),manda:ig('manda'),insc:CORTE+FOLGA,sino:ig('sininho')},cenas={},planos=[],A=[],rot=[],tit=[],fortes=new Set(['segue','salva','manda','inscreve','sininho']);
 const F={K,S,cam,luz,ig,em,t,AS,FIM,cena(n){const g=new T.Group();g.visible=false;S.add(g);cenas[n]=g;g.inst=criaInst(g);return g},
  plano(n,tp,cena,a,c,o={}){t[n]=tp;if(a)A.push([tp,a[0],a[1],a[2],a[3]??0,a[4]??0,0,a[5]??0]);const p={n,t:tp,cena,anselmo:!!a,...o};
   if(Array.isArray(c)){const[d,lado=0,alt=.22,az=0,topo=.29]=c,[,X,Z,,,Y=0]=a,sx=sin(az),sz=cos(az),off=lado*.4095*d/2,cy=Y+1.8-(.5-topo)*.728*d,ax=X+sz*off,az2=Z-sx*off;p.alvo=V(ax,cy,az2);p.para=V(ax+sx*d,cy+alt,az2+sz*d);p.de=V(ax+sx*d*1.13+sz*.14,cy+alt+.05,az2+sz*d*1.13-sx*.14)}
   else for(const k of['de','para','alvo','alvo2'])if(c[k])p[k]=V(...c[k]);planos.push(p)},
  age(tp,pose,x,z,g=0,b=0,y=0,tr=.35){A.push([tp,pose,x,z,g,b,tr,y])},
  rot(n,x,c,{a,b,y=345,p,d=.12,g}={}){rot.push({n,x,c,a,b,y,p,d,g})},
  tit(x,a,b,g,y){const l=x.split('<br>'),m=Math.max(...l.map(s=>s.length));tit.push({x,a,b,g:g||Math.min(160,Math.round(1560/m)),y:y||(l.length>1?265:250)})},
  forte(...w){w.join(' ').split(' ').forEach(x=>fortes.add(x))},
  roda(quadro){planos.sort((a,b)=>a.t-b.t);A.sort((a,b)=>a[0]-b[0]);const fimDe=n=>{const i=planos.findIndex(p=>p.n===n);if(i<0)throw new Error('plano '+n);return planos[i+1]?.t??FIM+1},prox=x=>planos.find(p=>p.t>x+.02)?.t??FIM+1;
   tit.forEach(o=>o.b??=prox(o.a+.1));const et=rot.map(o=>{const p=planos.find(p=>p.n===o.n);if(!p)throw new Error('rótulo sem plano '+o.n);return {x:o.x,c:o.c,g:o.g,a:o.a??p.t+o.d,b:o.b??fimDe(o.n),y:o.y===null?undefined:o.y,min:340,p:o.p?(typeof o.p==='function'?o.p:V(...o.p)):p.alvo}});
   const txt=textos(K,fortes,et,tit),SS=semSol(tit,SEG),cv=convite(t),N=ator(S,A,{camisa});window.CORTES=planos.map(p=>p.t);window.TEMPOS=t;window.TOTAL=Math.round(FIM*FPS);
   window.quadro=i=>{const x=i/FPS,{i:ip,p,a:alvo}=camera(cam,planos,x),n=p.n,u=x-p.t,dur=(planos[ip+1]?.t??FIM)-p.t,dist=cam.position.distanceTo(alvo),é=(...l)=>l.includes(n);for(const k in cenas)cenas[k].visible=k===p.cena;
    const c=typeof p.ceu==='function'?p.ceu(u,x):p.ceu??{};ceu(S,luz,alvo,Math.min(dist,p.sombra??16),c);if(p.longe){S.fog.near=60;S.fog.far=170}if(c.quente){S.background.lerp(new T.Color(0xffd9a0),c.quente);S.fog.color.copy(S.background)}
    N.N.g.rotation.set(0,0,0);N.age(x,{nega:p.nega??0,nod:p.nod?p.nod*abs(sin(x*4)):0});N.N.g.visible=p.anselmo;
    AS.noite(false);const liga=(o,dx,dy,s)=>{const f=V(0,0,-1).applyQuaternion(cam.quaternion),d=V(1,0,0).applyQuaternion(cam.quaternion),h=V(0,1,0).applyQuaternion(cam.quaternion);o.visible=true;o.position.copy(cam.position).addScaledVector(f,24).addScaledVector(d,dx).addScaledVector(h,dy);o.quaternion.copy(cam.quaternion);o.scale.setScalar(s)};
    AS.sol.visible=false;const noite=(c.noite??0)>.6;if(!SS(x)&&p.astro!==0){if(noite)liga(AS.lua,p.astro?.[0]??-2.9,p.astro?.[1]??6.4,p.astro?.[2]??1);else if(p.astro){liga(AS.sol,p.astro[0]??3,p.astro[1]??6.4,p.astro[2]??1);AS.sol.rotateZ(x*.5)}}
    chv(p.chuva?(typeof p.chuva==='function'?p.chuva(u,x):x):0,Object.assign(V(alvo.x,0,alvo.z),{base:p.chuvaY??0}),cam,p.seca,p.chuvaL??10);
    quadro({x,u,n,p,é,dur,N,alvo,k:Math.min(1,u/dur)});R.render(S,cam);txt(x,cam);cv(x,x>=t.insc?'yt':'ig')};window.pronto=1}};return F}
