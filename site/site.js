(() => {
  document.documentElement.classList.add("js");
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduz = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* menu do celular */
  const botaoMenu = $(".topo-menu"), menu = $("#menu");
  const fecharMenu = () => { menu.classList.remove("aberto"); botaoMenu.setAttribute("aria-expanded", "false"); $(".sr", botaoMenu).textContent = "Abrir menu"; document.body.classList.remove("menu-aberto"); };
  botaoMenu.addEventListener("click", () => {
    const abrir = !menu.classList.contains("aberto");
    menu.classList.toggle("aberto", abrir); botaoMenu.setAttribute("aria-expanded", String(abrir));
    $(".sr", botaoMenu).textContent = abrir ? "Fechar menu" : "Abrir menu"; document.body.classList.toggle("menu-aberto", abrir);
  });
  $$("a", menu).forEach((a) => a.addEventListener("click", fecharMenu));
  addEventListener("keydown", (e) => { if (e.key === "Escape" && menu.classList.contains("aberto")) { fecharMenu(); botaoMenu.focus(); } });

  /* link da seção atual no topo */
  const links = $$('.topo-nav a[href^="#"]:not(.botao)');
  const vigia = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    links.forEach((a) => a.classList.toggle("ativo", a.getAttribute("href") === "#" + e.target.id));
  }), { rootMargin: "-45% 0px -50% 0px" });
  $$("main > section[id]").forEach((s) => vigia.observe(s));

  /* agenda: some o que já passou */
  const hoje = new Date(); hoje.setHours(0, 0, 0, 0);
  $$("#datas li").forEach((li) => { if (new Date(li.dataset.dia + "T23:59:59") < hoje) li.classList.add("passou"); });

  /* players: o embed só carrega no clique */
  $$(".player-tela").forEach((tela) => {
    $(".play", tela).addEventListener("click", () => {
      const f = document.createElement("iframe");
      f.src = tela.dataset.embed; f.title = tela.dataset.titulo; f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen"; f.loading = "lazy";
      tela.replaceChildren(f); f.focus();
    });
  });

  /* copiar email */
  const aviso = $("#aviso"); let tAviso;
  const avisar = (txt) => { aviso.textContent = txt; aviso.classList.add("mostra"); clearTimeout(tAviso); tAviso = setTimeout(() => aviso.classList.remove("mostra"), 2200); };
  $("#copiar").addEventListener("click", async (e) => {
    const txt = e.currentTarget.dataset.texto;
    try { await navigator.clipboard.writeText(txt); avisar("Email copiado"); }
    catch { avisar(txt); }
  });

  /* caneta azul: traços gerados com semente fixa, redesenhados a cada tamanho de tela */
  const NS = "http://www.w3.org/2000/svg";
  const rng = (s) => () => { s = (s + 0x6d2b79f5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const f1 = (n) => n.toFixed(1);
  const suave = (p) => { let d = `M${f1(p[0][0])} ${f1(p[0][1])}`;
    for (let i = 0; i < p.length - 1; i++) { const a = p[i - 1] || p[i], b = p[i], c = p[i + 1], e = p[i + 2] || c;
      d += ` C${f1(b[0] + (c[0] - a[0]) / 6)} ${f1(b[1] + (c[1] - a[1]) / 6)} ${f1(c[0] - (e[0] - b[0]) / 6)} ${f1(c[1] - (e[1] - b[1]) / 6)} ${f1(c[0])} ${f1(c[1])}`; }
    return d; };
  const reta = (p) => "M" + p.map((q) => f1(q[0]) + " " + f1(q[1])).join(" L");
  let W = 5;
  function camada(el, frente) { const s = document.createElementNS(NS, "svg"); s.setAttribute("class", "caneta" + (frente ? " frente" : "")); s.setAttribute("aria-hidden", "true");
    const r = el.getBoundingClientRect(); s.setAttribute("viewBox", `0 0 ${r.width} ${r.height}`); el.appendChild(s); return s; }
  function traco(svg, d, w = W, cheio = false) { const p = document.createElementNS(NS, "path"); p.setAttribute("d", d); p.setAttribute("stroke-width", w); p.setAttribute("pathLength", "1"); if (cheio) p.classList.add("cheio"); svg.appendChild(p); }
  const caixa = (base, r) => { const a = base.getBoundingClientRect(); const x = r.left - a.left, y = r.top - a.top; return { x, y, w: r.width, h: r.height, cx: x + r.width / 2, cy: y + r.height / 2 }; };
  const de = (base, el) => caixa(base, el.getBoundingClientRect());
  const doTexto = (base, el) => { const r = document.createRange(); r.selectNodeContents(el); return caixa(base, r.getBoundingClientRect()); };

  function aneis(svg, cx, cy, rx, ry, n, px, py, seed, limiteY) {
    const r = rng(seed), ph = [r() * 6.28, r() * 6.28, r() * 6.28], ini = r() * 6.28;
    for (let k = 0; k < n; k++) {
      const amp = 0.032 + k * 0.012, pts = [], N = 72, volta = 2 * Math.PI + 0.3 + r() * 0.25, a0 = ini + k * 0.9, RX = rx + k * px, RY = ry + k * py;
      for (let i = 0; i <= N; i++) { const t = a0 + (volta * i) / N;
        const m = 1 + amp * (0.9 * Math.sin(2 * t + ph[0]) + 0.6 * Math.sin(3 * t + ph[1]) + 0.35 * Math.sin(5 * t + ph[2] + k * 0.4)) + (0.03 * i) / N;
        pts.push([cx + Math.cos(t) * RX * m + (r() - 0.5) * 2, cy + Math.sin(t) * RY * m + (r() - 0.5) * 2]); }
      const baixo = Math.max(...pts.map((q) => q[1]));
      if (baixo > limiteY) { const e = (limiteY - cy) / (baixo - cy); pts.forEach((q) => { if (q[1] > cy) q[1] = cy + (q[1] - cy) * e; }); }
      traco(svg, suave(pts));
    }
  }
  function estrela(svg, cx, cy, ro, ri, n, seed, rot, sy = 1, w = W + 1) {
    const r = rng(seed), pts = [];
    for (let i = 0; i <= 2 * n + 1; i++) { const j = i % (2 * n), a = rot + (Math.PI * j) / n + (r() - 0.5) * 0.16, rr = (j % 2 ? ri : ro) * (0.84 + r() * 0.3);
      pts.push([cx + Math.cos(a) * rr, cy + Math.sin(a) * rr * sy]); }
    traco(svg, reta(pts), w);
  }
  function zigue(svg, x, y, w, h, n, seed) {
    const r = rng(seed), pts = [];
    for (let i = 0; i <= n; i++) { const alto = i % 2, u = i / n;
      pts.push([x + w * u + (r() - 0.5) * (w / n) * 0.5, y - (alto ? h * (0.45 + r() * 0.55) * (0.45 + u * 0.7) : r() * h * 0.12)]); }
    traco(svg, reta(pts), W + 1);
  }
  function laco(svg, b, padX, padY, seed) {
    const r = rng(seed), pts = [], N = 44, volta = 2 * Math.PI + 0.55, a0 = -2.3 + r() * 0.4;
    for (let i = 0; i <= N; i++) { const t = a0 + (volta * i) / N, m = 1 + 0.035 * Math.sin(3 * t + seed) + (0.07 * i) / N;
      pts.push([b.cx + Math.cos(t) * (b.w / 2 + padX) * m + (r() - 0.5) * 2, b.cy + Math.sin(t) * (b.h / 2 + padY) * m + (r() - 0.5) * 2]); }
    traco(svg, suave(pts));
  }
  function sublinha(svg, x1, x2, y, seed) {
    const r = rng(seed), pts = [], N = 6;
    for (let i = 0; i <= N; i++) pts.push([x1 + ((x2 - x1) * i) / N, y + (r() - 0.5) * 8 + i * 1.5]);
    pts.push([x2 - 24, y + 16]);
    for (let i = N - 1; i >= 1; i--) pts.push([x1 + ((x2 - x1) * i) / N + 12, y + 20 + (r() - 0.5) * 8]);
    traco(svg, suave(pts));
  }
  const oval = (cx, cy, rx, ry, r, volta = 2 * Math.PI) => { const pts = [], N = 30, a0 = r() * 6.28;
    for (let i = 0; i <= N; i++) { const t = a0 + (volta * i) / N, m = 1 + (r() - 0.5) * 0.05; pts.push([cx + Math.cos(t) * rx * m, cy + Math.sin(t) * ry * m]); }
    return pts; };
  function caixaSom(svg, x, y, w, h, prof, seed) {
    const r = rng(seed), j = (q) => (r() - 0.5) * q, dx = prof, dy = -prof * 0.55;
    const A = [x + j(5), y + j(5)], B = [x + w + j(5), y + j(5)], C = [x + w + j(5), y + h + j(5)], D = [x + j(5), y + h + j(5)];
    const A2 = [A[0] + dx, A[1] + dy], B2 = [B[0] + dx, B[1] + dy], C2 = [C[0] + dx, C[1] + dy];
    traco(svg, reta([[A[0] - 6, A[1] + 3], B, C, D, A, [A[0] + 10, A[1]]]));
    traco(svg, reta([A, A2, B2, C2, C])); traco(svg, reta([B, B2]), W - 1);
    const cx = x + w / 2;
    for (const [fy, fr] of [[0.3, 0.32], [0.7, 0.35]]) { const rx = w * fr, ry = rx * 1.28, cy = y + h * fy;
      traco(svg, suave(oval(cx + j(3), cy, rx, ry, r)) + " Z", 3, true); traco(svg, suave(oval(cx, cy, rx + 9, ry + 10, r, 2 * Math.PI + 0.4)), W - 1); }
    traco(svg, suave(oval(cx, y + h * 0.075, w * 0.06, w * 0.06, r)) + " Z", 3, true);
  }
  function ondas(svg, cx, cy, r0, n, passo, a0, a1, seed) {
    const r = rng(seed);
    for (let k = 0; k < n; k++) { const R = r0 + k * passo, pts = [];
      for (let i = 0; i <= 14; i++) { const t = a0 + ((a1 - a0) * i) / 14, m = 1 + (r() - 0.5) * 0.04; pts.push([cx + Math.cos(t) * R * m, cy + Math.sin(t) * R * m]); }
      traco(svg, suave(pts)); }
  }

  const desenhos = {
    capa(el) { const b = de(el, $(".capa-logo", el)), teto = de(el, $(".capa-base", el)).y - 28, cy = b.cy - b.h * 0.16;
      aneis(camada(el), b.cx, cy, b.w * 0.82, (b.y + b.h - cy) * 1.14, 4, b.w * 0.15, b.w * 0.07, 11, teto);
      if (innerWidth >= 860) { const fr = camada(el, true), f = doTexto(el, $(".capa-fato b", el)); estrela(fr, f.x + f.w + 16, f.y - 10, 18, 8, 5, 12, -Math.PI / 2, 1, W - 1); } },
    agenda(el) { const li = $(".destaque .onde", el); if (li.offsetParent) laco(camada(el, true), doTexto(el, li), innerWidth < 600 ? 10 : 26, innerWidth < 600 ? 5 : 8, 21); },
    bio(el) { const fr = camada(el, true), h = doTexto(el, $("h2", el)), g = doTexto(el, $(".grifo", el));
      estrela(fr, h.x + h.w + 48, h.y + 24, 38, 16, 5, 21, -Math.PI / 2); sublinha(fr, g.x - 4, g.x + g.w + 6, g.y + g.h + 2, 24); },
    sets(el) { const fr = camada(el, true); $$(".player-tela", el).forEach((t, i) => { const b = de(el, t), s = Math.min(1, b.w / 700); zigue(fr, b.x + b.w - 240 * s - 16, b.y + 120 * s, 210 * s, 110 * s, 7, 35 + i); }); },
    lancamentos(el) { const capas = $$(".disco img", el); if (capas.length < 3) return; const c = de(el, capas[1]), c0 = de(el, capas[0]), c2 = de(el, capas[2]);
      if (c.y - c0.y < 10 && c2.y - c.y < 10) estrela(camada(el), c.cx, c.cy - c.h * 0.03, c.w * 0.8, c.w * 0.54, 9, 41, 0, 0.72);
      else estrela(camada(el), c.cx, c.cy, c.w * 0.62, c.w * 0.5, 9, 41, 0.2);
      const fr = camada(el, true); estrela(fr, c0.x - 6, c0.y + 4, 34, 8, 4, 42, 0.1, 1, W - 1); estrela(fr, c2.x + c2.w + 4, c2.y + 2, 28, 7, 4, 43, 0.3, 1, W - 1); },
    pista(el) { const r = el.getBoundingClientRect(), fr = camada(el, true), s = Math.min(1, r.width / 760);
      zigue(fr, 30 * s, r.height - 230 * s, 200 * s, 130 * s, 7, 51); zigue(fr, r.width - 240 * s, r.height - 280 * s, 200 * s, 150 * s, 7, 52);
      ondas(fr, r.width * 0.42, r.height * 0.12, 80 * s, 3, 42 * s, -0.62, 0.62, 53); },
    palcos(el) { const fr = camada(el, true); laco(fr, doTexto(el, $(".up", el)), 26, 4, 61);
      const c = de(el, $(".caixas", el)), h = c.h, w = h * 0.36, x = c.x + c.w - w * 2.6 - 30; caixaSom(fr, x, c.y + 6, w, h - 12, w * 0.3, 62); caixaSom(fr, x + w * 1.4, c.y + h * 0.1, w * 0.95, h * 0.9 - 12, w * 0.28, 63); },
    booking(el) { const fr = camada(el, true), h = doTexto(el, $("h2", el)), e = doTexto(el, $("#email", el));
      estrela(fr, h.x + h.w + 44, h.y + 22, 34, 15, 5, 73, -Math.PI / 2); sublinha(fr, e.x - 6, e.x + e.w + 10, e.y + e.h + 8, 71); },
  };
  const zonas = $$("[data-caneta]");
  function desenharTudo() {
    W = innerWidth < 600 ? 4 : 5;
    zonas.forEach((z) => { $$(":scope > .caneta", z).forEach((s) => s.remove()); try { desenhos[z.dataset.caneta](z); } catch (err) { /* um traço que falha não derruba o resto */ } });
  }
  const olho = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("visto"); olho.unobserve(e.target); } }), { threshold: 0.3 });
  document.fonts.ready.then(() => {
    desenharTudo();
    zonas.forEach((z) => (reduz ? z.classList.add("visto") : olho.observe(z)));
    let t, largura = innerWidth; addEventListener("resize", () => { if (innerWidth === largura) return; largura = innerWidth; clearTimeout(t); t = setTimeout(desenharTudo, 150); });
  });
})();
