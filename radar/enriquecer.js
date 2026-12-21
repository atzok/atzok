// Radar de clientes: abre a página de cada clínica selecionada no Google Maps e anota
// site (e o tipo), telefone, endereço e se o perfil foi reivindicado.
// Uso: node radar/enriquecer.js [maxKm] [notaMinima] [limite]
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const R = __dirname;
const maxKm = Number(process.argv[2] || 10), notaMin = Number(process.argv[3] || 4.4), lim = Number(process.argv[4] || 400);
const { clinicas } = JSON.parse(fs.readFileSync(path.join(R, 'dados', 'clinicas.json'), 'utf8'));
const dp = path.join(R, 'dados', 'detalhes.json');
const det = fs.existsSync(dp) ? JSON.parse(fs.readFileSync(dp, 'utf8')) : {};

const tipo = (u) => {
  if (!u) return 'sem site';
  if (/instagram\.com|facebook\.com|wa\.me|whatsapp|linktr\.ee|bio\.site|beacons|taplink/i.test(u)) return 'só rede social';
  if (/sites\.google|wixsite|lovable\.app|canva\.site|my\.canva|webnode|godaddysites|doctoralia|meudoutor|agende|booksy|trinks/i.test(u)) return 'página simples';
  return 'site próprio';
};

(async () => {
  const alvo = clinicas.filter(c => c.km <= maxKm && !c.rede && (c.nota || 0) >= notaMin && !det[c.id]).slice(0, lim);
  console.log('a verificar:', alvo.length);
  const b = await chromium.launch();
  let n = 0;
  for (const c of alvo) {
    const p = await b.newPage({ locale: 'pt-BR' });
    try {
      await p.goto(c.link + '?hl=pt-BR', { timeout: 45000 });
      await p.waitForTimeout(3000);
      const info = await p.evaluate(() => {
        const t = document.body.innerText;
        const web = [...document.querySelectorAll('a[data-item-id=authority]')].map(a => a.href)[0] || '';
        const tel = [...document.querySelectorAll('button[data-item-id^=phone]')].map(x => x.getAttribute('data-item-id').replace('phone:tel:', ''))[0] || '';
        const end = [...document.querySelectorAll('button[data-item-id=address]')].map(x => x.innerText.trim())[0] || '';
        return { web, tel, end, reiv: !/Reivindicar esta empresa/.test(t) };
      });
      det[c.id] = { site: info.web, tipoSite: tipo(info.web), telefone: info.tel, endereco: info.end, reivindicado: info.reiv };
    } catch (e) {
      console.log('erro', c.nome, e.message.split('\n')[0]);
    }
    await p.close();
    if (++n % 20 === 0) { fs.writeFileSync(dp, JSON.stringify(det)); console.log(n, 'verificadas'); }
  }
  fs.writeFileSync(dp, JSON.stringify(det));
  await b.close();
  console.log('ok', n);
})();
