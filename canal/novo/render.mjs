// Uso: node render.mjs [cenas...] [--rapido] -> estaticos/NN-nome.png (1080x1920)
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
const aqui = import.meta.dirname, nomes = { 1: '01-fantasma-certidao', 2: '02-lobisomem-3x4', 3: '03-nivaldo-e-jessica', 4: '04-senha-0000' };
const a = process.argv.slice(2), rapido = a.includes('--rapido'), cenas = a.filter(x => nomes[x]); if (!cenas.length) cenas.push(...Object.keys(nomes));
const srv = http.createServer((q, s) => { const f = path.join(aqui, path.normalize(decodeURIComponent(q.url.split('?')[0]))); fs.readFile(f, (e, d) => { s.writeHead(e ? 404 : 200, { 'content-type': f.endsWith('.js') ? 'text/javascript' : 'text/html' }); s.end(d); }); }).listen(0, '127.0.0.1');
await new Promise(r => srv.once('listening', r)); fs.mkdirSync(path.join(aqui, 'estaticos'), { recursive: true });
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
await Promise.all(cenas.map(async c => { const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 }); if (rapido) await p.setViewportSize({ width: 540, height: 960 });
  p.on('pageerror', e => console.log(c, 'ERRO', e.message)); p.on('console', m => m.type() === 'error' && console.log(c, m.text().slice(0, 300)));
  await p.goto(`http://127.0.0.1:${srv.address().port}/cena.html?cena=${c}`); try { await p.waitForFunction('window.pronto', null, { timeout: 150000 }); const u = await p.evaluate(() => document.querySelector('canvas').toDataURL('image/png')); const f = path.join(rapido ? (process.env.SAIDA || '/tmp') : path.join(aqui, 'estaticos'), nomes[c] + '.png'); fs.writeFileSync(f, Buffer.from(u.split(',')[1], 'base64')); console.log(f); } catch (e) { console.log(c, e.message.slice(0, 200)); } }));
await b.close(); srv.close();
