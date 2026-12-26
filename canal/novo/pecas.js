// Peças reutilizáveis do mundo "Segunda Via": materiais de massinha/papelão, pessoas e mobília.
import * as T from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
let s = 7; export const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
export const V = (x, y, z) => new T.Vector3(x, y, z);

function ruido(n = 256) {
  const c = document.createElement('canvas'); c.width = c.height = n; const g = c.getContext('2d');
  g.fillStyle = '#808080'; g.fillRect(0, 0, n, n);
  for (let i = 0; i < 1500; i++) { const v = rnd() * 255 | 0; g.fillStyle = `rgba(${v},${v},${v},.13)`; g.beginPath(); g.ellipse(rnd() * n, rnd() * n, 2 + rnd() * 13, 1 + rnd() * 5, rnd() * 3, 0, 7); g.fill(); }
  const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; return t;
}
const R = ruido(); 
export const mat = (cor, o = {}) => new T.MeshStandardMaterial({ color: cor, roughness: .82, bumpMap: R, bumpScale: 1.6, ...o });
export const M = (geo, m, p, r, e) => { const o = new T.Mesh(geo, m); if (p) o.position.set(...p); if (r) o.rotation.set(...r); if (e) o.scale.set(...e); o.castShadow = o.receiveShadow = true; return o; };
export const caixa = (w, h, d, m, p, r, raio = .02) => M(new RoundedBoxGeometry(w, h, d, 4, Math.min(raio, w / 2.1, h / 2.1, d / 2.1)), m, p, r);
export const bola = (r, m, p, e, rot) => M(new T.SphereGeometry(r, 48, 32), m, p, rot, e);
export function tubo(a, b, r, m) { const d = b.clone().sub(a), o = M(new T.CapsuleGeometry(r, d.length(), 10, 24), m); o.position.copy(a).addScaledVector(d, .5); o.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); return o; }
export function curva(pts, r, m) { return M(new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p => V(...p))), 32, r, 12), m); }
export function texto(w, h, linhas, o = {}) {
  const k = 900, c = document.createElement('canvas'); c.width = w * k; c.height = h * k; const g = c.getContext('2d');
  g.fillStyle = o.fundo || '#efe2bd'; g.fillRect(0, 0, c.width, c.height);
  if (o.borda) { g.strokeStyle = o.borda; g.lineWidth = .012 * k; g.strokeRect(.018 * k, .018 * k, c.width - .036 * k, c.height - .036 * k); }
  g.textAlign = 'center'; g.textBaseline = 'middle';
  for (const [t, y, tam, cor, fonte] of linhas) { g.fillStyle = cor || '#5b1f24'; g.font = `${fonte || '900'} ${tam * k}px "Liberation Sans Narrow","Arial Narrow",Arial,sans-serif`; g.fillText(t, c.width / 2, y * c.height, c.width * .9); }
  const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8;
  const m = new T.MeshStandardMaterial({ map: t, roughness: .9, ...(o.luz ? { emissive: '#fff', emissiveMap: t, emissiveIntensity: o.luz } : {}) });
  return M(new T.PlaneGeometry(w, h), m);
}

function mao(g, p, dir, m, pega) {
  const h = new T.Group(); h.position.copy(p); h.quaternion.setFromUnitVectors(V(0, -1, 0), dir.clone().normalize());
  h.add(bola(.062, m, [0, -.03, 0], [1, 1.1, .7]));
  for (let i = 0; i < 4; i++) { const x = -.042 + i * .028; h.add(tubo(V(x, -.07, 0), V(x * 1.1, pega ? -.1 : -.135, pega ? .045 : .01), .0165, m)); }
  h.add(tubo(V(.05, -.02, .01), V(.075, -.075, .035), .018, m)); g.add(h); return h;
}
// Pessoa: origem nos pés, olha para +z. maos = [esq, dir] em coordenadas locais.
export function pessoa(o) {
  const g = new T.Group(), pele = o.mPele || mat(o.pele), roupa = o.mRoupa || mat(o.roupa), colete = o.colete && mat(o.colete, { bumpScale: 5 });
  const L = o.largura || 1, perfil = [[0, .72], [.25, .73], [.3, .85], [.31, 1.0], [.29, 1.15], [.24, 1.27], [.13, 1.34], [.085, 1.37], [0, 1.38]].map(p => new T.Vector2(p[0] * L, p[1]));
  g.add(M(new T.LatheGeometry(new T.SplineCurve(perfil).getPoints(50), 48), roupa, null, null, [1, 1, .72]));
  if (colete) { // colete aberto na frente, em V
    const geo = new T.LatheGeometry(new T.SplineCurve(perfil.slice(1, 7).map(p => new T.Vector2(p.x * 1.05 + .004, p.y))).getPoints(40), 64, .2, Math.PI * 2 - .4);
    g.add(M(geo, Object.assign(colete, { side: T.DoubleSide }), null, null, [1, 1, .74]));
    for (const y of [.86, .96, 1.06]) g.add(bola(.014, mat('#e4c98c'), [.085, y, .235 * L]));
  }
  if (!o.fantasma) { const c = mat(o.calca || '#4b4038'); for (const x of [-.13, .13]) { g.add(tubo(V(x, .76, 0), V(x, .16, 0), .105, c)); g.add(bola(.1, mat('#3a2620'), [x, .06, .05], [1, .65, 1.5])); } }
  g.add(tubo(V(0, 1.3, 0), V(0, 1.44, .01), .078, pele));
  const gola = mat(o.gola || o.roupa); if (!o.fantasma || 1) for (const l of [-1, 1]) g.add(M(new RoundedBoxGeometry(.12, .035, .1, 3, .015), o.mRoupa || gola, [l * .065, 1.345, .095], [.75, l * .3, l * -.55]));
  if (o.gravata) { const t = o.mGravata || mat(o.gravata); g.add(bola(.028, t, [0, 1.3, .15])); g.add(M(new T.ConeGeometry(.05, .3, 4), t, [0, 1.13, .232 * L], [-.12, Math.PI / 4, 0], [1.25, 1.1, .35])); }
  (o.maos || []).forEach((h, i) => {
    if (!h) return; const l = i ? 1 : -1, om = V(l * .27 * L, 1.2, 0), m = V(...h), meio = om.clone().add(m).multiplyScalar(.5);
    const dist = om.distanceTo(m), dobra = Math.sqrt(Math.max(.002, .085 - (dist / 2) ** 2)); meio.add(V(l * .55, -.8, -.25).normalize().multiplyScalar(dobra));
    g.add(tubo(om, meio, .082, roupa)); g.add(bola(.088, roupa, om.toArray()));
    const punho = m.clone().lerp(meio, .12), corte = meio.clone().lerp(punho, o.curta ? .02 : .8);
    g.add(tubo(meio, punho, .05, pele)); g.add(tubo(meio, corte, .072, roupa));
    mao(g, m, m.clone().sub(meio), pele, (o.pega || [])[i]);
  });
  // cabeça
  const c = new T.Group(); c.position.set(0, 1.6, .02); c.rotation.set(o.pitch || 0, o.yaw || 0, o.roll || 0); g.add(c); g.cabeca = c;
  if (o.cabeca) { o.cabeca(c, pele); return g; }
  const cr = new T.SphereGeometry(.238, 72, 56), cp = cr.attributes.position; for (let i = 0; i < cp.count; i++) { const y = cp.getY(i); if (y < 0) { const t = -y / .238; cp.setXYZ(i, cp.getX(i) * (1 + .1 * t - .1 * t * t), y * 1.38, cp.getZ(i) * (1 + .12 * t) + t * .012); } } cr.computeVertexNormals(); c.add(M(cr, pele, [0, .06, 0], null, [1, 1, .96]));
  for (const l of [-1, 1]) { c.add(bola(.055, pele, [l * .235, 0, -.01], [.5, 1.15, .9])); olho(c, l, pele, o); if (o.bochecha) c.add(bola(.05, mat(o.bochecha), [l * .125, -.06, .172], [1, .7, .35])); }
  c.add(bola(.05, o.mPele || mat(o.nariz || o.pele), [0, -.025, .245], [o.narigao || 1, 1.05, 1.05]));
  if (o.boca) o.boca(c); if (o.extra) o.extra(c, pele, g); return g;
}
export function olho(c, l, pele, o, p = [.092, .05, .188], r = .058) {
  const e = new T.Group(); e.position.set(l * p[0], p[1], p[2]); c.add(e);
  e.add(bola(r, o.mOlho || mat('#fbf3e2', { roughness: .25, bumpScale: 0 }))); const [ox, oy] = o.olhar || [0, 0];
  const d = V(ox, oy, 1).normalize(); e.add(bola(r * .52, o.mIris || mat(o.iris || '#2a1a14', { roughness: .15, bumpScale: 0 }), d.clone().multiplyScalar(r * .62).toArray()));
  if (!o.mIris) e.add(bola(r * .13, new T.MeshBasicMaterial({ color: '#fff' }), [d.x * r + r * .16, d.y * r + r * .24, r * 1.07]));
  const f = o.palpebra ?? .3; // 0 aberto, 1 fechado
  const pal = M(new T.SphereGeometry(r * 1.13, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), o.mPalp || (o.mPele ? pele : mat(o.palpCor || o.pele)), null, [-.75 + f * 1.45, 0, l * (o.tristeza || 0)]); e.add(pal);
  const inf = M(new T.SphereGeometry(r * 1.1, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), pal.material, null, [Math.PI + .5 - (o.palpInf || 0), 0, 0]); e.add(inf);
  if (o.sobr) c.add(curva([[l * .035, p[1] + (o.sobrIn ?? .085), .235], [l * .095, p[1] + .1 + (o.sobrY || 0), .235], [l * .16, p[1] + (o.sobrOut ?? .07), .185]], o.sobrR || .016, o.mPele ? pele : mat(o.sobr)));
}

export const papel = (w = .21, h = .29, linhas = []) => { const p = texto(w, h, [...linhas, ...[.42, .5, .58, .66, .74].map(y => ['━━━━━━━━━━━', y, .013, '#8d8067'])], { fundo: '#f3e8c8', borda: '#a88f63' }); p.material.side = T.DoubleSide; return p; };
export function nivaldo(o = {}) {
  return pessoa({ pele: '#8f5533', nariz: '#9c5b3c', narigao: 1.25, roupa: '#dcc79a', colete: '#6d2c2f', calca: '#4b4038', curta: true, largura: 1.12, gravata: '#3f4a3a', palpebra: .62, palpCor: '#7d492d', palpInf: .28, sobr: '#a29c92', sobrR: .021, sobrIn: .085, sobrOut: .06, iris: '#2a1a14', ...o,
    boca: c => { c.add(curva([[-.05, -.155, .2], [0, -.148, .212], [.05, -.157, .2]], .009, mat('#5e2e22'))); },
    extra: (c, pele, g) => {
      const b = mat('#a7a198', { bumpScale: 6 });
      for (const l of [-1, 1]) { for (let i = 0; i < 6; i++) { const t = i / 5; c.add(bola(.037 - t * .02, b, [l * (.018 + t * .1), -.092 - t * t * .042, .232 - t * .035], [1.15, .85, .8])); }
        for (let i = 0; i < 16; i++) { const a = .1 + i / 15 * 1.5; c.add(bola(.048, b, [l * Math.cos(a - .1) * .225, .02 + rnd() * .095 - (i > 5 ? .04 : 0), -Math.sin(a) * .215 + .0], [1, 1.2, 1])); } }
      for (const l of [-1, 0, 1]) c.add(curva([-1, -.6, -.2, .2, .6, 1].map(k => { const a = k * .82, z = .05 + l * .04 + k * .015; const rr = Math.sqrt(.241 ** 2 - z * z); return [Math.sin(a) * rr, .06 + Math.cos(a) * rr, z * .96]; }), .006, b));
      const cord = mat('#2b2320'); g.add(curva([[-.12, 1.36, .06], [-.09, 1.24, .22], [-.03, 1.13, .262]], .005, cord)); g.add(curva([[.12, 1.36, .06], [.09, 1.24, .22], [.05, 1.13, .262]], .005, cord));
      for (const x of [-.04, .06]) g.add(M(new T.TorusGeometry(.043, .007, 10, 32), cord, [x, 1.09, .275], [-.1, 0, 0])); if (o.extraN) o.extraN(c, g);
    } });
}
export function jessica(o = {}) {
  return pessoa({ pele: '#7a4a32', nariz: '#824d36', roupa: '#4f8a83', gola: '#f0e2c2', calca: '#c98d4b', largura: .88, palpebra: .02, palpCor: '#6b3f2b', sobr: '#22160f', sobrR: .012, sobrIn: .125, sobrOut: .1, sobrY: .035, bochecha: '#96503c', ...o,
    boca: o.boca || (c => { c.add(bola(.042, mat('#3a1213'), [0, -.15, .19], [1, 1.15, .5])); c.add(bola(.025, mat('#b04a4a'), [0, -.172, .205], [1, .55, .4])); }),
    extra: (c, pele, g) => {
      const b = mat('#2a1a14', { bumpScale: 5 }); c.add(bola(.27, b, [0, .1, -.09], [1.05, 1, .85])); for (let i = 0; i < 150; i++) { const a = rnd() * 6.28, u = rnd() * 1.35 - .35, k = Math.sqrt(Math.max(0, 1 - u * u)); const p = V(Math.cos(a) * k * .3, .1 + u * .28, Math.sin(a) * k * .27 - .07); if (p.z > .07 && p.y < .2) continue; if (Math.abs(p.x) < .2 && p.y < .15 && p.z > -.02) continue; c.add(bola(.055 + rnd() * .035, b, p.toArray())); }
      c.add(M(new T.TorusGeometry(.262, .027, 14, 60, Math.PI), mat('#e07a4f'), [0, .035, .05], [-.12, 0, 0]));
      const ar = mat('#e9d6a5', { roughness: .35 }); for (const l of [-1, 1]) c.add(M(new T.TorusGeometry(.079, .009, 12, 48), ar, [l * .093, .045, .25], [0, l * .16, 0])); c.add(tubo(V(-.014, .05, .262), V(.014, .05, .262), .007, ar));
      g.add(caixa(.1, .13, .012, mat('#f2e6c6'), [.1, 1.08, .215], [-.05, .2, 0])); g.add(caixa(.07, .03, .014, mat('#6d2c2f'), [.101, 1.115, .219], [-.05, .2, 0], .004)); if (o.extraN) o.extraN(c, g);
    } });
}
export function fantasma(o = {}) {
  const f = (cor, op) => { const m = new T.MeshPhysicalMaterial({ color: cor, emissive: '#3f9ec4', emissiveIntensity: .16, transparent: true, opacity: op, roughness: .5 });
    m.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>', 'float fr=pow(1.-abs(dot(normalize(normal),normalize(vViewPosition))),1.7); outgoingLight+=vec3(.35,.8,1.)*fr*.42; diffuseColor.a=clamp(diffuseColor.a+fr*.5,0.,1.);\n#include <opaque_fragment>'); }; return m; };
  const pele = f('#7fc0d8', .6), roupa = f('#3f7f9e', .42);
  const g = pessoa({ fantasma: true, mPele: pele, mRoupa: roupa, gravata: 1, mGravata: f('#2f6688', .9), mOlho: f('#eaffff', .95), mIris: new T.MeshBasicMaterial({ color: '#123a50' }), sobr: 1, sobrIn: .12, sobrOut: .055, palpebra: .3, ...o,
    boca: c => c.add(curva([[-.06, -.15, .19], [0, -.135, .21], [.06, -.15, .19]], .009, new T.MeshBasicMaterial({ color: '#1f5570' }))),
    extra: c => { const h = f('#4c8aa8', .85); c.add(M(new T.CylinderGeometry(.21, .225, .2, 48), h, [0, .29, 0], [-.08, 0, 0])); c.add(M(new T.CylinderGeometry(.34, .34, .022, 48), h, [0, .195, .01], [-.08, 0, 0])); for (const l of [-1, 1]) c.add(curva([[l * .01, -.09, .24], [l * .07, -.098, .235], [l * .12, -.075, .21]], .013, f('#e6fbff', .95))); } });
  const pts = [[.27, .8], [.24, .6], [.17, .42], [.07, .27], [0, .2]].map(p => new T.Vector2(...p)); g.add(M(new T.LatheGeometry(new T.SplineCurve(pts).getPoints(30).reverse(), 40), roupa, null, null, [1, 1, .72]));
  g.traverse(m => { if (m.isMesh) m.castShadow = false; }); const l = new T.PointLight('#6fd0ff', 1.6, 3); l.position.set(0, 1.1, .5); g.add(l); return g;
}
export function lobisomem(o = {}) {
  const pelo = mat('#6f5139', { bumpScale: 6 }), claro = mat('#a78460', { bumpScale: 6 });
  return pessoa({ mPele: pelo, roupa: '#ece0c4', gravata: '#a33b36', calca: '#4a5561', largura: 1.25, ...o, cabeca: c => {
    c.add(bola(.25, pelo, [0, .05, 0], [1, 1, .92])); c.add(bola(.13, claro, [0, -.05, .24], [1.02, .78, 1.35])); c.add(bola(.105, claro, [0, -.125, .19], [1, .6, 1.3]));
    c.add(bola(.048, mat('#1c1412', { roughness: .2, bumpScale: 0 }), [0, .012, .405], [1.25, .85, .8]));
    c.add(curva([[-.115, -.07, .28], [-.06, -.105, .37], [0, -.088, .405], [.06, -.105, .37], [.115, -.07, .28]], .008, mat('#2a1712')));
    for (const l of [-1, 1]) { c.add(M(new T.ConeGeometry(.024, .06, 16), mat('#fff6dd', { roughness: .3 }), [l * .062, -.125, .35], [Math.PI, 0, 0]));
      c.add(M(new T.ConeGeometry(.09, .25, 24), pelo, [l * .17, .31, -.03], [0, 0, l * -.32], [1, 1, .55])); c.add(M(new T.ConeGeometry(.055, .17, 24), mat('#c98f78'), [l * .166, .295, .012], [0, 0, l * -.32], [1, 1, .4]));
      olho(c, l, pelo, { mPalp: pelo, iris: '#2a1608', palpebra: .08, olhar: [0, .05], pele: '#6f5139', tristeza: .0 }, [.098, .088, .18], .056); c.add(curva([[l * .04, .185, .215], [l * .1, .195, .2], [l * .16, .155, .16]], .02, mat('#46311f'))); }
    const cone = new T.ConeGeometry(.026, .12, 6); cone.translate(0, .045, 0); const N = 900, im = new T.InstancedMesh(cone, pelo, N), q = new T.Quaternion(), m4 = new T.Matrix4(); let k = 0;
    while (k < N) { const d = V(rnd() * 2 - 1, rnd() * 2 - 1, rnd() * 2 - 1); if (d.length() > 1) continue; d.normalize(); if (d.z > .3 && d.y < .72) continue; const p = V(d.x * .24, .05 + d.y * .24, d.z * .22); q.setFromUnitVectors(V(0, 1, 0), d.clone().add(V(0, -1.1, -.3)).normalize()); m4.compose(p, q, V(1, .7 + rnd() * .8, 1)); im.setMatrixAt(k++, m4); } im.castShadow = im.receiveShadow = true; c.add(im);
    const top = mat('#3b281a', { roughness: .35 }); for (let i = 0; i < 9; i++) { const x = -.09 + i * .024; c.add(curva([[x, .285, .13], [x + .02, .325, .04], [x + .035, .29, -.1]], .017, top)); } // cabelo penteado para a foto
  } });
}

export function pilha(x, y, z, n, W = .3, D = .22) { const g = new T.Group(), cs = ['#d9bf86', '#cfae72', '#e6d3a3', '#b98d55', '#8b3b3a', '#e0c890', '#5f827a']; let h = 0; for (let i = 0; i < n; i++) { const e = .02 + rnd() * .035, p = new T.Group(); p.add(caixa(W * (.9 + rnd() * .15), e, D, mat(cs[rnd() * cs.length | 0]), null, null, .006)); p.add(caixa(W * .86, e * .6, D * 1.03, mat('#f4e9cb'), [0, 0, .004], null, .003)); p.position.set((rnd() - .5) * .035, h + e / 2, (rnd() - .5) * .03); p.rotation.y = (rnd() - .5) * .28; g.add(p); h += e; } g.position.set(x, y, z); return g; }
export function estante(x, z, W = 1.5, H = 2.7, rot = 0) { const g = new T.Group(), m = mat('#6b4529'); g.add(caixa(W, H, .03, mat('#4a2f1d'), [0, H / 2, -.17])); for (const l of [-1, 1]) g.add(caixa(.05, H, .36, m, [l * W / 2, H / 2, 0])); const n = 6; for (let i = 0; i <= n; i++) { const y = .05 + i * (H - .1) / n; g.add(caixa(W, .04, .36, m, [0, y, 0])); if (i === n) break; let px = -W / 2 + .07; while (px < W / 2 - .12) { if (rnd() < .2) { g.add(pilha(px + .13, y + .02, .02, 3 + rnd() * 4 | 0, .24, .26)); px += .3; } else { const w = .035 + rnd() * .05, h = .27 + rnd() * .08; const cor = ['#d9bf86', '#7d3433', '#cfae72', '#c69a5d', '#557a72', '#e6d3a3'][rnd() * 6 | 0]; g.add(caixa(w, h, .24, mat(cor), [px, y + .02 + h / 2, .02], [0, 0, (rnd() - .5) * .08], .006)); g.add(caixa(w * .65, .07, .005, mat('#f4e9cb'), [px, y + .2, .143], null, .002)); px += w + .006; } } } g.position.set(x, 0, z); g.rotation.y = rot; return g; }
export function balcao(W = 3.4) { const g = new T.Group(), m = mat('#8a5a34'), e = mat('#6d4527'); g.add(caixa(W, .07, .62, mat('#a06a3d', { roughness: .5 }), [0, 1, 0])); g.add(caixa(W - .1, .96, .5, m, [0, .48, 0])); for (let i = 0; i < 6; i++) g.add(caixa(W / 6 - .12, .68, .04, e, [-W / 2 + W / 12 + i * W / 6, .5, .25])); return g; }
export function carimbo(m2 = '#6d2c2f') { const g = new T.Group(), m = mat(m2, { roughness: .4 }); g.add(caixa(.13, .05, .08, mat('#c08a4e'), [0, .025, 0])); g.add(M(new T.CylinderGeometry(.018, .028, .09, 24), m, [0, .09, 0])); g.add(bola(.038, m, [0, .15, 0])); return g; }
export function computador() { const g = new T.Group(), m = mat('#d3c39c'); g.add(caixa(.44, .1, .4, m, [0, .05, 0])); g.add(caixa(.42, .36, .36, m, [0, .3, 0], null, .04)); g.add(caixa(.32, .25, .02, mat('#1d2a22', { emissive: '#2f7a55', emissiveIntensity: .5, roughness: .2 }), [0, .31, .178], null, .02)); g.add(caixa(.46, .03, .16, m, [0, .02, .32])); return g; }
export function sala() {
  const g = new T.Group(); g.add(M(new T.PlaneGeometry(9, 2.9), mat('#dcc692'), [0, 2.45, -2.2])); g.add(caixa(9, 1.05, .05, mat('#7a3535'), [0, .52, -2.2])); g.add(caixa(9, .06, .09, mat('#5b3a22'), [0, 1.07, -2.18]));
  const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d'); for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { x.fillStyle = (i + j) % 2 ? '#b99a6a' : '#8d5b43'; x.fillRect(i * 256, j * 256, 256, 256); } for (let i = 0; i < 2500; i++) { x.fillStyle = `rgba(${rnd() > .5 ? '255,240,205' : '40,20,15'},.22)`; x.fillRect(rnd() * 512, rnd() * 512, 3, 3); } const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(7, 7);
  g.add(M(new T.PlaneGeometry(9, 9), new T.MeshStandardMaterial({ map: t, roughness: .45 }), [0, 0, 2], [-Math.PI / 2, 0, 0])); g.add(M(new T.PlaneGeometry(9, 9), mat('#b8a274'), [0, 3.25, 2], [Math.PI / 2, 0, 0])); return g;
}
export function luminaria(x, y, z, cor = '#fff0c8', f = 5) { const g = new T.Group(); g.add(caixa(1.3, .07, .26, mat('#cbbd97'))); for (const l of [-.06, .06]) g.add(M(new T.CylinderGeometry(.022, .022, 1.2, 16), new T.MeshStandardMaterial({ color: '#fff', emissive: cor, emissiveIntensity: f }), [0, -.05, l], [0, 0, Math.PI / 2])); g.traverse(m => m.castShadow = false); g.position.set(x, y, z); return g; }
export function cadeira(x, z, r = 0, cor = '#b4553c') { const g = new T.Group(), m = mat(cor, { roughness: .45 }), f = mat('#3b332e', { roughness: .4 }); g.add(caixa(.46, .05, .44, m, [0, .46, 0], [-.05, 0, 0], .025)); g.add(caixa(.46, .42, .05, m, [0, .75, -.23], [-.15, 0, 0], .025)); for (const a of [-.18, .18]) for (const b of [-.18, .18]) g.add(tubo(V(a, .45, b), V(a, .02, b), .014, f)); g.position.set(x, 0, z); g.rotation.y = r; return g; }
