// Tira os quadros de estilo 3D (cena.html?cena=1..5) em PNG 1080x1920.
// Uso: na raiz do repositório, sirva os arquivos (python3 -m http.server 8765) e rode:
//   node producao/reels/2026-12-04-app/04-video/3d/quadros.cjs
const path = require('path');
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const n of [1, 2, 3, 4, 5]) {
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    p.on('pageerror', e => console.log('cena', n, e.message));
    p.on('console', m => { if (m.type() === 'error') console.log('cena', n, m.text()); });
    await p.goto(`http://localhost:8765/producao/reels/2026-12-04-app/04-video/3d/cena.html?cena=${n}`);
    await p.waitForFunction('window.PRONTO === true', null, { timeout: 60000 }).catch(() => console.log('timeout', n));
    await p.screenshot({ path: path.join(__dirname, `quadro-${n}.png`) });
    await p.close();
  }
  await b.close();
})();
