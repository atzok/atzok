// Roteiro: prompt para a IA gratuita, extração e validação do JSON.
import {execFile} from 'node:child_process';import {fileURLToPath} from 'node:url';
export const PERSONAGENS=['caetano','mae','duda','vovo','pipoca'];
export const EXPRESSOES=['normal','choque','risada','choro','raiva','estrela','duvida','medo','pensando','convencido'];
export const GANCHO=['choque','estrela','duvida','medo','raiva','convencido','pensando'];
export const OBJETOS=['bolo','presente','bola','livro','celular','pizza','planta','controle','mochila','balao','panela','tv'];
export const CENARIOS=['rua','sala','cozinha','quarto','parque','escola','ciclo','luz','gelo','tempestade','praia','rochas','rio','evapora','sal','terra','giro','praiaNoite','corte','pressao','garrafa','lava'];
const MARCAS=/roblox|minecraft|fortnite|free ?fire|youtube|tiktok|disney|pok[eé]mon|smurf|mario|sonic|barbie|marvel|netflix/i;
const IA=fileURLToPath(new URL('../../tools/ia.sh',import.meta.url));

export function promptRoteiro(tema){return `Você é roteirista de YouTube Shorts de humor de família, em português do Brasil, para público geral (crianças também assistem: conteúdo leve e limpo).
Tema: "${tema}"
Elenco (use só estes ids): caetano (Caê, 7 anos, curioso, protagonista), mae (Mamãe Lu), duda (irmã de 13 anos), vovo (Vovó Zizi), pipoca (cachorro, só late ou faz sons).
Responda SOMENTE com um JSON válido, sem texto antes ou depois, neste formato:
{"tema":"...","titulo":"...","capa":{"linha1":"...","linha2":"...","personagem":"<id>","expressao":"choque|estrela"},"cenas":[{"personagem":"<id>","expressao":"<expressao>","cenario":"<cenario>","fala":"..."}],"comentario":"<UMA palavra>"}
Regras:
- titulo: no máximo 50 caracteres, começa com "E se", "Quem" ou com a ideia, uma palavra em MAIÚSCULA, sem hashtag.
- capa: duas linhas curtas em MAIÚSCULAS.
- 8 a 10 cenas; cada fala entre 45 e 90 caracteres; a soma de todas as falas entre 450 e 700 caracteres (30 a 50 segundos falados).
- expressao: ${EXPRESSOES.join(', ')}. A PRIMEIRA cena tem uma reação forte (${GANCHO.join(", ")}), variando de vídeo para vídeo, e já é o gancho.
- cenario: ${CENARIOS.join(', ')}.
- A última fala começa com "Comenta" e pede um comentário de UMA palavra (a mesma de "comentario").
- Falas em letras normais (não tudo em maiúsculas), naturais, como uma família brasileira fala, com começo, virada e final engraçado que faça sentido.
- A última fala segue o modelo: "Comenta <PALAVRA> se ...!".
- Nunca peça para se inscrever. Nunca cite marcas (jogos, apps, empresas). História com virada engraçada.`}

export function extrairJSON(t){const i=String(t).indexOf('{'),j=String(t).lastIndexOf('}');
 if(i<0||j<i)throw new Error('JSON inválido');try{return JSON.parse(t.slice(i,j+1))}catch{throw new Error('JSON inválido')}}

export function validarRoteiro(r){const p=[];const t=r?.titulo||'';
 if(!t)p.push('falta titulo');if(t.length>50)p.push(`titulo com ${t.length} caracteres (máx 50)`);if(t.includes('#'))p.push('titulo com hashtag');
 const textos=[t,r?.capa?.linha1,r?.capa?.linha2,...(r?.cenas||[]).map(c=>c.fala)].join(' ');
 if(MARCAS.test(textos))p.push('cita marca de terceiros');
 if(/inscrev/i.test(textos))p.push('pede inscrição');
 if(!Array.isArray(r?.cenas)||!r.cenas.length){p.push('sem cenas');return p}
 r.cenas.forEach((c,i)=>{if(!PERSONAGENS.includes(c.personagem))p.push(`cena ${i+1}: personagem desconhecido "${c.personagem}"`);
  if(!EXPRESSOES.includes(c.expressao))p.push(`cena ${i+1}: expressão desconhecida "${c.expressao}"`);
  if(!CENARIOS.includes(c.cenario))p.push(`cena ${i+1}: cenário desconhecido "${c.cenario}"`);
  for(const o of c.objetos||[])if(!OBJETOS.includes(o))p.push(`cena ${i+1}: objeto desconhecido "${o}"`);
  if(!c.fala)p.push(`cena ${i+1}: sem fala`);if((c.fala||'').length>120)p.push(`cena ${i+1}: fala com ${c.fala.length} caracteres (máx 120)`)});
 const cp=r.capa||{};if(!cp.linha1||!cp.linha2)p.push('capa precisa de linha1 e linha2');if(!PERSONAGENS.includes(cp.personagem))p.push(`capa: personagem desconhecido "${cp.personagem}"`);if(!GANCHO.includes(cp.expressao))p.push('capa: expressão precisa ser uma reação forte');
 const total=r.cenas.reduce((n,c)=>n+(c.fala||'').length,0);
 if(total<400)p.push(`falas somam ${total} caracteres (mín 400, cerca de 30 s)`);if(total>750)p.push(`falas somam ${total} caracteres (máx 750, cerca de 50 s)`);
 if(!GANCHO.includes(r.cenas[0].expressao))p.push('primeira cena precisa de uma reação forte ('+GANCHO.join(', ')+')');
 if(!/^comenta/i.test(r.cenas.at(-1).fala||''))p.push('última fala precisa começar com "Comenta"');
 return p}

export const chamarIA=(prompt)=>new Promise((ok,err)=>execFile(IA,[prompt],{timeout:240000,maxBuffer:1e7},(e,out)=>e?err(e):ok(out)));

export async function gerarRoteiro(tema,ia=chamarIA){let prompt=promptRoteiro(tema),ultimo;
 for(let t=0;t<2;t++){try{const r=extrairJSON(await ia(prompt));const p=validarRoteiro(r);if(!p.length)return r;ultimo=p.join('; ')}catch(e){ultimo=e.message}
  prompt=promptRoteiro(tema)+`\nSua resposta anterior tinha problemas: ${ultimo}. Corrija e responda só com o JSON.`}
 throw new Error('Roteiro inválido depois de 2 tentativas: '+ultimo)}
