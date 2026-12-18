// Renderiza a camada de texto de um episódio (PNG transparente em 2x + caixas dos blocos).
// Uso: node titulo.js "query" saida.png   (ex.: "n=001&faixa=Trip Hopped&papel=%23F8F6EE&tinta=%23EC4745")
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  await p.goto("file://" + __dirname + "/titulo.html?" + process.argv[2]);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
  await p.screenshot({ path: process.argv[3], omitBackground: true });
  const caixas = await p.evaluate(() => [...document.querySelectorAll(".bloco")].map((el) => {
    const r = document.createRange(); r.selectNodeContents(el); const q = r.getBoundingClientRect();
    return [q.left, q.top, q.width, q.height]; }));
  require("fs").writeFileSync(process.argv[3].replace(/\.png$/, ".json"), JSON.stringify(caixas));
  console.log(JSON.stringify(caixas)); await b.close();
})();
