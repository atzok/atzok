// Exporta proposta.html em PDF A4 e gera PNG de cada página pra conferência.
// Uso: node render.js <saida-dir>
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const out = path.resolve(process.argv[2] || 'out'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'proposta.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  // checagem de transbordo: algum elemento passa da página?
  const over = await p.evaluate(() => [...document.querySelectorAll('section.pg')].map((s, i) => {
    const r = s.getBoundingClientRect(); const bad = [];
    s.querySelectorAll('*').forEach(e => { const q = e.getBoundingClientRect(); if (q.width && (q.bottom > r.bottom + 0.5 || q.right > r.right + 0.5)) bad.push(e.tagName + (e.className ? '.' + e.className : '') + ':' + (e.textContent || '').trim().slice(0, 30)); });
    if (s.scrollHeight > s.clientHeight + 1) bad.push('scroll ' + s.scrollHeight + '>' + s.clientHeight);
    return { pagina: i + 1, problemas: bad.slice(0, 5) };
  }));
  console.log(JSON.stringify(over.filter(o => o.problemas.length)));
  await p.pdf({ path: path.join(out, 'Lhama Sessions – Proposta 2027.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
  await b.close();
  console.log('pdf ok');
})();
