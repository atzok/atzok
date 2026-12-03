// Renderiza anim.html quadro a quadro (30 fps) em JPEG.
// Uso (na raiz do repo, com `python3 -m http.server 8765` rodando):
//   node producao/reels/2026-12-04-app/04-video/3d/render.cjs <pasta-saida> [paginas=3] [timing.json relativo] [de] [ate]
// Depois: ffmpeg -framerate 30 -i <pasta>/f%05d.jpg ...
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const [saida, nPag = '3', timing = '', de = '', ate = ''] = process.argv.slice(2);
const FPS = 30;
(async () => {
  fs.mkdirSync(saida, { recursive: true });
  const b = await chromium.launch();
  const url = 'http://localhost:8765/producao/reels/2026-12-04-app/04-video/3d/anim.html' + (timing ? `?timing=${encodeURIComponent(timing)}` : '');
  const abre = async () => { const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    p.on('pageerror', e => console.log('erro', e.message)); await p.goto(url);
    await p.waitForFunction('window.PRONTO === true', null, { timeout: 120000 }); return p; };
  const p0 = await abre(); const dur = await p0.evaluate('window.DUR');
  const total = Math.round(dur * FPS); const i0 = de ? +de : 0, i1 = ate ? +ate : total;
  const pags = [p0]; for (let k = 1; k < +nPag; k++) pags.push(await abre());
  let prox = i0, feitos = 0; const t0 = Date.now();
  await Promise.all(pags.map(async p => { while (prox < i1) { const i = prox++;
    await p.evaluate(t => window.renderAt(t), i / FPS);
    await p.screenshot({ path: path.join(saida, `f${String(i).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 92 });
    if (++feitos % 100 === 0) console.log(feitos, '/', i1 - i0, ((Date.now() - t0) / 1000).toFixed(0) + 's'); } }));
  await b.close(); console.log('ok', i1 - i0, 'quadros');
})();
