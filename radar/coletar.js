// Radar de clientes: coleta clínicas no Google Maps em volta de um ponto (a casa).
// Uso: node radar/coletar.js [saida.jsonl] [raioKm]
// Lê radar/config.json (casa, buscas). Grava uma linha JSON por resultado encontrado.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const cfg = JSON.parse(fs.readFileSync(path.join(__dirname, 'config.json'), 'utf8'));
const out = process.argv[2] || path.join(__dirname, 'dados', 'bruto.jsonl');
const raio = Number(process.argv[3] || cfg.raioColetaKm || 10);
fs.mkdirSync(path.dirname(out), { recursive: true });

// Pontos de busca: a casa e 4 pontos a ~55% do raio (N, S, L, O), para cobrir o círculo.
const { lat, lng } = cfg.casa;
const d = raio * 0.55;
const dLat = d / 111.0, dLng = d / (111.0 * Math.cos(lat * Math.PI / 180));
const centros = [[lat, lng], [lat + dLat, lng], [lat - dLat, lng], [lat, lng + dLng], [lat, lng - dLng]];

(async () => {
  const b = await chromium.launch();
  let total = 0;
  for (const [nicho, buscas] of Object.entries(cfg.buscas)) {
    for (const q of buscas) {
      for (const [la, ln] of centros) {
        const p = await b.newPage({ locale: 'pt-BR' });
        try {
          const url = 'https://www.google.com/maps/search/' + encodeURIComponent(q) + `/@${la.toFixed(5)},${ln.toFixed(5)},14z?hl=pt-BR`;
          await p.goto(url, { timeout: 60000 });
          await p.waitForTimeout(4500);
          const feed = await p.$('div[role=feed]');
          if (feed) {
            let prev = 0;
            for (let i = 0; i < 14; i++) {
              await feed.evaluate(e => e.scrollBy(0, 5000));
              await p.waitForTimeout(1400);
              const n = await p.$$eval('div[role=feed] a.hfpxzc', a => a.length);
              if (n === prev && i > 3) break;
              prev = n;
            }
          }
          const itens = await p.$$eval('div[role=feed] a.hfpxzc', as => as.map(a => {
            const card = a.parentElement;
            const r = card.querySelector('span[role=img]');
            return { nome: a.getAttribute('aria-label'), href: a.href, nota: r ? r.getAttribute('aria-label') : null, texto: card.innerText.replace(/\n+/g, ' | ') };
          }));
          for (const it of itens) fs.appendFileSync(out, JSON.stringify({ nicho, busca: q, ...it }) + '\n');
          total += itens.length;
          console.log(`${nicho} | ${q} | ${la.toFixed(3)},${ln.toFixed(3)} -> ${itens.length}`);
        } catch (e) {
          console.log(`erro ${q}: ${e.message.split('\n')[0]}`);
        }
        await p.close();
        await new Promise(r => setTimeout(r, 1500));
      }
    }
  }
  await b.close();
  console.log('total bruto', total, '->', out);
})();
