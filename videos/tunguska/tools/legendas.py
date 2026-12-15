#!/usr/bin/env python3
"""Gera compositions/legendas.html (karaokê Montserrat Black, palavra ativa amarela)
a partir de assets/audio/words.json. Uso: python3 tools/legendas.py  (na pasta do projeto)."""
import json, html, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
words = json.load(open(ROOT / "assets/audio/words.json"))
DUR = 57.2
HIDE = [(0, 0.6), (25.45, 28.1), (51.1, DUR)]   # cena "quase" e cartela final: sem legenda
MAXW = 3

def hidden(w):
    return any(a <= w["start"] < b for a, b in HIDE)

groups, cur = [], []
for i, w in enumerate(words):
    if hidden(w):
        if cur: groups.append(cur); cur = []
        continue
    cur.append(w)
    nxt = words[i + 1] if i + 1 < len(words) else None
    brk = (len(cur) >= MAXW or re.search(r"[.,!?:;…]$", w["text"]) or nxt is None
           or nxt["start"] - w["end"] >= 0.15 or hidden(nxt))
    if brk: groups.append(cur); cur = []
if cur: groups.append(cur)

spans, js = [], []
prev_end = 0.1
for gi, g in enumerate(groups):
    st = max(prev_end, g[0]["start"] - 0.05, 0.1)
    nxt_start = groups[gi + 1][0]["start"] - 0.05 if gi + 1 < len(groups) else DUR
    en = min(g[-1]["end"] + 0.3, nxt_start)
    for a, b in HIDE:
        if st < a < en: en = a
    en = round(en, 3); st = round(st, 3); prev_end = en
    ws = []
    for wi, w in enumerate(g):
        txt = html.escape(w["text"].upper().replace("...", "…"))
        ws.append(f'<span class="w" id="lg{gi}w{wi}">{txt}</span>')
        on = round(w["start"], 3)
        off = round(g[wi + 1]["start"], 3) if wi + 1 < len(g) else round(en, 3)
        js.append(f'tl.set("#lg{gi}w{wi}", {{ color: "#FFD400" }}, {on});')
        if wi + 1 < len(g): js.append(f'tl.set("#lg{gi}w{wi}", {{ color: "#ffffff" }}, {off});')
    spans.append(f'    <div id="lg{gi}" class="grp clip" data-start="{st}" data-duration="{round(en - st, 3)}" data-track-index="1">{" ".join(ws)}</div>')
    js.append(f'fit("#lg{gi}"); tl.fromTo("#lg{gi}", {{ scale: 0.9, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.12, ease: "power2.out" }}, {st});')

out = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .grp {{ position: absolute; left: 0; width: 1080px; top: 1110px; text-align: center; overflow: visible;
      font-family: Montserrat, sans-serif; font-weight: 900; font-size: 68px; line-height: 1.1; color: #fff;
      text-shadow: 0 3px 0 rgba(0,0,0,.55), 0 6px 22px rgba(0,0,0,.85); }}
    .grp .w {{ display: inline-block; }}
  </style>
  <div id="root" data-composition-id="legendas" data-width="1080" data-height="1920">
{chr(10).join(spans)}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      function fit(sel) {{
        const el = document.querySelector(sel);
        const f = window.__hyperframes && window.__hyperframes.fitTextFontSize;
        if (f) {{ const r = f(el.textContent, {{ fontFamily: "Montserrat", fontWeight: 900, maxWidth: 820, baseSize: 66, minSize: 44 }}); if (r && r.fontSize) el.style.fontSize = r.fontSize + "px"; }}
      }}
      {(chr(10) + "      ").join(js)}
      window.__timelines["legendas"] = tl;
    }})();
  </script>
</template>
'''
(ROOT / "compositions/legendas.html").write_text(out)
print(len(groups), "grupos")
