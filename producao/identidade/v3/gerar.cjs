// Gera as peças da identidade v3. Uso: node producao/identidade/v3/gerar.cjs
// Capa com outro título: node gerar.cjs capa "Título|com [bloco]|em linhas" "Nº 04 · Claude" "subtítulo" saida.png
const path = require('path'); const { chromium } = require('playwright');
const D = __dirname, F = 'file://' + path.join(D, 'fonte/pecas.html');
const PECAS = { perfil: 'perfil-azul.png', 'perfil-branco': 'perfil-branco.png', 'perfil-so-marca': 'perfil-so-marca.png',
  wordmark: 'wordmark-branco.png', capa: 'capa-modelo.png', assinatura: 'assinatura-reel.png', legenda: 'quadro-legenda.png' };
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage();
  const tira = async (p, saida, extra = '') => {
    await pg.goto(`${F}?p=${p}${extra}`); await pg.waitForFunction('window.PRONTO===true');
    const [w, h] = await pg.evaluate(() => [document.body.offsetWidth, document.body.offsetHeight]);
    await pg.setViewportSize({ width: w, height: h }); await pg.waitForTimeout(150);
    await pg.screenshot({ path: path.resolve(D, saida), omitBackground: p === 'wordmark' }); console.log(saida);
  };
  const [p, titulo, serie, sub, saida] = process.argv.slice(2);
  if (p) await tira(p, saida || `${p}.png`, (titulo ? `&titulo=${encodeURIComponent(titulo)}` : '') + (serie ? `&serie=${encodeURIComponent(serie)}` : '') + (sub ? `&sub=${encodeURIComponent(sub)}` : ''));
  else for (const [k, v] of Object.entries(PECAS)) await tira(k, v);
  await b.close();
})();
