// Linha do tempo (quadros por cena) e envelope de volume para a boca.
export function envelope(pcm,sampleRate,fps){const n=Math.ceil(pcm.length*fps/sampleRate),win=sampleRate/fps,out=new Array(n).fill(0);
 for(let f=0;f<n;f++){const a=Math.floor(f*win),b=Math.min(pcm.length,Math.floor((f+1)*win));let s=0;for(let i=a;i<b;i++)s+=pcm[i]*pcm[i];out[f]=b>a?Math.sqrt(s/(b-a)):0}
 const m=Math.max(...out);return m>0?out.map(v=>v/m):out}
export function montarTimeline(roteiro,duracoes,fps=30){const gap=6,cenas=[];let f=0;
 roteiro.cenas.forEach((c,i)=>{const fim=f+Math.round(duracoes[i]*fps);cenas.push({...c,inicio:f,fim});f=fim+gap});
 const c0=roteiro.cenas[0],loop={personagem:c0.personagem,expressao:c0.expressao,cenario:c0.cenario,inicio:f,fim:f+18};
 return {fps,gap,cenas,loop,totalFrames:loop.fim}}
// Efeitos sonoros automáticos: whoosh na troca de cenário, boing no choque, pop na estrela, latido quando o Pipoca entra, risada depois de fala com risada.
export function eventosSfx(t){const ev=[];t.cenas.forEach((c,i)=>{const ant=t.cenas[i-1];
 if(ant&&ant.cenario!==c.cenario)ev.push({sfx:'whoosh',frame:Math.max(0,c.inicio-t.gap),vol:0.7});
 if(c.expressao==='choque')ev.push({sfx:'boing',frame:c.inicio,vol:0.6});
 if(c.expressao==='estrela')ev.push({sfx:'pop',frame:c.inicio,vol:0.7});
 if(c.personagem==='pipoca'&&(!ant||ant.personagem!=='pipoca'))ev.push({sfx:'latido',frame:Math.max(0,c.inicio-8),vol:0.5});
 for(const s of c.sfx||[])ev.push({sfx:s,frame:i===0?Math.max(0,c.inicio-10):c.inicio+5,vol:0.8});
 if(c.expressao==='risada')ev.push({sfx:'risada',frame:Math.max(c.inicio,c.fim-20),vol:0.35})});
 return ev}
