// Renderiza HTML em PNG (e junta páginas em PDF) com o Chromium do Playwright.
// Uso:
//   node render_html.mjs png <entrada.html> <saida.png> <largura> <altura> [--transparente]
//   node render_html.mjs pdf <documento.html> <saida.pdf> <largura> <altura>
//   node render_html.mjs pngfull <entrada.html> <saida.png> <largura>   (página inteira, rolagem incluída)
// Espera document.fonts.ready antes de capturar.
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";
import path from "node:path";

const require = createRequire(import.meta.url);
let chromium;
try {
  ({ chromium } = require("playwright"));
} catch {
  ({ chromium } = require("/opt/node22/lib/node_modules/playwright"));
}

const [modo, ...args] = process.argv.slice(2);
const url = (p) => pathToFileURL(path.resolve(p)).href;

const browser = await chromium.launch();
try {
  if (modo === "png") {
    const [entrada, saida, w, h, flag] = args;
    const page = await browser.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 1 });
    await page.goto(url(entrada), { waitUntil: "load" });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(150);
    await page.screenshot({ path: saida, omitBackground: flag === "--transparente", clip: { x: 0, y: 0, width: +w, height: +h } });
    console.log("png", saida);
  } else if (modo === "pngfull") {
    const [entrada, saida, w] = args;
    const page = await browser.newPage({ viewport: { width: +w, height: 844 }, deviceScaleFactor: 1 });
    await page.goto(url(entrada), { waitUntil: "load" });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(150);
    await page.screenshot({ path: saida, fullPage: true });
    console.log("png", saida);
  } else if (modo === "pdf") {
    // Uma página HTML com várias <section class="pagina"> e @page { size: Wpx Hpx; margin: 0 }.
    const [entrada, saida, w, h] = args;
    const page = await browser.newPage({ viewport: { width: +w, height: +h } });
    await page.goto(url(entrada), { waitUntil: "load" });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(150);
    await page.pdf({ path: saida, width: `${w}px`, height: `${h}px`, printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
    console.log("pdf", saida);
  } else {
    console.error("modo desconhecido:", modo);
    process.exit(2);
  }
} finally {
  await browser.close();
}
