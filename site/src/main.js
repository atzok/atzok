import "./estilo.css";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { Draggable } from "gsap/Draggable";
import { InertiaPlugin } from "gsap/InertiaPlugin";
import { SplitText } from "gsap/SplitText";
import Lenis from "lenis";
import { camada, de, doTexto, laco, estrela, zigue, sublinha, caixaSom, espessura } from "./caneta.js";

gsap.registerPlugin(ScrollTrigger, Draggable, InertiaPlugin, SplitText);
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const reduz = matchMedia("(prefers-reduced-motion: reduce)").matches;
const fino = matchMedia("(hover: hover) and (pointer: fine)").matches;
const celular = () => innerWidth <= 860;

/* ——— rolagem suave ——— */
let lenis = null;
if (!reduz) {
  lenis = new Lenis({ lerp: 0.11, wheelMultiplier: 1 });
  lenis.on("scroll", ScrollTrigger.update);
  gsap.ticker.add((t) => lenis.raf(t * 1000));
  gsap.ticker.lagSmoothing(0);
}
const vel = () => (lenis ? lenis.velocity : 0);
$$('a[href^="#"]').forEach((a) => a.addEventListener("click", (e) => {
  const alvo = $(a.getAttribute("href")); if (!alvo) return;
  e.preventDefault(); fecharMenu();
  if (lenis) lenis.scrollTo(alvo, { offset: a.getAttribute("href") === "#inicio" ? 0 : -10, duration: 1.4 }); else alvo.scrollIntoView();
  history.replaceState(null, "", a.getAttribute("href"));
}));

/* ——— menu ——— */
const botaoMenu = $(".nav-menu"), menu = $("#menu");
function fecharMenu() { menu.classList.remove("aberto"); botaoMenu.setAttribute("aria-expanded", "false"); $(".sr", botaoMenu).textContent = "Abrir menu"; document.body.classList.remove("menu-aberto"); lenis?.start(); }
botaoMenu.addEventListener("click", () => {
  const abrir = !menu.classList.contains("aberto");
  if (!abrir) return fecharMenu();
  menu.classList.add("aberto"); botaoMenu.setAttribute("aria-expanded", "true"); $(".sr", botaoMenu).textContent = "Fechar menu"; document.body.classList.add("menu-aberto"); lenis?.stop();
  if (!reduz) gsap.from($$("a", menu), { yPercent: 60, opacity: 0, stagger: 0.04, duration: 0.6, ease: "expo.out" });
});
addEventListener("keydown", (e) => { if (e.key === "Escape" && menu.classList.contains("aberto")) { fecharMenu(); botaoMenu.focus(); } });
const linksNav = $$(".nav-links a");
$$("main > section[id]").forEach((s) => ScrollTrigger.create({ trigger: s, start: "top 50%", end: "bottom 50%",
  onToggle: (st) => st.isActive && linksNav.forEach((a) => a.classList.toggle("ativo", a.getAttribute("href") === "#" + s.id)) }));

/* ——— aviso ——— */
const aviso = $("#aviso"); let tAviso;
const avisar = (txt) => { aviso.textContent = txt; aviso.classList.add("mostra"); clearTimeout(tAviso); tAviso = setTimeout(() => aviso.classList.remove("mostra"), 2400); };

/* ——— agenda: some o que passou; a próxima data vai para a capa ——— */
const hoje = new Date(); hoje.setHours(0, 0, 0, 0);
const futuras = $$("#datas li").filter((li) => { const passou = new Date(li.dataset.dia + "T23:59:59") < hoje; li.classList.toggle("passou", passou); return !passou; });
if (futuras[0]) { const li = futuras[0]; $("#proxima").innerHTML = `<span>Próxima data</span><b>${$("time", li).textContent}</b> ${$(".d-onde", li).textContent}`; }

/* ——— capa: faixa com o logo ——— */
const faixa = $("#faixa");
for (let i = 0; i < 8; i++) { const im = new Image(); im.src = "fotos/wordmark-preto.png"; im.alt = ""; im.width = 1200; im.height = 986; faixa.appendChild(im); }
let faixaX = 0, capaVisivel = true;
ScrollTrigger.create({ trigger: ".capa", start: "top bottom", end: "bottom top", onToggle: (st) => (capaVisivel = st.isActive) });
// o player aparece quando a pessoa sai da capa (ou assim que algo toca)
ScrollTrigger.create({ trigger: ".capa", start: "top top", end: "55% top", onToggle: (st) => $("#player").classList.toggle("esconde", st.isActive && !document.body.classList.contains("tocando")) });

/* ——— letreiros dos palcos ——— */
const letreiros = $$(".letreiro").map((l) => { const t = $(".letreiro-trilho", l); t.innerHTML += t.innerHTML; return { t, dir: +l.dataset.vel, x: 0, ativo: false, l }; });
letreiros.forEach((o) => ScrollTrigger.create({ trigger: o.l, start: "top bottom", end: "bottom top", onToggle: (st) => (o.ativo = st.isActive) }));

if (!reduz) gsap.ticker.add((t, dt) => {
  const v = Math.min(40, Math.abs(vel())), s = dt / 1000;
  if (capaVisivel) { const meia = faixa.scrollWidth / 2; faixaX -= (70 + v * 22) * s; if (-faixaX > meia) faixaX += meia; faixa.style.transform = `translate3d(${faixaX}px,0,0)`; }
  letreiros.forEach((o) => { if (!o.ativo) return; const meia = o.t.scrollWidth / 2; o.x += o.dir * -(60 + v * 18) * s; if (-o.x > meia) o.x += meia; if (o.x > 0) o.x -= meia; o.t.style.transform = `translate3d(${o.x}px,0,0)`; });
});

/* ——— capa: colagem ——— */
const colas = $$(".cola");
function posicionar() {
  const m = celular();
  colas.forEach((c) => { const d = c.dataset; if (m && d.mx === undefined) return;
    c.style.left = (m ? d.mx : d.x) + "%"; c.style.top = (m ? d.my : d.y) + "%"; c.style.width = (m ? d.mw : d.w) + "vw"; c.style.zIndex = d.z; });
}
posicionar();
if (!reduz) {
  gsap.from(colas, { y: 80, opacity: 0, scale: 0.9, duration: 1.2, stagger: 0.08, ease: "expo.out", delay: 0.15 });
  gsap.from(".faixa", { opacity: 0, duration: 1.4, delay: 0.1 });
  gsap.from(".capa-base > *", { y: 20, opacity: 0, duration: 0.9, stagger: 0.08, delay: 0.6, ease: "expo.out" });
}
let topo = 10;
if (fino) {
  Draggable.create(colas, { type: "x,y", bounds: ".capa", inertia: true, edgeResistance: 0.8, zIndexBoost: false,
    onPress() { this.target.style.zIndex = ++topo; gsap.to(this.target, { scale: 1.04, duration: 0.25 }); },
    onRelease() { gsap.to(this.target, { scale: 1, duration: 0.4, ease: "back.out(2)" }); } });
  // as fotos fogem um pouco do mouse, cada uma numa profundidade
  const capa = $(".capa"), qs = colas.map((c, i) => { const im = $("img", c), k = 10 + (i % 3) * 8; return { x: gsap.quickTo(im, "x", { duration: 0.8 }), y: gsap.quickTo(im, "y", { duration: 0.8 }), k }; });
  capa.addEventListener("pointermove", (e) => { const nx = e.clientX / innerWidth - 0.5, ny = e.clientY / innerHeight - 0.5; qs.forEach((q) => { q.x(-nx * q.k); q.y(-ny * q.k); }); });
} else if (!reduz) {
  colas.forEach((c, i) => gsap.to(c, { y: i % 2 ? 10 : -10, duration: 3 + i * 0.4, yoyo: true, repeat: -1, ease: "sine.inOut" }));
}

/* ——— caneta: desenha e anima ——— */
function animar(svg, gatilho, atraso = 0) {
  const ps = $$("path", svg); if (reduz) return;
  gsap.set(ps, { strokeDasharray: 1, strokeDashoffset: 1 }); gsap.set($$("path.cheio", svg), { fillOpacity: 0 });
  const tl = gsap.timeline({ paused: true, delay: atraso })
    .to(ps, { strokeDashoffset: 0, duration: 1.1, stagger: 0.08, ease: "power2.inOut" })
    .to($$("path.cheio", svg), { fillOpacity: 1, duration: 0.5 }, "-=0.5");
  if (gatilho) ScrollTrigger.create({ trigger: gatilho, start: "top 75%", once: true, onEnter: () => tl.play() }); else tl.play();
}
function desenhar(primeira) {
  espessura(innerWidth < 600 ? 4 : 5);
  $$(".caneta").forEach((s) => s.remove());
  // colagem
  colas.forEach((c, i) => { if (!c.offsetParent) return; const r = c.getBoundingClientRect(), svg = camada(c), tipo = c.dataset.rabisco;
    if (tipo === "anel") laco(svg, { x: 0, y: 0, w: r.width, h: r.height, cx: r.width / 2, cy: r.height / 2 }, 16, 18, 11);
    if (tipo === "zigue") zigue(svg, r.width * 0.5, r.height * 0.86, r.width * 0.46, r.height * 0.24, 7, 12);
    if (tipo === "estrela") estrela(svg, -6, 10, 30, 12, 5, 13);
    if (tipo) animar(svg, null, primeira ? 1 + i * 0.1 : 0); });
  // agenda: circula o Universo Paralello
  const up = $(".d-up-nome"); if (up && up.offsetParent) { const sec = $("#agenda .miolo"), svg = camada(sec); laco(svg, doTexto(sec, up), celular() ? 10 : 22, 8, 21); animar(svg, ".d-up"); }
  // sobre: sublinha o primeiro parágrafo, estrela no título
  { const sec = $(".sobre-texto"), svg = camada(sec), h = doTexto(sec, $("#sobre-t .linha") || $("#sobre-t")); estrela(svg, h.x + h.w + 40, h.y + 20, 36, 15, 5, 31); animar(svg, sec); }
  // palcos: laço no Universo Paralello (anda junto com o letreiro) e as caixas de som
  $$(".letreiro .up").forEach((u, i) => { const r = u.getBoundingClientRect(), svg = camada(u); laco(svg, { x: 0, y: 0, w: r.width * 0.9, h: r.height * 0.7, cx: r.width * 0.45, cy: r.height * 0.52 }, 18, 6, 41 + i); animar(svg, ".palcos"); });
  { const c = $("#caixas"), r = c.getBoundingClientRect(), svg = camada(c), h = r.height, w = h * 0.36; caixaSom(svg, r.width - w * 2.5 - 10, 8, w, h - 14, w * 0.3, 62); caixaSom(svg, r.width - w * 1.1 - 6, h * 0.12, w * 0.95, h * 0.88 - 14, w * 0.28, 63); animar(svg, ".palcos"); }
  // booking: sublinha o email, estrela no título
  { const sec = $(".booking-texto"), svg = camada(sec), e = doTexto(sec, $("#email")), h = doTexto(sec, $("#booking-t .linha") || $("#booking-t"));
    sublinha(svg, e.x - 4, e.x + e.w + 8, e.y + e.h - 4, 71); estrela(svg, h.x + h.w + 44, h.y + 22, 36, 15, 5, 73); animar(svg, sec); }
}

/* ——— títulos entram linha por linha ——— */
function titulos() {
  if (reduz) return;
  $$(".gigante").forEach((h) => { const sp = SplitText.create(h, { type: "lines", mask: "lines", linesClass: "linha" });
    gsap.from(sp.lines, { yPercent: 105, duration: 1.1, stagger: 0.08, ease: "expo.out", scrollTrigger: { trigger: h, start: "top 85%", once: true } }); });
  // sobre: as palavras acendem com a rolagem
  const sp = SplitText.create("#abre", { type: "words" });
  gsap.fromTo(sp.words, { opacity: 0.16 }, { opacity: 1, stagger: 0.1, ease: "none", scrollTrigger: { trigger: "#abre", start: "top 80%", end: "bottom 45%", scrub: true } });
  gsap.to(".sobre-f2", { yPercent: -18, ease: "none", scrollTrigger: { trigger: ".sobre", start: "top bottom", end: "bottom top", scrub: true } });
  gsap.from(".booking-foto img", { clipPath: "inset(100% 0 0 0)", duration: 1.3, ease: "expo.out", scrollTrigger: { trigger: ".booking-foto", start: "top 80%", once: true } });
  gsap.from(".rodape-marca", { yPercent: 30, opacity: 0, duration: 1.4, ease: "expo.out", scrollTrigger: { trigger: ".rodape-marca", start: "top 95%", once: true } });
}

/* ——— agenda: foto segue o mouse ——— */
if (fino && !reduz) {
  const segue = $("#segue"), sec = $("#agenda"), qx = gsap.quickTo(segue, "x", { duration: 0.5, ease: "power3" }), qy = gsap.quickTo(segue, "y", { duration: 0.5, ease: "power3" });
  sec.addEventListener("pointermove", (e) => { const r = sec.getBoundingClientRect(); qx(e.clientX - r.left + 24); qy(e.clientY - r.top - segue.offsetHeight / 2); });
  $$("#datas li").forEach((li) => {
    li.addEventListener("pointerenter", () => { segue.src = li.dataset.foto; gsap.to(segue, { opacity: 1, scale: 1, rotate: gsap.utils.random(-4, 4), duration: 0.4, ease: "expo.out" }); });
    li.addEventListener("pointerleave", () => gsap.to(segue, { opacity: 0, scale: 0.85, duration: 0.3 }));
  });
}

/* ——— player do SoundCloud ——— */
const player = $("#player"), iframe = $("#sc"), mixes = $$(".mix"), barra = $("#player-barra"), vinil = $("#vinil");
let widget = null, atual = 0, pronto = false, tocando = false;
const giro = reduz ? null : gsap.to(vinil, { rotate: 360, duration: 1.8, ease: "none", repeat: -1, paused: true });
function estado(e) { player.dataset.estado = e; tocando = e === "tocando"; document.body.classList.toggle("tocando", tocando); if (e !== "parado") player.classList.remove("esconde");
  $("#player-play").setAttribute("aria-label", tocando ? "Pausar" : "Tocar");
  if (giro) { if (tocando) { giro.play(); gsap.to(giro, { timeScale: 1, duration: 0.8 }); } else gsap.to(giro, { timeScale: 0, duration: 1.2, onComplete: () => !tocando && giro.pause() }); } }
function marcar(i) { atual = i; const m = mixes[i]; mixes.forEach((x, j) => x.classList.toggle("ativo", j === i));
  $("#player-t").textContent = $(".m-t", m).firstChild.textContent.trim(); $("#player-s").textContent = $(".m-t small", m).textContent + " · SoundCloud";
  const capa = $("#vinil-capa"); if (capa.getAttribute("src") !== m.dataset.capa) { gsap.to(capa, { opacity: 0, duration: 0.2, onComplete: () => { capa.src = m.dataset.capa; gsap.to(capa, { opacity: 1, duration: 0.3 }); } }); } }
function carregarApi() { return new Promise((ok, erro) => { if (window.SC) return ok(); const s = document.createElement("script"); s.src = "https://w.soundcloud.com/player/api.js"; s.onload = ok; s.onerror = erro; document.head.appendChild(s); }); }
async function tocar(i) {
  marcar(i); pararVideos();
  const url = mixes[i].dataset.url;
  if (widget && pronto) { estado("carregando"); widget.load(url, { auto_play: true, show_artwork: false, visual: false }); return; }
  estado("carregando");
  const falhou = setTimeout(() => { if (!pronto) { estado("parado"); avisar("Abrindo no SoundCloud"); open(url, "_blank", "noopener"); } }, 9000);
  try {
    await carregarApi();
    iframe.src = `https://w.soundcloud.com/player/?url=${encodeURIComponent(url)}&auto_play=true&show_artwork=false&visual=false&buying=false&sharing=false`;
    widget = window.SC.Widget(iframe);
    const E = window.SC.Widget.Events;
    widget.bind(E.READY, () => { pronto = true; clearTimeout(falhou); widget.play(); });
    widget.bind(E.PLAY, () => estado("tocando"));
    widget.bind(E.PAUSE, () => estado("pausado"));
    widget.bind(E.PLAY_PROGRESS, (d) => { barra.style.width = (d.relativePosition * 100).toFixed(2) + "%"; });
    widget.bind(E.FINISH, () => tocar((atual + 1) % mixes.length));
  } catch { clearTimeout(falhou); estado("parado"); open(url, "_blank", "noopener"); }
}
const pausarSC = () => { if (widget && pronto && tocando) widget.pause(); };
mixes.forEach((m, i) => m.addEventListener("click", () => (i === atual && widget && pronto ? widget.toggle() : tocar(i))));
$("#player-play").addEventListener("click", () => (widget && pronto ? widget.toggle() : tocar(atual)));
$("#player-prox").addEventListener("click", () => { barra.style.width = "0"; tocar((atual + 1) % mixes.length); });
marcar(0);

/* ——— raio-x: toca quando aparece, som num clique ——— */
const raios = $$(".raio video");
const vigia = new IntersectionObserver((es) => es.forEach((e) => { const v = e.target; if (e.isIntersecting) { v.preload = "auto"; v.play().catch(() => {}); } else v.pause(); }), { threshold: 0.4 });
if (!reduz) raios.forEach((v) => vigia.observe(v));
function pararVideos(exceto) { raios.forEach((v) => { if (v !== exceto) { v.muted = true; const b = v.parentElement.querySelector(".som"); b.setAttribute("aria-pressed", "false"); } }); }
$$(".som").forEach((b) => b.addEventListener("click", () => {
  const v = $("video", b.parentElement), ligar = v.muted;
  pararVideos(v); v.muted = !ligar; b.setAttribute("aria-pressed", String(ligar));
  if (ligar) { pausarSC(); v.play().catch(() => {}); }
}));

/* ——— sets em vídeo: abre por cima ——— */
const modal = $("#modal"), modalTela = $("#modal-tela");
$$(".tela").forEach((t) => t.addEventListener("click", () => {
  pausarSC(); pararVideos();
  modalTela.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${t.dataset.yt}?autoplay=1&rel=0" title="${$(".tela-t", t).textContent}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>`;
  modal.showModal(); lenis?.stop();
}));
const fecharModal = () => modal.close();
$("#modal-fecha").addEventListener("click", fecharModal);
modal.addEventListener("click", (e) => { if (e.target === modal) fecharModal(); });
modal.addEventListener("close", () => { modalTela.innerHTML = ""; lenis?.start(); });

/* ——— lançamentos: no toque, o disco sai com um toque na capa ——— */
if (!fino) $$(".capa-disco").forEach((c) => c.addEventListener("click", () => c.parentElement.classList.toggle("fora")));

/* ——— copiar email ——— */
$("#copiar").addEventListener("click", async (e) => { const txt = e.currentTarget.dataset.texto; try { await navigator.clipboard.writeText(txt); avisar("Email copiado"); } catch { avisar(txt); } });

/* ——— cursor ——— */
if (fino && !reduz) {
  const cur = $("#cursor"), rot = $("#cursor-t"), cx = gsap.quickTo(cur, "x", { duration: 0.25, ease: "power3" }), cy = gsap.quickTo(cur, "y", { duration: 0.25, ease: "power3" });
  addEventListener("pointermove", (e) => { cur.style.visibility = "visible"; cx(e.clientX); cy(e.clientY); });
  const rotulos = [[".cola", "arraste"], [".tela", "assistir"], [".mix", "ouvir"], [".raio video", "Raio-X"], [".capa-disco", ""]];
  rotulos.forEach(([sel, txt]) => $$(sel).forEach((el) => {
    el.addEventListener("pointerenter", () => { if (!txt) return; rot.textContent = txt; cur.classList.add("grande"); });
    el.addEventListener("pointerleave", () => cur.classList.remove("grande"));
  }));
  document.addEventListener("pointerleave", () => gsap.to(cur, { opacity: 0, duration: 0.2 }));
  document.addEventListener("pointerenter", () => gsap.to(cur, { opacity: 1, duration: 0.2 }));
}

/* ——— início ——— */
document.fonts.ready.then(() => {
  titulos(); desenhar(true); ScrollTrigger.refresh();
  let t, largura = innerWidth;
  addEventListener("resize", () => { if (innerWidth === largura) return; largura = innerWidth; clearTimeout(t);
    t = setTimeout(() => { posicionar(); desenhar(false); ScrollTrigger.refresh(); }, 200); });
});
