// Caneta azul: traços à mão gerados com semente fixa (sempre iguais), em vetor.
const NS = "http://www.w3.org/2000/svg";
export const rng = (s) => () => { s = (s + 0x6d2b79f5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const f1 = (n) => n.toFixed(1);
const suave = (p) => { let d = `M${f1(p[0][0])} ${f1(p[0][1])}`;
  for (let i = 0; i < p.length - 1; i++) { const a = p[i - 1] || p[i], b = p[i], c = p[i + 1], e = p[i + 2] || c;
    d += ` C${f1(b[0] + (c[0] - a[0]) / 6)} ${f1(b[1] + (c[1] - a[1]) / 6)} ${f1(c[0] - (e[0] - b[0]) / 6)} ${f1(c[1] - (e[1] - b[1]) / 6)} ${f1(c[0])} ${f1(c[1])}`; }
  return d; };
const reta = (p) => "M" + p.map((q) => f1(q[0]) + " " + f1(q[1])).join(" L");

export function camada(el, tras = false) {
  const s = document.createElementNS(NS, "svg"); s.setAttribute("class", "caneta" + (tras ? " tras" : "")); s.setAttribute("aria-hidden", "true");
  const r = el.getBoundingClientRect(); s.setAttribute("viewBox", `0 0 ${r.width} ${r.height}`); el.appendChild(s); return s;
}
export let W = 5;
export const espessura = (w) => { W = w; };
function traco(svg, d, w = W, cheio = false) {
  const p = document.createElementNS(NS, "path"); p.setAttribute("d", d); p.setAttribute("stroke-width", w); p.setAttribute("pathLength", "1");
  if (cheio) p.classList.add("cheio"); svg.appendChild(p); return p;
}
export const caixa = (base, r) => { const a = base.getBoundingClientRect(); const x = r.left - a.left, y = r.top - a.top; return { x, y, w: r.width, h: r.height, cx: x + r.width / 2, cy: y + r.height / 2 }; };
export const de = (base, el) => caixa(base, el.getBoundingClientRect());
export const doTexto = (base, el) => { const r = document.createRange(); r.selectNodeContents(el); return caixa(base, r.getBoundingClientRect()); };

export function laco(svg, b, padX, padY, seed) {
  const r = rng(seed), pts = [], N = 44, volta = 2 * Math.PI + 0.55, a0 = -2.3 + r() * 0.4;
  for (let i = 0; i <= N; i++) { const t = a0 + (volta * i) / N, m = 1 + 0.035 * Math.sin(3 * t + seed) + (0.07 * i) / N;
    pts.push([b.cx + Math.cos(t) * (b.w / 2 + padX) * m + (r() - 0.5) * 2, b.cy + Math.sin(t) * (b.h / 2 + padY) * m + (r() - 0.5) * 2]); }
  return traco(svg, suave(pts));
}
export function estrela(svg, cx, cy, ro, ri, n, seed, rot = -Math.PI / 2, sy = 1, w = W + 1) {
  const r = rng(seed), pts = [];
  for (let i = 0; i <= 2 * n + 1; i++) { const j = i % (2 * n), a = rot + (Math.PI * j) / n + (r() - 0.5) * 0.16, rr = (j % 2 ? ri : ro) * (0.84 + r() * 0.3);
    pts.push([cx + Math.cos(a) * rr, cy + Math.sin(a) * rr * sy]); }
  return traco(svg, reta(pts), w);
}
export function zigue(svg, x, y, w, h, n, seed) {
  const r = rng(seed), pts = [];
  for (let i = 0; i <= n; i++) { const alto = i % 2, u = i / n;
    pts.push([x + w * u + (r() - 0.5) * (w / n) * 0.5, y - (alto ? h * (0.45 + r() * 0.55) * (0.45 + u * 0.7) : r() * h * 0.12)]); }
  return traco(svg, reta(pts), W + 1);
}
export function sublinha(svg, x1, x2, y, seed) {
  const r = rng(seed), pts = [], N = 6;
  for (let i = 0; i <= N; i++) pts.push([x1 + ((x2 - x1) * i) / N, y + (r() - 0.5) * 8 + i * 1.5]);
  pts.push([x2 - 24, y + 16]);
  for (let i = N - 1; i >= 1; i--) pts.push([x1 + ((x2 - x1) * i) / N + 12, y + 20 + (r() - 0.5) * 8]);
  return traco(svg, suave(pts));
}
const oval = (cx, cy, rx, ry, r, volta = 2 * Math.PI) => { const pts = [], N = 30, a0 = r() * 6.28;
  for (let i = 0; i <= N; i++) { const t = a0 + (volta * i) / N, m = 1 + (r() - 0.5) * 0.05; pts.push([cx + Math.cos(t) * rx * m, cy + Math.sin(t) * ry * m]); }
  return pts; };
export function caixaSom(svg, x, y, w, h, prof, seed) {
  const r = rng(seed), j = (q) => (r() - 0.5) * q, dx = prof, dy = -prof * 0.55;
  const A = [x + j(5), y + j(5)], B = [x + w + j(5), y + j(5)], C = [x + w + j(5), y + h + j(5)], D = [x + j(5), y + h + j(5)];
  const A2 = [A[0] + dx, A[1] + dy], B2 = [B[0] + dx, B[1] + dy], C2 = [C[0] + dx, C[1] + dy];
  const g = document.createElementNS(NS, "g"); svg.appendChild(g);
  traco(g, reta([[A[0] - 6, A[1] + 3], B, C, D, A, [A[0] + 10, A[1]]])); traco(g, reta([A, A2, B2, C2, C])); traco(g, reta([B, B2]), W - 1);
  const cx = x + w / 2;
  for (const [fy, fr] of [[0.3, 0.32], [0.7, 0.35]]) { const rx = w * fr, ry = rx * 1.28, cy = y + h * fy;
    const cone = traco(g, suave(oval(cx + j(3), cy, rx, ry, r)) + " Z", 3, true); cone.classList.add("cone"); traco(g, suave(oval(cx, cy, rx + 9, ry + 10, r, 2 * Math.PI + 0.4)), W - 1); }
  traco(g, suave(oval(cx, y + h * 0.075, w * 0.06, w * 0.06, r)) + " Z", 3, true);
  return g;
}
