import * as T from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import * as P from './pecas.js';
const { V, mat } = P, W = innerWidth, H = innerHeight, q = new URLSearchParams(location.search).get('cena') || '1';
const r = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); r.setSize(W, H); r.shadowMap.enabled = true; r.shadowMap.type = T.PCFSoftShadowMap; r.toneMapping = T.ACESFilmicToneMapping; document.body.append(r.domElement);
const S = new T.Scene(); S.background = new T.Color('#1a120e'); S.environment = new T.PMREMGenerator(r).fromScene(new RoomEnvironment(), .04).texture; S.environmentIntensity = .14;
const add = (o, x = 0, y = 0, z = 0, ry = 0) => { o.position.set(x, y, z); o.rotation.y = ry; S.add(o); return o; };
const foco = (cor, i, p, a, ang = .7) => { const l = new T.SpotLight(cor, i, 14, ang, .7, 1.6); l.position.set(...p); l.target.position.set(...a); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); l.shadow.bias = -.0004; l.shadow.normalBias = .02; l.shadow.radius = 7; S.add(l, l.target); return l; };
const cartaz = (o, x, y, z = -2.16, rz = 0) => { o.position.set(x, y, z); o.rotation.z = rz; S.add(o); };
let cam = { p: [0, 1.75, 4.4], a: [0, 1.25, 0], fov: 38, foco: 4.6 }, exp = 1.05;

function cartorio() { S.add(P.sala()); S.add(P.estante(-1.02, -1.95, 1.9, 2.08), P.estante(1.02, -1.95, 1.9, 2.08)); add(P.balcao()); }
if (q === '1') { // fantasma pede a segunda via da certidão de óbito
  cartorio(); add(P.luminaria(0, 0, 0), 0, 3.1, -.9);
  cartaz(P.texto(1.35, .36, [['SEGUNDA VIA', .5, .19, '#f6e7bd']], { fundo: '#6d2c2f', borda: '#e3c47f' }), 0, 2.46);
  cartaz(P.texto(.5, .62, [['FALECIDOS', .2, .085], ['somente com', .42, .055, '#54452f', '700'], ['HORA', .6, .1], ['MARCADA', .79, .085]], { borda: '#5b1f24' }), .36, .52, .315, -.03);
  add(P.nivaldo({ maos: [[-.1, 1.13, .5], [.36, 1.2, .42]], pega: [1, 1], yaw: -.42, pitch: .06, olhar: [-.45, -.22] }), .47, 0, -.5);
  const c = add(P.carimbo(), .69, 1.02, -.1); 
  add(P.fantasma({ maos: [[-.1, 1.16, .36], [.12, 1.18, .5]], pega: [1, 1], yaw: -.12, olhar: [.1, .02] }), -.42, .1, .5, .95);
  const f = P.papel(.24, .32, [['CERTIDÃO', .13, .04], ['DE ÓBITO', .26, .04]]); f.position.set(.1, 1.36, .66); f.rotation.set(-.18, .22, -.1); S.add(f);
  S.add(P.pilha(1.0, 1.035, 0, 13), P.pilha(-.98, 1.035, -.1, 9)); add(P.carimbo('#3f6a64'), .55, 1.035, .17, .4);
  foco('#ffe2ad', 27, [1.1, 3.05, 2.0], [.2, 1.2, -.5], .6); foco('#ffd79a', 15, [-1.6, 3, -.2], [.3, 1.3, -.8]);
  cam = { p: [.1, 1.7, 4.6], a: [.05, 1.42, 0], fov: 38, foco: 4.5 };
}
if (q === '2') { // lobisomem tira a 3x4
  S.add(P.sala()); S.add(P.estante(-1.9, -1.95)); 
  S.add(P.caixa(1.75, 2.3, .03, mat('#f4eedd'), [.12, 1.5, -1.35], [0, 0, .012])); for (const x of [-.78, 1.02]) S.add(P.tubo(V(x, 0, -1.4), V(x, 2.7, -1.4), .02, mat('#3b332e')));
  cartaz(P.texto(.62, .3, [['FOTO 3x4', .36, .11], ['não sorria, não uive', .74, .05, '#54452f', '700']], { borda: '#5b1f24' }), .12, 2.42, -1.32, -.02);
  add(P.lobisomem({  maos: [[-.17, .86, .34], [.17, .86, .34]], pega: [1, 1], pitch: -.03 }), .22, .0, -.75);
  add(P.jessica({ maos: [[-.13, 1.44, .44], [.13, 1.44, .44]], pega: [1, 1], yaw: .5, roll: .06, olhar: [.35, .05] }), -.62, -.1, .35, 1.72);
  const k = new T.Group(); k.add(P.caixa(.22, .15, .1, mat('#38322e', { roughness: .4 }))); k.add(P.M(new T.CylinderGeometry(.052, .058, .1, 32), mat('#1f1a18', { roughness: .3 }), [0, -.005, .09], [Math.PI / 2, 0, 0])); k.add(P.caixa(.1, .06, .06, mat('#fff', { emissive: '#fff4d8', emissiveIntensity: 5 }), [0, .11, .02])); add(k, -.09, 1.4, .3, 1.95);
  foco('#fff1d2', 30, [-.9, 2.7, 2.4], [.12, 1.3, -.8], .5); foco('#ffd79a', 13, [1.8, 3, .8], [.2, 1.2, -.7]);
  cam = { p: [.05, 1.6, 4.5], a: [-.1, 1.36, 0], fov: 38, foco: 5.05 };
}
if (q === '3') { // dupla: apresentação dos personagens
  cartorio(); add(P.luminaria(0, 0, 0), 0, 3.05, -.9);
  cartaz(P.texto(1.35, .36, [['SEGUNDA VIA', .5, .19, '#f6e7bd']], { fundo: '#6d2c2f', borda: '#e3c47f' }), 0, 2.42);
  add(P.nivaldo({ maos: [[-.2, 1.09, .5], [.2, 1.36, .4]], pega: [0, 1], yaw: .1, pitch: .03, olhar: [0, -.05] }), .3, 0, -.5, -.12);
  add(P.jessica({ maos: [[-.12, 1.2, .37], [.12, 1.2, .37]], pega: [1, 1], yaw: .12, olhar: [.28, .05], pitch: -.04 }), -.38, .0, -.5, .2);
  const pasta = P.caixa(.32, .25, .05, mat('#8b3b3a'), [-.31, 1.14, -.16], [-.15, .2, .06]); S.add(pasta);
  add(P.carimbo(), .44, 1.2, -.03, 0).scale.setScalar(1.35);
  S.add(P.pilha(.8, 1.035, .1, 6), P.pilha(-.78, 1.035, .12, 4)); const f = P.papel(.24, .32, [['REQUERIMENTO', .16, .03]]); f.position.set(.25, 1.04, .12); f.rotation.set(-Math.PI / 2, 0, .15); S.add(f);
  foco('#ffe6b8', 29, [-1.1, 2.9, 2.6], [0, 1.35, -.5]); foco('#ffc27a', 17, [1.8, 2.8, .2], [0, 1.4, -.6]);
  cam = { p: [0, 1.62, 3.95], a: [-.02, 1.52, 0], fov: 37, foco: 4.2 };
}
if (q === '4') { // mistério: a senha que nunca é chamada
  S.add(P.sala()); add(P.luminaria(0, 0, 0, '#ffe2a8', 2.2), .0, 3.1, -.6);
  const pn = new T.Group(); pn.add(P.caixa(1.35, .82, .14, mat('#2a211d'), null, null, .04)); const t = P.texto(1.22, .7, [['SENHA', .2, .13, '#ffb870'], ['0000', .63, .4, '#ff4a32', '900']], { fundo: '#170a08', luz: .75 }); t.position.z = .074; pn.add(t); add(pn, 0, 2.5, -2.05);
  for (let i = 0; i < 4; i++) S.add(P.cadeira(-1.05 + i * .7, -1.55)); for (let i = 0; i < 4; i++) if (i !== 2) S.add(P.cadeira(-1.05 + i * .7, -.55));
  cartaz(P.texto(.42, .52, [['AGUARDE', .25, .075], ['ser chamado.', .5, .05, '#54452f', '700'], ['SEMPRE.', .75, .075]], { borda: '#5b1f24' }), 1.0, 1.55, -2.15, .03);
  add(P.nivaldo({ maos: [[-.36, .84, .1], [.3, 1.2, .44]], pega: [1, 1], yaw: .3, pitch: .1, olhar: [.25, -.42], palpebra: .3, sobrIn: .12, sobrOut: .06 }), -.08, 0, .55, -.06);
  const s = P.texto(.17, .24, [['SENHA', .2, .034], ['0000', .5, .072, '#a32920'], ['NIVALDO', .8, .034]], { borda: '#a88f63', fundo: '#f7edd0' }); s.position.set(.3, 1.41, 1.2); s.rotation.set(-.12, -.05, .07); S.add(s);
  foco('#ffd9a0', 17, [1.3, 3, 3.0], [0, 1.3, .5], .42); foco('#ffcf90', 9, [0, 3.05, -.3], [0, 0, -1.2], .9); const v = new T.PointLight('#ff4a2c', 2.2, 5); v.position.set(0, 2.4, -1.5); S.add(v);
  cam = { p: [.05, 1.65, 4.6], a: [.02, 1.52, 0], fov: 38, foco: 3.75 };
}
S.add(new T.HemisphereLight('#ffeccb', '#4a2c22', .38)); r.toneMappingExposure = exp;
const C = new T.PerspectiveCamera(cam.fov, W / H, .1, 40); C.position.set(...cam.p); C.lookAt(...cam.a);
const comp = new EffectComposer(r, new T.WebGLRenderTarget(W, H, { samples: 4, type: T.HalfFloatType })); comp.addPass(new RenderPass(S, C));
comp.addPass(new BokehPass(S, C, { focus: cam.foco, aperture: .0022, maxblur: .006 })); comp.addPass(new OutputPass());
comp.addPass(new ShaderPass({ uniforms: { tDiffuse: { value: null } }, vertexShader: 'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'uniform sampler2D tDiffuse;varying vec2 v;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5);}void main(){vec3 c=texture2D(tDiffuse,v).rgb;c*=1.-.42*smoothstep(.35,.85,length((v-.5)*vec2(.9,1.)));c+=(h(v)-.5)*.035;gl_FragColor=vec4(c,1.);}' }));
comp.render(); window.pronto = true;
