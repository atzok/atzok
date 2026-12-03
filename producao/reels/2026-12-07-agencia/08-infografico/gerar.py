"""Infográfico 1080x1350: os 17 agentes da agência (nome, quando usar, comando). Identidade v2."""
import subprocess, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
FONTES = (AQUI / "../../../identidade/v2/fonts").resolve()
MASC = (AQUI / "../../../identidade/pacote-v1/mascote/caio-8bit-normal.svg").resolve()
PAPEL, TINTA, LARANJA = "#F3EFE6", "#141414", "#EB4E12"
AG = [
 ("Gerente de projetos", "Comanda do início ao fim", "gerente-de-projetos", "Comando"),
 ("Atendimento", "Recebe o cliente e faz o briefing", "atendimento", "Estratégia"),
 ("Pesquisador", "Analisa perfil e concorrentes", "pesquisador", "Estratégia"),
 ("Estrategista", "Define pilares, metas e tom", "estrategista", "Estratégia"),
 ("Planejador editorial", "Monta o calendário do mês", "planejador-editorial", "Conteúdo"),
 ("Redator", "Escreve legendas e ganchos", "redator", "Conteúdo"),
 ("Roteirista", "Roteiros com gancho de 3 s", "roteirista", "Conteúdo"),
 ("Curador de referências", "Monta o moodboard do cliente", "curador-de-referencias", "Criação"),
 ("Diretor de arte", "Cria a direção visual", "diretor-de-arte", "Criação"),
 ("Designer", "Faz posts, carrosséis e capas", "designer", "Criação"),
 ("Editor de vídeo", "Monta reels e legendas", "editor-de-video", "Criação"),
 ("Diretor de criação", "Aprova antes de ir ao cliente", "diretor-de-criacao", "Qualidade"),
 ("Revisor de texto", "Corrige português e tom", "revisor-de-texto", "Qualidade"),
 ("Revisor de design", "Confere legibilidade e marca", "revisor-de-design", "Qualidade"),
 ("Compliance", "Checa CONAR, CDC e LGPD", "compliance", "Qualidade"),
 ("Produtor de entrega", "Monta o pacote final pro cliente", "produtor-de-entrega", "Entrega"),
 ("Analista de resultados", "Mede o mês e ajusta a rota", "analista-de-resultados", "Entrega"),
]
linhas = "".join(f"""<tr><td class=n>{i:02d}</td><td class=a><b>{a}</b><i>{nuc}</i></td><td class=q>{q}</td><td class=c>@agent-{c}</td></tr>"""
                 for i, (a, q, c, nuc) in enumerate(AG, 1))
masc = MASC.read_text()
html = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:'Archivo Black';src:url('{FONTES}/ArchivoBlack-400.woff2')}}
@font-face{{font-family:Inter;font-weight:500;src:url('{FONTES}/Inter-500.woff2')}}
@font-face{{font-family:Inter;font-weight:700;src:url('{FONTES}/Inter-700.woff2')}}
@font-face{{font-family:'Space Mono';font-weight:400;src:url('{FONTES}/SpaceMono-400.woff2')}}
@font-face{{font-family:'Space Mono';font-weight:700;src:url('{FONTES}/SpaceMono-700.woff2')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:{PAPEL};color:{TINTA};font-family:Inter;position:relative;overflow:hidden;
 background-image:linear-gradient(rgba(20,20,20,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(20,20,20,.05) 1px,transparent 1px);background-size:72px 72px}}
.top{{position:absolute;left:56px;top:52px;right:56px}}
.rot{{font-family:'Space Mono';font-size:20px;letter-spacing:.14em;text-transform:uppercase}}
h1{{font-family:'Archivo Black';font-weight:400;font-size:92px;line-height:.9;letter-spacing:-.035em;margin-top:14px}}
h1 em{{font-style:normal;color:{LARANJA}}}
.sub{{font-size:27px;font-weight:500;margin-top:14px}}
.masc{{position:absolute;right:56px;top:40px;width:132px}} .masc svg{{width:100%;height:auto;display:block}}
table{{position:absolute;left:56px;right:56px;top:318px;width:968px;border-collapse:separate;border-spacing:0 4px}}
th{{text-align:left;padding:0 0 4px}} th span{{display:inline-block;background:{TINTA};color:{PAPEL};font-family:'Space Mono';font-weight:700;font-size:15px;letter-spacing:.08em;padding:5px 12px;border-radius:6px;text-transform:uppercase}}
td{{background:rgba(255,255,255,.55);height:41px;vertical-align:middle;padding:0 12px;border-top:2px solid {TINTA};border-bottom:2px solid {TINTA}}}
td.n{{width:52px;font-family:'Space Mono';font-weight:700;font-size:18px;text-align:center;border-left:2px solid {TINTA};border-radius:8px 0 0 8px;background:{TINTA};color:{PAPEL}}}
td.a{{width:290px}} td.a b{{font-weight:700;font-size:19px;display:block;line-height:1.05}} td.a i{{font-style:normal;font-family:'Space Mono';font-size:13px;color:{LARANJA};letter-spacing:.04em;text-transform:uppercase}}
td.q{{white-space:nowrap;width:300px;font-size:17.5px;font-weight:500}}
td.c{{white-space:nowrap;font-family:'Space Mono';font-size:14.5px;color:{LARANJA};font-weight:700;border-right:2px solid {TINTA};border-radius:0 8px 8px 0}}
.cta{{position:absolute;left:56px;right:56px;bottom:56px;height:84px;background:{LARANJA};border:3px solid {TINTA};border-radius:16px;box-shadow:6px 6px 0 {TINTA};
 display:flex;align-items:center;justify-content:space-between;padding:0 28px}}
.cta b{{font-family:'Archivo Black';font-weight:400;font-size:38px;letter-spacing:-.02em}}
.cta span{{font-family:'Space Mono';font-size:18px;text-align:right;line-height:1.3}}
.rod{{position:absolute;left:56px;bottom:20px;font-family:'Space Mono';font-size:15px;opacity:.7}}
</style>
<div class=top><div class=rot>@ia.alemdobasico · Claude Code</div>
<h1>17 agentes<br>de social <em>media</em></h1>
<p class=sub>Uma agência inteira dentro do Claude. Quem faz o quê:</p></div>
<div class=masc>{masc}</div>
<table><tr><th></th><th><span>Agente</span></th><th><span>Quando usar</span></th><th><span>Comando</span></th></tr>{linhas}</table>
<div class=cta><b>Comenta AGÊNCIA</b><span>e recebe a agência<br>por dentro na DM</span></div>
<div class=rod>perfil independente, sem vínculo com a Anthropic</div>"""
(AQUI / "infografico.html").write_text(html)
subprocess.run(["node", "-e", f"""
const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1350}},deviceScaleFactor:1}});
await p.goto('file://{AQUI}/infografico.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{AQUI}/infografico.png'}});await b.close();}})();"""], check=True)
print("ok")
