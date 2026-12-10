// Desenha cada quadro: cenário (com objetos e leve zoom), elenco animado (quem fala em destaque), transições e legenda.
// Usa lib.js, personagens.js, cenarios.js, objetos.js.
let D=null,B=[];const CLOSE=15,FALA=0.25,ENTRA=10,ZOOM=8,DESTAQUE=5;
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),easeOut=t=>1-Math.pow(1-t,3),easeBack=t=>{const c=1.7;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)};
// Blocos: cenas seguidas no mesmo cenário formam um bloco, com elenco fixo (até 3) e objetos.
function blocos(cenas){const out=[];cenas.forEach((c,i)=>{let b=out.at(-1);
 if(!b||b.cenario!==c.cenario){b={cenario:c.cenario,ini:i,fimCena:i,elenco:[],objetos:[],idx:out.length};out.push(b)}
 b.fimCena=i;if(!b.elenco.includes(c.personagem)&&b.elenco.length<3)b.elenco.push(c.personagem);
 for(const o of c.objetos||[])if(!b.objetos.includes(o))b.objetos.push(o)});
 return out.map(b=>({...b,inicio:cenas[b.ini].inicio,fim:cenas[b.fimCena].fim}))}
window.setup=(d)=>{D=d;B=d.timeline?blocos(d.timeline.cenas):[]};
function desenhar(k,expr,opts){return k==='pipoca'?dog(expr,opts):person(k,expr,opts)}
function medidas(svg,k){if(k==='pipoca')return {w:216,h:216,pe:282/300*216,cabeca:40/300*216};
 const vb=+svg.match(/viewBox="-30 -40 420 (\d+)"/)[1],cy=+svg.match(/<ellipse cx="180" cy="(\d+)"/)[1],s=0.72;return {w:420*s,h:vb*s,pe:(cy+40)*s,cabeca:(56+40)*s}}
// Personagem com os pés em (x, pe); gira e achata em torno dos pés.
function boneco(k,expr,opts,escala,{x=540,pe,topoCabeca,dx=0,dy=0,rot=0,sx=1,sy=1,brilho=1,z=1}){const svg=desenhar(k,expr,opts),m=medidas(svg,k);
 const p=pe!=null?pe:topoCabeca+(m.pe-m.cabeca)*escala;
 return `<div class="bon" style="position:absolute;left:${x-m.w/2}px;top:${p-m.pe}px;width:${m.w}px;height:${m.h}px;z-index:${z};transform-origin:${m.w/2}px ${m.pe}px;transform:translate(${dx}px,${dy}px) rotate(${rot}deg) scale(${escala*sx},${escala*sy});${brilho<1?`filter:brightness(${brilho.toFixed(3)}) saturate(${brilho.toFixed(3)})`:''}">${svg}</div>`}
function texto(id,html){return `<div id="${id}" class="txt">${html}</div>`}
function caberLegenda(){const e=document.getElementById('legenda');if(!e)return;let fs=64;
 while(fs>36){e.style.fontSize=fs+'px';const lh=parseFloat(getComputedStyle(e).lineHeight);if(Math.round(e.getBoundingClientRect().height/lh)<=3)break;fs-=4}}
function estado(f){const t=D.timeline;if(f>=t.loop.inicio)return {c:t.loop,i:-1,falando:false,close:true};
 let i=t.cenas.findIndex(c=>f>=c.inicio&&f<c.fim);let falando=i>=0;if(i<0)i=t.cenas.findLastIndex(c=>c.inicio<=f);
 return {c:t.cenas[i],i,falando,close:f<CLOSE}}
const PEQ={ciclo:0.7};// cenários que explicam algo: elenco menor e mais abaixo, para o desenho aparecer
const SLOTS={1:[540],2:[300,780],3:[210,540,870]},ESC={1:[2.15,3],2:[1.75,2.4],3:[1.5,2.05]};
// Pose e movimento de um membro do elenco no quadro f.
function membro(k,j,n,f,{c,i,falando}){const cenas=D.timeline.cenas,fala=k===c.personagem,ts=f-c.inicio,ph=j*2.1;
 const ant=i>0?cenas[i-1]:null,eraAnt=ant&&ant.personagem===k&&ant.cenario===c.cenario;
 const hl=fala?(eraAnt?1:clamp(ts/DESTAQUE)):(eraAnt?1-clamp(ts/DESTAQUE):0),x=SLOTS[n][j],lado=n===1?0:(x<540?1:-1);
 const reage=['choque','risada'].includes(c.expressao)&&ts>6,expr=fala?c.expressao:(reage?c.expressao:'normal');
 const env=fala&&falando?(D.envelopes[i]||[])[ts]||0:0,base=(E[expr]||E.normal).arm,up=Math.abs(base[0])>90;
 const amp=fala&&falando?(up?14:32):4,o={boca:env>FALA?'aberta':'auto',piscando:(f+45+j*23)%90<4};
 if(k!=='pipoca')o.pose={bracoE:base[0]+amp*Math.sin(f/6+ph),bracoD:base[1]-amp*Math.sin(f/5+1.3+ph),
  maoD:fala&&falando&&Math.floor(f/12)%2?'aberta':'fechada',maoE:fala&&falando&&Math.floor(f/12+1)%2?'aberta':'fechada'};
 let dx=0,dy=0,rot,sx=1,sy=1;
 if(fala&&falando){rot=lado*3+3*Math.sin(f/8+ph);dy=-Math.abs(Math.sin(f/5))*12;dx=4*Math.sin(f/11)}else rot=1.5*Math.sin(f/14+ph);
 if(fala&&['choque','estrela'].includes(c.expressao)){if(ts<16)dy-=170*Math.sin(Math.PI*ts/16);else if(ts<22){const q=Math.sin(Math.PI*(ts-16)/6);sy=1-0.12*q;sx=1+0.1*q}}
 if(expr==='risada')dy-=Math.abs(Math.sin(f/2.6))*(fala?16:8);
 if(expr==='raiva')dx+=Math.sin(f*1.9)*6;
 if(expr==='choro')rot+=lado*-4;
 // Entrada pelos lados no começo do bloco e saída no intervalo antes de trocar de cenário.
 const b=B.find(b=>i>=b.ini&&i<=b.fimCena),dir=x<540?-1:1,sai=b&&i===b.fimCena&&i<cenas.length-1&&!falando?clamp((f-c.fim)/D.timeline.gap):0;
 if(b&&b.idx>0){const te=f-b.inicio;if(te<ENTRA)dx+=dir*(1-easeBack(clamp(te/ENTRA)))*700}
 if(sai)dx+=dir*easeOut(sai)*900;
 const e=ESC[n][k==='pipoca'?1:0]*(n===1?1:0.88+0.12*hl)*(PEQ[c.cenario]||1);
 return boneco(k,expr,o,e,{x,pe:PEQ[c.cenario]?1760:1560,dx,dy,rot,sx,sy,brilho:n===1?1:0.78+0.22*hl,z:fala?3:2})}
function fundo(b,f){const pr=clamp((f-b.inicio)/Math.max(1,b.fim-b.inicio)),obj=b.objetos;
 const atras=obj[2]?objeto(obj[2],540,1460,0.7):'';
 const frente=(obj[0]?objeto(obj[0],110,1790,1.4):'')+(obj[1]?objeto(obj[1],970,1790,1.4):'');
 return {atras:`<div class="cam" style="transform:scale(${1+0.04*pr})">${cenario(b.cenario,f).replace('</svg>',atras+'</svg>')}</div>`,
  frente:`<svg class="frente" viewBox="0 0 1080 1920" width="1080" height="1920">${frente}</svg>`}}
window.renderFrame=(f)=>{const p=document.getElementById('palco');const st=estado(f),{c,i,falando,close}=st;
 if(close){const o={boca:'auto',piscando:false,pose:{}};p.className='roxo';const pulse=1+0.04*Math.sin(f/2);
  p.innerHTML=boneco(c.personagem,c.expressao,o,3.6*pulse,{topoCabeca:700})+texto('titulo',D.roteiro.titulo);return}
 p.className='';const b=B.find(b=>i>=b.ini&&i<=b.fimCena),n=b.elenco.length;
 const te=f-b.inicio,entra=b.idx>0&&te<ZOOM?1-easeOut(clamp(te/ZOOM)):0;
 const sai=i===b.fimCena&&i<D.timeline.cenas.length-1&&!falando?clamp((f-c.fim)/D.timeline.gap):0;
 const zoom=1+0.25*entra+0.18*sai*sai,giro=-6*sai,fd=fundo(b,f);
 p.innerHTML=`<div id="mundo" style="transform:scale(${zoom}) rotate(${giro}deg)">${fd.atras}${b.elenco.map((k,j)=>membro(k,j,n,f,st)).join('')}${fd.frente}<div class="vinheta"></div></div>`+
  (entra||sai?`<div class="flash" style="opacity:${(0.75*Math.max(entra,sai*sai)).toFixed(3)}"></div>`:'')+(falando||i>=0?texto('legenda',c.fala):'');caberLegenda()};
window.renderCapa=()=>{const p=document.getElementById('palco'),c=D.roteiro.capa;p.className='roxo';
 p.innerHTML=boneco(c.personagem,c.expressao,{},3.4,{topoCabeca:700})+texto('titulo',`<span class="l1">${c.linha1}</span><br><span class="l2">${c.linha2}</span>`)};
