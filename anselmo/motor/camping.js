// Camping: barraca em camadas (quarto + capa), saco, manta, fogareiro, guarda-chuva, pinheiro.
import * as T from 'three';import {mk,mat} from './anselmo.js';import {Peca,cx,cil,esf,cap,V,rnd,mix} from './base.js';
const {cos,sin,PI}=Math;
const liga=(m,a,b,L,z=0,e=.02)=>{const dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy);m.scale.set(e,l,L);m.position.set((a[0]+b[0])/2,(a[1]+b[1])/2,z);m.rotation.z=Math.atan2(-dx,dy)};
const tri=(hw,h,y0)=>{const s=new T.Shape();s.moveTo(-hw,y0);s.lineTo(hw,y0);s.lineTo(0,h);return new T.ShapeGeometry(s)};
export function barraca(corF=0xf07a2a,corQ=0xffe9b8){const g=new T.Group(),U=new T.BoxGeometry(1,1,1),mF=mat(corF,{side:2,roughness:.7}),mQ=mat(corQ,{side:2,roughness:.85});
 const quarto=[-1,1].map(s=>{const m=mk(U,mQ,g);liga(m,[s*.95,.03],[0,1.15],2.1);return m}),fundo=mk(tri(.95,1.15,.03),mQ,g,0,0,-1.04),piso=mk(cx(1.92,.03,2.12),mat(0x3d5a80),g,0,.02,0);
 const capa=[-1,1].map(()=>mk(U,mF,g)),fundoC=mk(tri(1.18,1.38,.14),mF,g,0,0,-1.27);
 const hastes=new Peca();for(const z of[-1.1,1.1])hastes.add(cil(.018,.018,1.42,8),0xc7ccd1,[0,.71,z]);const hm=hastes.malha(g);
 const cordas=[],est=new Peca();for(const s of[-1,1])for(const z of[-1.2,0,1.2]){cordas.push({m:mk(cil(.008,.008,1,5),mat(0xffffff),g),s,z});est.add(cil(.018,.008,.22,7),0xd8232f,[s*1.98,.06,z],[0,0,-s*.35])}const estacas=est.malha(g);
 const o={g,quarto,fundo,piso,capa,fundoC,cordas,estacas,mF,mQ,ajusta(k,bal=0){const hw=mix(.99,1.24,k),h=mix(1.185,1.42,k)+bal,y=mix(.05,.14,k);hm.scale.y=h/1.425;capa.forEach((m,i)=>{const s=i?1:-1;liga(m,[s*hw,y],[0,h],2.5)});cordas.forEach(({m,s,z})=>{const a=V(s*hw,y+.02,z),b=V(s*1.98,.12,z),d=b.clone().sub(a);m.scale.y=d.length();m.position.copy(a).addScaledVector(d,.5);m.position.y-=(1-k)*.02;m.quaternion.setFromUnitVectors(V(0,1,0),d.normalize())})}};o.ajusta(1);return o}
export const saco=(c=0x2f6fb5)=>new Peca().add(cap(.33,1.0),c,[0,.2,.2],[PI/2,0,0],[1,1,.62]).add(cx(.03,.02,1.3),0xffc93c,[.0,.405,.2]).add(cap(.13,.34),0xf4f0e6,[0,.12,-.78],[0,0,PI/2],[1,1,1.2]);
export const fogareiro=()=>new Peca().add(cil(.11,.12,.14,24),0x1f63b5,[0,.07,0]).add(cil(.05,.06,.05,16),0x9aa0a6,[0,.165,0]).add(cil(.09,.09,.015,24),0x4a4f55,[0,.2,0]).add(cx(.24,.012,.02),0x4a4f55,[0,.25,0]).add(cx(.02,.012,.24),0x4a4f55,[0,.25,0]);
export function guardaChuva(){const p=new Peca();for(let i=0;i<8;i++){const g=new T.SphereGeometry(.72,8,10,i*PI/4,PI/4,0,PI*.42);p.add(g,i%2?0xffffff:0xd8232f,[0,.35,0],[0,0,0],[1,.72,1])}return p.add(cil(.012,.012,1.1,8),0x3a2a20,[0,.35,0]).add(esf(.025),0x3a2a20,[0,.9,0])}
export function pinheiro(k=0){const p=new Peca().add(cil(.1,.15,.9,9),0x6d4a2c,[0,.45,0]);for(let i=0;i<4;i++)p.add(new T.ConeGeometry(1.05-.2*i,1.15,9),[0x2c7a45,0x36894e,0x2a7040][(i+k)%3],[0,1.2+i*.62,0],[0,i+k,0]);return p}
export const patinho=()=>new Peca().add(esf(.12),0xffd42e,[0,.08,0],[0,0,0],[1,.8,1.25]).add(esf(.08),0xffd42e,[0,.21,.09]).add(cx(.05,.02,.06),0xf08a24,[0,.2,.18]).add(esf(.013),0x140c08,[.035,.235,.155]).add(esf(.013),0x140c08,[-.035,.235,.155]);
export const placa=()=>new Peca().add(cil(.035,.035,1.2,8),0x8a5a33,[0,.6,0]).add(cx(.95,.5,.05),0x2c8a3f,[0,1.15,.03]).add(cx(.86,.41,.055),0xf4f0e0,[0,1.15,.032]);
