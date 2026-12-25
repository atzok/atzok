// Decupagem no padrão dos primeiros vídeos: Anselmo grande na tela (3 m = conversa, 4,4 m = mostrando objeto).
// aproxima(planos, A, {nome:[distância, lado, altura da câmera, giro]}): refaz o plano em volta de onde o ator está.
// topo: onde fica o boné (0 = alto da tela); no convite usar .38 por causa dos botões.
// lado -1..1: +.5 põe o Anselmo à esquerda e abre espaço à direita; -.5 o contrário.
import {V} from './base.js';
export function aproxima(planos,A,cfg){for(const p of planos){const c=cfg[p.n];if(!c)continue;const[d,lado=0,alt=.22,giro=0,topo=.29]=c,a=A.findLast(q=>q[0]<=p.t+.03)??A[0],[X,Z,Y]=[a[2],a[3],a[7]??0],b=p.para??p.de;
 let ang=Math.atan2(b.x-X,b.z-Z)+giro;const sx=Math.sin(ang),sz=Math.cos(ang),larg=.4095*d,cy=Y+1.8-(.5-topo)*.728*d,off=lado*larg/2,ax=X+sz*off,az=Z-sx*off;
 p.alvo=V(ax,cy,az);p.alvo2=null;p.para=V(ax+sx*d,cy+alt,az+sz*d);p.de=V(ax+sx*d*1.13+sz*.14,cy+alt+.05,az+sz*d*1.13-sx*.14)}return planos}
// o sol amarelo não pode ficar atrás de título amarelo nem dos botões do convite
export const semSol=(titulos,seg)=>x=>x>=seg||titulos.some(o=>x>=o.a-.05&&x<o.b);
