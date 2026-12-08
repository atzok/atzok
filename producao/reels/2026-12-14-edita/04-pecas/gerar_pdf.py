"""Gera a isca (grátis) e o guia (pago) da palavra EDITA na identidade v3.
Uso: python3 producao/reels/2026-12-14-edita/04-pecas/gerar_pdf.py [isca|guia]   (sem argumento: os dois)
Saída: isca/edita-isca.pdf, guia/edicao-com-claude-guia.pdf, PNG de cada página para conferência e o kit .zip do produto.
"""
import html, json, re, subprocess, sys, zipfile
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import oferta
from conteudo import ISCA, GUIA, PROMPTS, FONTES

RAIZ = AQUI.parents[3]
CSS = (RAIZ / "producao/identidade/v3/marca.css").as_uri()

ESTILO = """
@page{size:1080px 1350px;margin:0}
html,body{width:1080px}
.pg{width:1080px;height:1350px;position:relative;overflow:hidden;background:var(--fundo);color:var(--texto);page-break-after:always;padding:96px 96px 0}
.topo{position:absolute;left:96px;right:96px;top:64px}
.pe{position:absolute;left:96px;right:96px;bottom:48px;display:flex;justify-content:space-between;font-family:'IBM Plex Mono';font-weight:700;font-size:20px;letter-spacing:.06em;text-transform:uppercase;opacity:.75}
.tit{font-size:124px;margin-top:100px}
.tit .lin{display:block;white-space:nowrap}
.corpo{margin-top:44px;font-size:27px;line-height:1.45}
.corpo p{margin-bottom:22px}
.corpo b{font-weight:700}
.corpo ol,.corpo ul{padding-left:1.3em}.corpo li{margin-bottom:18px}
.corpo table{border-collapse:collapse;width:100%;margin:8px 0 26px}
.corpo td{border-top:2px solid currentColor;padding:16px 14px 16px 0;vertical-align:top;font-size:25px}
.corpo td:first-child{width:250px;white-space:nowrap}
.prob td:first-child{width:300px;white-space:normal}
.nota{font-size:22px;opacity:.85}
code{font-family:'IBM Plex Mono';font-weight:700;background:rgba(34,54,255,.1);padding:0 .25em}
.tema-azul code{background:rgba(255,255,255,.18)}
.cmd{background:var(--tinta);color:#fff;font-size:22px;padding:18px 22px;margin:0 0 16px;font-weight:700;word-break:break-all}
.prompt{background:var(--tinta);color:#fff;font-size:22.5px;line-height:1.5;padding:30px 32px;margin:0 0 30px;position:relative}
.prompt span{display:block;font-weight:700;font-size:19px;letter-spacing:.08em;text-transform:uppercase;color:#9AA3FF;margin-bottom:12px}
.ptit{font-family:'Big Shoulders Display';font-weight:900;text-transform:uppercase;font-size:64px;line-height:1;margin:6px 0 4px}
.pquando{font-weight:700;font-size:21px;letter-spacing:.06em;text-transform:uppercase;opacity:.7;margin-bottom:16px}
.caixa{border:4px solid currentColor;padding:26px 28px;font-size:25px;line-height:1.45}
.arvore{font-family:'IBM Plex Mono';font-weight:500;background:var(--tinta);color:#fff;padding:24px 28px;font-size:22px;line-height:1.55;margin:0 0 24px;white-space:pre}
.passo{display:grid;grid-template-columns:110px 1fr;border-top:2px solid currentColor;padding:22px 0}
.passo .n{font-family:'Big Shoulders Display';font-weight:900;font-size:84px;line-height:.85}
.passo .t{font-family:'Big Shoulders Display';font-weight:900;text-transform:uppercase;font-size:50px;line-height:1}
.passo .d{font-size:25px;margin-top:6px}
.sum{display:grid;grid-template-columns:90px 1fr;border-top:2px solid currentColor;padding:9px 0;font-size:25px;font-weight:700}
.sum .n{opacity:.6}
.lib{display:grid;grid-template-columns:70px 260px 1fr;border-top:2px solid currentColor;padding:14px 0;font-size:24px}
.lib b{font-weight:700}
.botao{display:inline-block;background:#fff;color:var(--azul);font-weight:700;font-size:36px;padding:24px 44px;border-radius:999px}
"""


def titulo(linhas, tam=124, extra=""):
    def lin(l):
        l = html.escape(l)
        l = re.sub(r"\[(.+?)\]", r'<span class="bloco">\1</span>', l)
        return f'<span class="lin">{l}</span>'
    return f'<div class="manchete tit" data-fit style="font-size:{tam}px;{extra}">{"".join(lin(l) for l in linhas)}</div>'


def topo(esq, dir_):
    return f'<div class="topo fio-duplo mono-rotulo" style="font-size:22px"><span>{esq}</span><span>{dir_}</span></div>'


def pe(n, total):
    return f'<div class="pe"><span>@ia.alemdobasico</span><span>{n:02d} / {total:02d}</span></div>'


def bloco_prompt(i):
    nome, quando, texto = PROMPTS[i]
    return (f'<div class="ptit">{html.escape(nome)}</div><div class="pquando">{html.escape(quando)}</div>'
            f'<div class="prompt"><span>prompt · copie e cole no Claude Code</span>{html.escape(texto)}</div>')


def pagina(p, n, total, serie):
    t = p["tipo"]
    if t == "capa":
        tema = "azul"
        c = (topo(serie, p["rotulo"]) + titulo(p["linhas"], 270, "margin-top:170px;line-height:.92")
             + f'<div class="corpo mono" style="font-size:34px;max-width:760px;line-height:1.35">{html.escape(p["sub"])}</div>'
             + '<div class="pe" style="opacity:1;font-size:26px"><span>IA além do básico</span><span>@ia.alemdobasico</span></div>')
        return tema, c
    if t == "texto":
        return ("branco", topo(serie, p["rotulo"]) + titulo(p["titulo"]) + f'<div class="corpo">{p["corpo"]}</div>' + pe(n, total))
    if t == "fluxo":
        passos = "".join(f'<div class="passo"><div class="n">{i + 1}</div><div><div class="t">{html.escape(a)}</div><div class="d">{html.escape(b)}</div></div></div>'
                         for i, (a, b) in enumerate(p["passos"]))
        return ("azul", topo(serie, p["rotulo"]) + titulo(p["titulo"], 110) + f'<div class="corpo" style="margin-top:50px">{passos}</div>' + pe(n, total))
    if t == "prompts":
        corpo = "".join(bloco_prompt(i) for i in p["idx"]) + p.get("depois", "")
        return ("branco", topo(serie, p["rotulo"]) + f'<div class="corpo" style="margin-top:110px">{corpo}</div>' + pe(n, total))
    if t == "sumario":
        itens = [(i + 1, q.get("rotulo", {"biblioteca": "Biblioteca de prompts", "fim": "Uso e contato"}.get(q["tipo"]))) for i, q in enumerate(GUIA) if q["tipo"] not in ("capa", "sumario")]
        lista = "".join(f'<div class="sum"><span class="n">{k:02d}</span><span>{html.escape(r)}</span></div>' for k, r in itens)
        return ("branco", topo(serie, "Sumário") + titulo(["O que tem [aqui]"], 110) + f'<div class="corpo" style="margin-top:36px">{lista}</div>' + pe(n, total))
    if t == "biblioteca":
        lista = "".join(f'<div class="lib"><b>{i + 1:02d}</b><b>{html.escape(a)}</b><span>{html.escape(b)}</span></div>' for i, (a, b, _) in enumerate(PROMPTS))
        return ("branco", topo(serie, "Biblioteca de prompts") + titulo(["Os [10] prompts"], 110)
                + f'<div class="corpo">{lista}<p style="margin-top:26px">Todos estão no arquivo <code>prompts.md</code> do kit, prontos para copiar. Troque o que está entre [colchetes] pelo seu estilo.</p></div>' + pe(n, total))
    if t == "fim":
        return ("azul", topo(serie, "Uso e contato") + titulo(["Agora é", "[editar]"], 200)
                + f'''<div class="corpo" style="font-size:24px">
<p>Este guia e o kit são para você usar nos seus vídeos e nos de clientes. Não revenda nem distribua os arquivos.</p>
<p>Preços, planos e recursos do Claude mudam. Antes de comprar um plano, confira em claude.com/pricing. {html.escape(FONTES)}.</p>
<p>Comprou e não gostou? Pelo Código de Defesa do Consumidor (art. 49), você pode desistir em até 7 dias da compra, pela plataforma onde comprou.</p>
<p>{html.escape(oferta.CONTATO)}.</p>
<p>Perfil independente, sem vínculo com a Anthropic. Claude e Claude Code são marcas da Anthropic.</p></div>''' + pe(n, total))
    if t == "oferta":
        return ("azul", topo(serie, "Quer o resto?") + titulo([oferta.NOME_PRODUTO.split()[0], " ".join(oferta.NOME_PRODUTO.split()[1:-1]) or "com", f"[{oferta.NOME_PRODUTO.split()[-1]}]"], 110)
                + f'''<div class="corpo" style="font-size:25px">
<p>{html.escape(oferta.SUBTITULO_PRODUTO.capitalize())}. Aqui você viu 3 prompts. No guia completo:</p>
<ul><li>instalação passo a passo, do zero</li><li>os 10 prompts: cortar, reenquadrar, legendar, animar, áudio, capa e revisão</li>
<li>a receita "edita o reel" que encadeia tudo com as suas aprovações</li><li>problemas comuns (vídeo de celular, HDR, legenda atrasada)</li>
<li>kit com modelo de pasta, CLAUDE.md de estilo e checklist</li></ul>
<p style="margin-top:24px"><a class="botao" style="text-decoration:none" href="{html.escape(oferta.LINK_DE_VENDA)}">{html.escape(oferta.PRECO)} · Saiba mais →</a></p>
<p class="nota" style="margin-top:18px">{html.escape(oferta.PRECO_NOTA)} · toque no botão para abrir a página na Hotmart<br>Precisa de Claude Pro ou acima. Perfil independente, sem vínculo com a Anthropic.</p></div>''' + pe(n, total))
    raise ValueError(t)


def montar(paginas, serie, pasta, nome):
    pasta.mkdir(parents=True, exist_ok=True)
    total = len(paginas)
    corpo = "".join(f'<section class="pg tema-{tema}">{c}</section>' for tema, c in (pagina(p, i + 1, total, serie) for i, p in enumerate(paginas)))
    doc = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{serie}</title><link rel="stylesheet" href="{CSS}"><style>{ESTILO}</style></head><body>{corpo}</body></html>'
    (pasta / "documento.html").write_text(doc, encoding="utf-8")
    subprocess.run(["node", str(AQUI / "render_pdf.cjs"), str(pasta / "documento.html"), str(pasta / nome), str(pasta)], check=True)


def kit():
    pasta = AQUI / "produto" / "edicao-com-claude"
    (pasta).mkdir(parents=True, exist_ok=True)
    md = ["# Prompts · Edição com Claude", "", "Copie, troque o que está entre [colchetes] e cole no Claude Code, dentro da pasta do vídeo.", ""]
    for i, (a, b, c) in enumerate(PROMPTS):
        md += [f"## {i + 1:02d} · {a} ({b})", "", "```", c, "```", ""]
    (pasta / "prompts.md").write_text("\n".join(md), encoding="utf-8")
    for f in ["CLAUDE.md", "checklist-revisao.md", "LEIAME.md"]:
        (pasta / f).write_text((AQUI / "kit" / f).read_text(encoding="utf-8"), encoding="utf-8")
    guia = AQUI / "guia" / "edicao-com-claude-guia.pdf"
    z = AQUI / "produto" / oferta.ARQUIVO_ZIP
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(guia, "edicao-com-claude/guia-edicao-com-claude.pdf")
        for f in sorted(pasta.iterdir()):
            zf.write(f, f"edicao-com-claude/{f.name}")
        for d in ["bruto", "audio", "cortes", "animacao", "efeitos", "musica", "final"]:
            zf.writestr(f"edicao-com-claude/modelo-de-pasta/meu-reel/{d}/.mantem", "")
        zf.write(pasta / "CLAUDE.md", "edicao-com-claude/modelo-de-pasta/meu-reel/CLAUDE.md")
    print("ok", z)


if __name__ == "__main__":
    oferta.avisar_placeholders()
    qual = sys.argv[1:] or ["isca", "guia"]
    if "isca" in qual:
        montar(ISCA, "Edita · grátis", AQUI / "isca", "edita-isca.pdf")
    if "guia" in qual:
        montar(GUIA, "Edição com Claude", AQUI / "guia", "edicao-com-claude-guia.pdf")
        kit()
