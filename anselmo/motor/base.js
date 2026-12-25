// Base dos episódios: renderizador, geometria juntada, cortes de câmera e textos na tela.
import * as T from 'three';import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
export const W=1080,H=1920,FPS=30,V=(x,y,z)=>new T.Vector3(x,y,z);
export const ss=(a,b,t)=>{t=Math.min(1,Math.max(0,(t-a)/(b-a)));return t*t*(3-2*t)},mix=(a,b,k)=>a+(b-a)*k,lim=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const pop=(a,t,d=.32)=>{const x=(t-a)/d;return x<=0?0:x>=1?1:1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2)};
export const rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
export async function preparar(){const palavras=await (await fetch(window.EP+'palavras.json')).json();await document.fonts.load('50px L');
 const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.15;document.body.prepend(R.domElement);
 const norm=s=>s.toLowerCase().replace(/[^\p{L}\d'-]/gu,'');
 const q=(p,n=0)=>{const a=palavras.filter(x=>norm(x.t)===p)[n];if(!a)throw new Error('palavra não achada: '+p+' '+n);return a.s};
 return {palavras,R,S:new T.Scene(),cam:new T.PerspectiveCamera(40,W/H,.05,120),q,norm,fim:palavras.at(-1).e}}
export function tex(f,rx=1,ry=1,w=256,h=w){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
// Junta várias peças coloridas numa malha só (menos chamadas de desenho).
export class Peca{constructor(){this.g=[]}
 add(geo,cor,p=[0,0,0],r=[0,0,0],s=[1,1,1]){const g=(geo.index?geo.toNonIndexed():geo.clone());for(const k of Object.keys(g.attributes))if(!['position','normal'].includes(k))g.deleteAttribute(k);if(typeof s==='number')s=[s,s,s];
  g.applyMatrix4(new T.Matrix4().compose(V(...p),new T.Quaternion().setFromEuler(new T.Euler(...r)),V(...s)));const c=new T.Color(cor),n=g.attributes.position.count,a=new Float32Array(n*3);for(let i=0;i<n;i++)a.set([c.r,c.g,c.b],i*3);g.setAttribute('color',new T.BufferAttribute(a,3));this.g.push(g);return this}
 geo(){return this._||(this._=mergeGeometries(this.g))}
 malha(pai,x=0,y=0,z=0,o={}){const m=new T.Mesh(this.geo(),new T.MeshStandardMaterial({vertexColors:true,roughness:.75,...o}));m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;pai?.add(m);return m}}
export const cx=(w,h,d)=>new T.BoxGeometry(w,h,d),cil=(a,b,h,n=24)=>new T.CylinderGeometry(a,b,h,n),esf=(r,a=18,b=14)=>new T.SphereGeometry(r,a,b),cap=(r,l)=>new T.CapsuleGeometry(r,l,5,12);
// Planos: cada um tem início, câmera de/para e alvo de/para. Troca de plano é corte seco.
export function camera(cam,planos,t){let i=planos.findLastIndex(p=>t>=p.t);i=Math.max(0,i);const p=planos[i],f=planos[i+1]?.t??p.t+4;const k=lim((t-p.t)/(f-p.t)),e=p.mola?1-Math.pow(1-lim((t-p.t)/p.mola),3):k*(2-k)*.5+k*.5;
 cam.position.lerpVectors(p.de,p.para??p.de,e);const a=p.alvo.clone().lerp(p.alvo2??p.alvo,e);const s=.05*Math.exp(-(t-p.t)*9);cam.fov=40*(1+s*2.2);cam.updateProjectionMatrix();cam.position.x+=Math.sin(t*1.3)*.008;
 if(p.treme&&t>=p.treme&&t<p.treme+.5){const m=.05*Math.exp(-(t-p.treme)*8);cam.position.y+=Math.sin(t*70)*m;cam.position.x+=Math.cos(t*63)*m}
 cam.lookAt(a);cam.updateMatrixWorld();return {i,p,a}}
export function textos({palavras,norm},fortes,etiquetas,titulos){const legenda=document.getElementById('cap'),tit=document.getElementById('tit');
 const E=etiquetas.map(o=>{o.el=document.body.appendChild(Object.assign(document.createElement('div'),{className:'o pill',textContent:o.x}));o.el.style.background=o.c;if(o.g)o.el.style.fontSize=o.g+'px';return o});
 const f=(t,cam)=>{let p=-1;palavras.forEach((x,j)=>{if(t>=x.s-.03)p=j});const x=palavras[p];if(x&&t<x.e+.4){const n=x.t.replace(/[?!.,:"]/g,'');legenda.textContent=n[0].toUpperCase()+n.slice(1);legenda.style.color=fortes.has(norm(x.t))?'#ffc93c':'#fff';legenda.style.transform=`translate(-50%,-50%) scale(${.8+.2*pop(x.s-.06,t)})`}else legenda.textContent='';
  const z=titulos.find(o=>t>=o.a&&t<o.b);tit.innerHTML=z?z.x:'';if(z){tit.style.fontSize=(z.g||124)+'px';tit.style.top=(z.y||330)+'px';tit.style.transform=`translate(-50%,-50%) rotate(-4deg) scale(${pop(z.a,t)})`}
  E.forEach(o=>{const s=t>o.a&&t<o.b?pop(o.a,t):0;o.el.style.display=s?'':'none';if(!s)return;const v=(typeof o.p==='function'?o.p(t):o.p).clone().project(cam),w=o.el.offsetWidth/2+30;o.el.style.left=lim((v.x+1)*540,w,1080-w)+'px';o.el.style.top=(o.y??lim((1-v.y)*960,o.min??480,1100))+'px';o.el.style.transform=`translate(-50%,-50%) scale(${s})`})};f.titulos=titulos;return f}
