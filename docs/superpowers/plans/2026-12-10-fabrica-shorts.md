# Fábrica de Shorts (canal família) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn a story theme into a ready-to-post vertical Short (MP4 + capa + título + checklist) using the approved code-drawn family, plus a 48h metrics analyzer.

**Architecture:** Node ESM scripts under `canal/`. The free LLM (via `tools/ia.sh`) writes a JSON roteiro the owner approves; ElevenLabs voices each line; a pure timeline maps lines to frames; a browser page draws each frame from the SVG character library, and Playwright screenshots frames piped into ffmpeg with the audio. Two project skills wrap the CLI.

**Tech Stack:** Node 22 (ESM, `node:test`), Playwright (preinstalled Chromium), ffmpeg/ffprobe, ElevenLabs REST (proxy injects the key), OmniRoute via `tools/ia.sh`.

**Spec:** `docs/superpowers/specs/2026-12-10-canal-infantil-design.md`

**Deviation from spec (builder's call, allowed by spec fallback):** render with Playwright frame capture + ffmpeg as the *primary* engine, not HyperFrames. Reason: zero new dependencies and already proven in this container; HyperFrames is not installed.

## Global Constraints
- Video 1080×1920, 30 fps, 30–50 s total; capa PNG 1080×1920.
- Background: purple radial gradient `#a07cf0 → #7046d0 55% → #4a2a9e`.
- Characters: only `caetano`, `mae`, `duda`, `vovo`, `pipoca`. Expressions: only `normal`, `choque`, `risada`, `choro`, `raiva`, `estrela`.
- Título: ≤ 50 characters, no `#`, starts with `E se`, `Quem` or the idea; one word in CAPS when possible.
- Frame 0: close-up face already reacting (`choque` or `estrela`) with the title on top.
- No "se inscreve" anywhere. Last line asks for a one-word comment ("Comenta …").
- Ending loops: the final beat returns to the frame-0 pose.
- No third-party brand names (Roblox, Minecraft…) in título, capa or falas.
- Heavy text generation goes through `tools/ia.sh`, never through Claude.
- Checklist: schedule 08:00, related video → a long video, empty description, no tags, AI disclosure = não, audience = "não é para crianças".

## Review Focus
1. LLM returns prose around the JSON or broken JSON → extract the first `{…}` block; on failure retry once, then exit with a clear error (test in Task 2).
2. Título over 50 chars, with `#`, or with a brand name → validation rejects with the reason (Task 2).
3. Long fala → legenda wraps to at most 3 lines and stays inside the safe area (Task 5 test).
4. ElevenLabs error/quota → `produzir` stops before rendering and says which line failed, with no half-written mp4 (Task 4 test with a fake fetch).
5. Theme with accents/punctuation → slug is ASCII kebab-case (`"E se a Vovó…"` → `e-se-a-vovo`) (Task 6 test).

---

### Task 1: Character module with mouth control

**Files:**
- Create: `canal/personagens/personagens.js` (move `C`, `hairBack`, `hairFront`, `person`, `dog` out of `familia.html`)
- Modify: `canal/personagens/familia.html` (load `lib.js` then `personagens.js`; keep the gallery render)
- Modify: `canal/personagens/lib.js` (export guard: `if (typeof module!=='undefined') module.exports={...}` not needed; tests load via `vm`)
- Test: `canal/test/personagens.test.mjs`

**Interfaces:**
- Produces (browser globals, also loadable in `node:vm`): `person(key, expr, opts?) -> string` (SVG), `dog(expr, opts?) -> string`, `C` (cast config), `E` (expressions). `opts = { boca?: 'auto'|'aberta'|'fechada', piscando?: boolean, pose?: {bracoE?:number, bracoD?:number, maoE?:'aberta'|'fechada', maoD?:'aberta'|'fechada', pernaE?:number, pernaD?:number} }` (angles in degrees, override the expression's arms; legs rotate at the hip). `'aberta'` draws mouth `o`; `'fechada'` draws `smile`; `'auto'` uses the expression's mouth.

- [ ] **Step 1: Write failing test** — load `lib.js` + `personagens.js` into one `vm` context; assert for every cast key × every expression `person()` returns a string starting with `<svg` and containing `</svg>`; assert `person('caetano','normal',{boca:'aberta'})` contains `#6e1626` (open mouth fill) and `{boca:'fechada'}` does not; assert `{piscando:true}` output contains no `#3f8f3a` iris.
- [ ] **Step 2:** `node --test canal/test/` → FAIL (file missing).
- [ ] **Step 3:** Implement the move and the `opts` handling (blink = render `eye(...,{closed:1})`).
- [ ] **Step 4:** `node --test canal/test/` → PASS; render `familia.html` and confirm it looks identical to `familia.png`.
- [ ] **Step 5:** Commit `feat(canal): character module with mouth and blink control`.

### Task 1b: Cenários

**Files:** Create `canal/personagens/cenarios.js`; Test `canal/test/cenarios.test.mjs`

**Interfaces:** Produces browser/vm global `cenario(nome) -> string` (SVG 1080×1920, ground line at y=1500) and `CENARIOS = ['rua','sala','cozinha','quarto','parque','escola']`.

- [ ] Test: every name returns `<svg`…`</svg>`; unknown name throws. Implement, render a gallery PNG and check visually. Commit `feat(canal): scene backgrounds`.

### Task 2: Roteiro (prompt, parse, validate)

**Files:**
- Create: `canal/fabrica/roteiro.mjs`
- Test: `canal/test/roteiro.test.mjs`

**Interfaces:**
- Produces:
  - `type Roteiro = { tema, titulo, capa:{linha1, linha2, personagem, expressao}, cenas:[{personagem, expressao, cenario, fala}], comentario }`
  - `promptRoteiro(tema: string) -> string` — Portuguese prompt embedding every Global Constraint and asking for JSON only, 6–10 cenas, first cena `choque`/`estrela`, last fala = `"Comenta <comentario>!"`.
  - `extrairJSON(texto: string) -> object` — throws `Error('JSON inválido')`.
  - `validarRoteiro(r) -> string[]` — list of problems, empty = ok.
  - `gerarRoteiro(tema, ia = chamarIA) -> Promise<Roteiro>` — `chamarIA(prompt)` spawns `tools/ia.sh`; on invalid JSON or problems, retries once with the problems appended; then throws.

- [ ] **Step 1: Failing tests**: `extrairJSON('bla {"a":1} bla')` → `{a:1}`; `extrairJSON('nada')` throws; `validarRoteiro` flags: título 51 chars, título with `#`, título containing `Roblox`, unknown personagem `tio`, unknown expressão `medo`, unknown cenário `lua`, first cena `normal`, last fala not starting with `Comenta`, any fala containing `inscrev`; valid fixture → `[]`. `gerarRoteiro` with fake `ia` returning broken then valid → resolves; broken twice → rejects.
- [ ] **Step 2:** run → FAIL. **Step 3:** implement. **Step 4:** run → PASS.
- [ ] **Step 5:** Smoke: `node -e "import('./canal/fabrica/roteiro.mjs').then(m=>m.gerarRoteiro('E se a vovó virasse gamer').then(r=>console.log(JSON.stringify(r,null,1))))"` → valid roteiro printed.
- [ ] **Step 6:** Commit `feat(canal): roteiro generation and validation`.

### Task 3: Timeline and lip-sync envelope (pure)

**Files:**
- Create: `canal/fabrica/timeline.mjs`
- Test: `canal/test/timeline.test.mjs`

**Interfaces:**
- Produces:
  - `envelope(pcm: Int16Array, sampleRate: number, fps: number) -> number[]` — RMS per frame window normalized to 0..1 by the max.
  - `montarTimeline(roteiro, duracoes: number[], fps = 30) -> { fps, totalFrames, gap, cenas:[{inicio, fim, personagem, expressao, fala}], loop:{inicio, fim} }` — 6-frame gap between cenas; a 18-frame `loop` beat at the end that reuses cena 0's personagem/expressão (no audio).

- [ ] **Step 1: Failing tests**: silent buffer → all zeros; half-silent/half-loud buffer at 8000 Hz/30 fps → first half < 0.05, second half > 0.9; `montarTimeline` with durations `[1, 2]` at 30 fps → cena0 `0–30`, cena1 `36–96`, loop `102–120`, `totalFrames 120`; loop.personagem equals cena0's.
- [ ] **Step 2:** FAIL. **Step 3:** implement. **Step 4:** PASS. **Step 5:** Commit `feat(canal): timeline and lip-sync envelope`.

### Task 4: Voices (ElevenLabs) and audio track

**Files:**
- Create: `canal/fabrica/voz.mjs`, `canal/fabrica/vozes.json`
- Test: `canal/test/voz.test.mjs`

**Interfaces:**
- Consumes: `Roteiro` (Task 2), `envelope` (Task 3).
- Produces:
  - `vozes.json`: `{ "caetano": "<voice_id>", "mae": "...", "duda": "...", "vovo": "...", "pipoca": "<voice_id or same as caetano>" }` — pick via `GET https://api.elevenlabs.io/v1/voices` (send a dummy `xi-api-key`; proxy replaces it): child-like voice for caetano, adult female for mae, teen female for duda, elderly female for vovo.
  - `sintetizar(texto, personagem, saidaMp3, fetchImpl = fetch) -> Promise<number>` — `POST /v1/text-to-speech/{id}` with `model_id: "eleven_multilingual_v2"`; returns duration in seconds via `ffprobe`. Throws `Error('Voz falhou na fala N: …')` on non-200.
  - `montarAudio(mp3s: string[], timeline, saidaWav) -> Promise<number[][]>` — ffmpeg places each mp3 at its cena `inicio/fps` (adelay + amix), writes 44.1 kHz WAV; returns per-cena envelopes (decode each to s16le mono 8 kHz, call `envelope`).

- [ ] **Step 1: Failing tests**: fake `fetchImpl` returning 429 → `sintetizar` rejects with message containing `429`; integration (skipped if `SKIP_NET=1`): `sintetizar('Oi, vovó!','caetano',tmp)` → file exists, duration between 0.3 and 5.
- [ ] **Step 2:** FAIL. **Step 3:** implement + fill `vozes.json`. **Step 4:** PASS.
- [ ] **Step 5:** Commit `feat(canal): ElevenLabs voices and audio track`.

### Task 5: Scene page, video render, capa

**Files:**
- Create: `canal/fabrica/cena.html`, `canal/fabrica/cena.js`, `canal/fabrica/render.mjs`
- Test: `canal/test/render.test.mjs`

**Interfaces:**
- Consumes: `person/dog` (Task 1), timeline (Task 3), envelopes (Task 4).
- Produces:
  - In `cena.js` (browser): `window.setup({timeline, envelopes, roteiro})`, `window.renderFrame(f)`, `window.renderCapa()`.
  - Frame rules: 1080×1920 purple background; cena's `cenario(...)` behind; speaking character standing on the ground line (one on screen at a time); talking gestures: arms alternate small waves and hands open/close every 15 frames while speaking; mouth `aberta` when envelope > 0.25 else `fechada`; blink 4 frames every 90 frames; vertical bounce `sin` ±8 px; legenda white 64 px Arial Black with 8 px black stroke, centered at y≈1150, wrapped to ≤ 3 lines inside 80 px side margins.
  - Frame 0..14 and the loop beat: close-up (character scaled ×2.2, face filling the top half) with `titulo` in yellow `#ffd23f` 84 px, black stroke, at top.
  - Capa: same close-up, `capa.linha1` white / `capa.linha2` yellow, 2 lines, character in `capa.expressao`.
  - `render.mjs`: `renderVideo({timeline, envelopes, roteiro, audioWav, saidaMp4}) -> Promise<void>` (Playwright page 1080×1920 DPR 1 → PNG per frame piped to `ffmpeg -f image2pipe -r 30 -i - -i audio -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest`; writes to `saida.tmp.mp4` then renames); `renderCapa({roteiro, saidaPng}) -> Promise<void>`.

- [ ] **Step 1: Failing tests**: fixture roteiro with 2 cenas, timeline from durations `[1,1]`, zero envelopes, silent 3 s WAV generated with `ffmpeg -f lavfi anullsrc` → `renderVideo` output exists; `ffprobe` reports 1080×1920 and duration within 0.2 s of `totalFrames/30`; `renderCapa` PNG is 1080×1920; a fala of 200 chars → `page.evaluate` of the legenda element's line count ≤ 3 and its bounding box inside x∈[80,1000].
- [ ] **Step 2:** FAIL. **Step 3:** implement. **Step 4:** PASS; open frame 0 and capa PNGs and check visually.
- [ ] **Step 5:** Commit `feat(canal): scene renderer, video and capa`.

### Task 6: Episode CLI and checklist

**Files:**
- Create: `canal/fabrica/episodio.mjs`, `canal/fabrica/checklist.mjs`
- Test: `canal/test/episodio.test.mjs`

**Interfaces:**
- Consumes: Tasks 2–5.
- Produces:
  - `slug(texto) -> string` (ASCII kebab, ≤ 40 chars).
  - `checklist(roteiro) -> string` markdown with every checklist item from Global Constraints plus the título.
  - CLI: `node canal/fabrica/episodio.mjs roteiro "<tema>"` → creates `canal/episodios/AAAA-MM-DD-<slug>/roteiro.json`, prints it for owner approval. `node canal/fabrica/episodio.mjs produzir <pasta>` → `audio/*.mp3`, `video.mp4`, `capa.png`, `titulo.txt`, `checklist.md`; refuses if `roteiro.json` fails `validarRoteiro`.

- [ ] **Step 1: Failing tests**: `slug('E se a Vovó virasse GAMER?!')` → `e-se-a-vovo-virasse-gamer`; `checklist(fixture)` contains `08:00`, `não é para crianças`, `descrição em branco`, the título.
- [ ] **Step 2:** FAIL. **Step 3:** implement. **Step 4:** PASS.
- [ ] **Step 5:** End-to-end: `roteiro "E se a vovó virasse gamer"` then `produzir` → watch `video.mp4` (30–50 s, voices, mouths move, loop) and check `capa.png`.
- [ ] **Step 6:** Commit `feat(canal): episode CLI and posting checklist`.

### Task 7: 48h analysis

**Files:**
- Create: `canal/analise/analise.mjs`
- Test: `canal/test/analise.test.mjs`

**Interfaces:**
- Produces: `diagnostico({continuaram, duracaoMedia, duracaoVideo, quedaSegundo, views}) -> string[]` (rule-based: `continuaram < 75` → hook problem on frame 0/first 3 s; `duracaoMedia/duracaoVideo < 0.8` → story drags, cite `quedaSegundo`); `analisar(numeros, roteiro?, ia) -> Promise<string>` sends the rules' output + numbers + the fala at `quedaSegundo` (from `roteiro.json` + timeline) to `tools/ia.sh` for 3 concrete changes. CLI: `node canal/analise/analise.mjs <pasta-episodio> '<json numeros>'`.

- [ ] **Step 1: Failing tests**: `{continuaram:82.2, duracaoMedia:49, duracaoVideo:49}` → `[]`; `{continuaram:63.8,…}` → one item mentioning `primeiro quadro`; `{duracaoMedia:20, duracaoVideo:45, quedaSegundo:12}` → item mentioning `12`.
- [ ] **Step 2:** FAIL. **Step 3:** implement. **Step 4:** PASS. **Step 5:** Commit `feat(canal): 48h metrics analysis`.

### Task 8: Skills and graph

**Files:**
- Create: `.claude/skills/fabrica-shorts/SKILL.md`, `.claude/skills/analise-48h/SKILL.md`

- [ ] **Step 1:** `fabrica-shorts`: when to use (owner gives a theme), steps = run `roteiro`, show título + falas to the owner in Portuguese and wait for approval/edits (edit `roteiro.json`), run `produzir`, send `video.mp4` + `capa.png`, paste `titulo.txt` and `checklist.md`. Rule: never write the roteiro with Claude; use the CLI.
- [ ] **Step 2:** `analise-48h`: ask for the 4 Studio numbers, run the CLI, reply with the result in ≤ 8 lines.
- [ ] **Step 3:** `node --test canal/test/` → all PASS; run `graphify update .`.
- [ ] **Step 4:** Commit `feat(canal): fabrica-shorts and analise-48h skills` and push.
