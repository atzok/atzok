// Desenha cada quadro do vídeo: cenário + personagem animado + legenda. Usa lib.js, personagens.js, cenarios.js.
let D=null;const CLOSE=15,FALA=0.25;
window.setup=(d)=>{D=d};
function desenhar(k,expr,opts){return k==='pipoca'?dog(expr,opts):person(k,expr,opts)}
function medidas(svg,k){if(k==='pipoca')return {w:216,h:216,pe:282/300*216,cabeca:40/300*216};
 const vb=+svg.match(/viewBox="-30 -40 420 (\d+)"/)[1],cy=+svg.match(/<ellipse cx="180" cy="(\d+)"/)[1],s=0.72;return {w:420*s,h:vb*s,pe:(cy+40)*s,cabeca:(56+40)*s}}
function boneco(k,expr,opts,escala,{pe,topoCabeca,dy=0}){const svg=desenhar(k,expr,opts),m=medidas(svg,k);
 const top=pe!=null?pe-m.pe*escala:topoCabeca-m.cabeca*escala;
 return `<div style="position:absolute;left:${540-m.w*escala/2}px;top:${top+dy}px;width:${m.w}px;transform:scale(${escala});transform-origin:top left">${svg}</div>`}
function texto(id,html){return `<div id="${id}" class="txt">${html}</div>`}
function caberLegenda(){const e=document.getElementById('legenda');if(!e)return;let fs=68;
 while(fs>36){e.style.fontSize=fs+'px';const lh=parseFloat(getComputedStyle(e).lineHeight);if(Math.round(e.getBoundingClientRect().height/lh)<=3)break;fs-=4}}
function estado(f){const t=D.timeline;if(f>=t.loop.inicio)return {c:t.loop,i:-1,falando:false,close:true};
 let i=t.cenas.findIndex(c=>f>=c.inicio&&f<c.fim);let falando=i>=0;if(i<0)i=t.cenas.findLastIndex(c=>c.inicio<=f);
 return {c:t.cenas[i],i,falando,close:f<CLOSE}}
function opcoes(c,i,f,falando){const env=falando?(D.envelopes[i]||[])[f-c.inicio]||0:0;const base=(E[c.expressao]||E.normal).arm,w=Math.sin(f/7);
 return {boca:env>FALA?'aberta':'auto',piscando:(f+45)%90<4,pose:falando?{bracoE:base[0]+14*w,bracoD:base[1]-14*Math.sin(f/7+1.3),maoD:Math.floor(f/15)%2?'aberta':'fechada',maoE:Math.floor(f/15+1)%2?'aberta':'fechada'}:{}}}
window.renderFrame=(f)=>{const p=document.getElementById('palco');const {c,i,falando,close}=estado(f);const o=opcoes(c,i,f,falando);
 if(close){p.className='roxo';p.innerHTML=boneco(c.personagem,c.expressao,o,3.6,{topoCabeca:540})+texto('titulo',D.roteiro.titulo)}
 else{p.className='';const dy=falando?-Math.abs(Math.sin(f/5))*10:0;
  p.innerHTML=cenario(c.cenario)+boneco(c.personagem,c.expressao,o,c.personagem==='pipoca'?3:2.15,{pe:1560,dy})+(falando||i>=0?texto('legenda',c.fala):'');caberLegenda()}};
window.renderCapa=()=>{const p=document.getElementById('palco'),c=D.roteiro.capa;p.className='roxo';
 p.innerHTML=boneco(c.personagem,c.expressao,{},3.4,{topoCabeca:580})+texto('titulo',`<span class="l1">${c.linha1}</span><br><span class="l2">${c.linha2}</span>`)};
