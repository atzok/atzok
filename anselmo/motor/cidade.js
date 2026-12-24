// Cidade: prédios de fundo e fachada de varandas.
import * as T from 'three';import {mk,mat} from './anselmo.js';import {Peca,cx,cil,tex,rnd} from './base.js';
const {floor,PI}=Math;
export const fachada=(c1,c2,nx,ny,k)=>tex((x,w,h)=>{x.fillStyle=c1;x.fillRect(0,0,w,h);for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){x.fillStyle=rnd(i*3+j*11+k)>.72?'#ffe2a0':c2;x.fillRect((i+.2)*w/nx,(j+.22)*h/ny,w/nx*.6,h/ny*.55)}},1,1,256,512);
export function predios(pai,z0=-9,y0=-9){for(let i=0;i<22;i++){const h=13+rnd(i+3)*24,w=3.4+rnd(i)*2,x=(i%11-5)*5+(rnd(i+8)-.5)*1.5,z=z0-floor(i/11)*8-rnd(i+5)*3,m=mk(cx(w,h,w),mat(0xffffff,{map:fachada(['#c3c9cf','#aeb8c2','#d2cabd','#a3b0bd','#d8d4cd'][i%5],'#5f7486',5,floor(h/1.5),i)}),pai,x,h/2+y0,z);m.castShadow=false}}
// varanda simples (piso em y=0, parede em z=0, grade em z=1.7)
export function varanda(k=0,simples=true){const p=new Peca();p.add(cx(4.2,.16,1.8),0xf0ebe2,[0,-.08,.9]).add(cx(1.86,2.1,.06),0x9a9fa5,[.5,1.05,.03]).add(cx(.87,2,.07),0x4f7f98,[.05,1.03,.05]).add(cx(.87,2,.07),0x5d8fa8,[.95,1.03,.05]);if(simples){grade(p);if(k%2)p.add(cx(.9,.5,.02),0xffffff,[-.9,1.4,1.3]).add(cx(.4,.6,.02),0xe4572e,[-.2,1.35,1.3]).add(cil(.01,.01,3.8,6),0x777777,[0,1.66,1.3],[0,0,PI/2]);p.add(cx(.55,.45,.45),[0xd9603a,0x5a7f9a,0xc9a23a][(k+30)%3],[-1.2,.22,.6])}return p}
export function grade(p=new Peca()){p.add(cx(4.2,.06,.06),0xf7f7f5,[0,.98,1.72]).add(cx(4.2,.04,.04),0xf7f7f5,[0,.08,1.72]);for(let i=0;i<15;i++)p.add(cx(.028,.94,.028),0xf7f7f5,[-2.05+i*.293,.5,1.72]);return p}
