// Renderiza qualquer página com window.renderAt(t) e window.DUR quadro a quadro (30 fps, JPEG).
// Uso (servidor: python3 -m http.server 8765 na raiz): node producao/pipeline/render_quadros.cjs <url> <pasta-saida> [paginas=3] [de] [ate]
const fs = require('fs'), path = require('path'); const { chromium } = require('playwright');
const [url, saida, nPag = '3', de = '', ate = ''] = process.argv.slice(2); const FPS = 30;
(async () => {
  fs.mkdirSync(saida, { recursive: true }); const b = await chromium.launch();
  const abre = async () => { const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log('erro', e.message));
    await p.goto(url); await p.waitForFunction('window.PRONTO === true', null, { timeout: 120000 }); return p; };
  const p0 = await abre(); const total = Math.round((await p0.evaluate('window.DUR')) * FPS);
  const i0 = de ? +de : 0, i1 = ate ? +ate : total; const pags = [p0]; for (let k = 1; k < +nPag; k++) pags.push(await abre());
  let prox = i0;
  await Promise.all(pags.map(async p => { while (prox < i1) { const i = prox++; await p.evaluate(t => window.renderAt(t), i / FPS);
    await p.screenshot({ path: path.join(saida, `f${String(i).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 92 }); } }));
  await b.close(); console.log('ok', i1 - i0, 'quadros');
})();
