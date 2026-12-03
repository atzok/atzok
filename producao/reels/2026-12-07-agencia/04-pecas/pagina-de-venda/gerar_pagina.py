"""Página de venda estática do pacote AGÊNCIA · IA além do básico (@ia.alemdobasico).

Gera index.html (celular primeiro, identidade v2), copia as fontes para fonts/ (a pasta sobe
junto com a página) e um PNG de conferência em 390 px de largura (conferencia-390.png).

Preço, links e dados do vendedor vêm de ../oferta.py. Não há script, rastreador nem formulário:
o botão só leva ao checkout (LINK_DE_VENDA).

    python3 producao/reels/2026-12-07-agencia/04-pecas/pagina-de-venda/gerar_pagina.py
"""
from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PECAS = AQUI.parent
RAIZ = AQUI.parents[4]
sys.path.insert(0, str(RAIZ / "producao" / "pipeline"))
sys.path.insert(0, str(PECAS))
import marca as M  # noqa: E402
import oferta as O  # noqa: E402

FONTES_PAGINA = AQUI / "fonts"


def fluido(svg: str) -> str:
    return re.sub(r'^<svg([^>]*?) width="\d+" height="\d+"', r"<svg\1", svg, count=1)


def copiar_fontes() -> None:
    FONTES_PAGINA.mkdir(exist_ok=True)
    for arq in list(M.FONT_FILES.values()) + ["OFL-ArchivoBlack.txt", "OFL-Inter.txt", "OFL-SpaceMono.txt"]:
        shutil.copy2(M.FONTES / arq, FONTES_PAGINA / arq)


def botao(texto: str) -> str:
    return f'<a class="botao" href="{O.LINK_DE_VENDA}">{texto} <span aria-hidden="true">→</span></a>'


FAQ = [
    ("Preciso saber programar?",
     "Não. Você copia uma pasta para o computador e conversa com o Claude Code em português. "
     "Para instalar, são poucos comandos no terminal, e o guia mostra cada um."),
    ("A assinatura do Claude vem junto?",
     "Não. O pacote traz os agentes e o guia. Para usar, você precisa do Claude Code, que vem nos planos pagos "
     "do Claude ou numa conta do Console, com cobrança por uso. Confira em "
     '<a href="https://claude.com/pricing">claude.com/pricing</a> antes de comprar.'),
    ("Serve para o meu nicho?",
     "Os agentes vêm afinados para saúde, estética e negócio local. Para outro nicho, você edita os arquivos: "
     "é texto comum, e o guia mostra onde mexer."),
    ("Os agentes publicam ou mandam mensagem sozinhos?",
     "Não. Eles preparam o trabalho e param nos portões. Nada vai para o cliente nem para a rede social sem você mandar."),
    ("E se eu me arrepender?",
     "Você tem 7 dias a partir da compra para desistir e receber o valor de volta (art. 49 do Código de Defesa do Consumidor). "
     f"O pedido é feito pela plataforma onde você comprou ou pelo contato no fim da página."),
    ("Isso é da Anthropic?",
     "Não. É um material do perfil independente @ia.alemdobasico, sem vínculo com a Anthropic. "
     "Claude e Claude Code são produtos da Anthropic, citados só para dizer onde os agentes rodam."),
]


def html() -> str:
    masc = fluido(M.mascote_svg("brilho"))
    pix = M.pixel_svg("AGÊNCIA", cel=6, cor=M.LARANJA)
    faq = "".join(f"<details open><summary>{q}</summary><p>{r}</p></details>" for q, r in FAQ)
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{O.NOME_PRODUTO} · {O.SUBTITULO_PRODUTO} · IA além do básico</title>
<meta name="description" content="{O.SUBTITULO_PRODUTO}. Pacote com os agentes e o guia de instalação e uso. {O.PRECO}.">
<style>
{M.font_face_css('fonts')}
*{{margin:0;padding:0;box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%}}
body{{background:{M.PAPEL};color:{M.TINTA};font-family:'Inter',system-ui,sans-serif;font-size:17px;line-height:1.5;
  -webkit-font-smoothing:antialiased;{M.grade_css('rgba(20,20,20,.05)', 40)}}}
a{{color:inherit}}
.w{{max-width:560px;margin:0 auto;padding:0 22px}}
header{{padding:20px 0 0}}
header .w{{display:flex;justify-content:space-between;align-items:center}}
.marca{{font-family:'Archivo Black';font-size:20px;line-height:.95;letter-spacing:-.03em}}
.marca i{{display:inline-block;width:.42em;height:.7em;margin-left:.08em;background:{M.LARANJA}}}
.arroba,.mono,.rot{{font-family:'Space Mono',monospace}}
.arroba{{font-size:13px}}
.rot{{font-size:12px;letter-spacing:.14em;text-transform:uppercase;opacity:.75}}
h1,h2,h3{{font-family:'Archivo Black';font-weight:400;letter-spacing:-.03em;line-height:1}}
h1{{font-size:56px;margin-top:10px}}
h2{{font-size:32px;margin-bottom:14px}}
h3{{font-size:19px;letter-spacing:-.01em}}
section{{padding:34px 0;border-top:2px solid {M.TINTA}}}
.hero{{border-top:none;padding-top:28px;position:relative}}
.hero .sub{{font-size:20px;font-weight:700;line-height:1.35;margin-top:14px;max-width:420px}}
.linha{{display:flex;justify-content:space-between;align-items:flex-end;margin-top:18px}}
.hero .masc{{width:112px;flex:none}}
.hero .masc svg,.px svg{{display:block;width:100%;height:auto}}
.px{{width:190px;margin-bottom:6px}}
.de{{font-family:'Space Mono';font-size:15px;margin-top:22px}}
.preco{{display:flex;align-items:flex-end;gap:12px;margin-top:6px}}
.preco b{{font-family:'Archivo Black';font-weight:400;font-size:54px;line-height:.85;letter-spacing:-.04em;color:{M.LARANJA}}}
.preco span{{font-family:'Space Mono';font-size:13px;padding-bottom:4px}}
.botao{{display:flex;justify-content:center;align-items:center;gap:12px;margin-top:16px;background:{M.LARANJA};color:{M.TINTA};
  text-decoration:none;font-family:'Archivo Black';font-size:22px;letter-spacing:-.01em;border:3px solid {M.TINTA};
  border-radius:16px;padding:18px 20px;min-height:60px;box-shadow:4px 4px 0 {M.TINTA}}}
.botao:active{{transform:translate(2px,2px);box-shadow:2px 2px 0 {M.TINTA}}}
.nota{{font-size:13px;margin-top:10px;opacity:.75;font-family:'Space Mono'}}
ul.l{{list-style:none}}
ul.l li{{position:relative;padding-left:24px;margin-top:10px}}
ul.l li:before{{content:'';position:absolute;left:0;top:8px;width:11px;height:11px;background:{M.LARANJA}}}
ul.nao li:before{{background:{M.TINTA};height:3px;top:12px}}
.card{{border:2.5px solid {M.TINTA};background:#F9F7F2;border-radius:16px;padding:18px;margin-top:14px}}
.card.preto{{background:{M.TINTA};color:{M.PAPEL};border-color:{M.TINTA}}}
.card.laranja{{background:{M.LARANJA}}}
pre{{font-family:'Space Mono',monospace;font-size:12.5px;line-height:1.55;white-space:pre;overflow-x:auto}}
pre .p{{color:{M.LARANJA}}}
code{{font-family:'Space Mono',monospace;font-size:.88em}}
ol.passos{{list-style:none;counter-reset:n}}
ol.passos li{{counter-increment:n;position:relative;padding-left:44px;margin-top:14px;min-height:32px}}
ol.passos li:before{{content:counter(n);position:absolute;left:0;top:-2px;width:32px;height:32px;border-radius:50%;
  background:{M.TINTA};color:{M.PAPEL};font-family:'Archivo Black';font-size:15px;display:flex;align-items:center;justify-content:center}}
ol.passos li.portao:before{{background:{M.LARANJA};color:{M.TINTA}}}
details{{border-bottom:1.5px solid rgba(20,20,20,.2);padding:14px 0}}
summary{{font-weight:700;font-size:17px;cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:12px}}
summary::-webkit-details-marker{{display:none}}
summary:after{{content:'+';font-family:'Archivo Black';color:{M.LARANJA};font-size:20px;line-height:1}}
details[open] summary:after{{content:'–'}}
details p{{margin-top:8px}}
.oferta{{background:{M.TINTA};color:{M.PAPEL};border-top:none;border-radius:22px;padding:28px 22px;margin:8px 0 34px}}
.oferta .botao{{border-color:{M.PAPEL};box-shadow:4px 4px 0 {M.PAPEL}}}
footer{{background:{M.TINTA};color:{M.PAPEL};padding:30px 0 40px;font-size:13px;line-height:1.55}}
footer p{{margin-top:10px;opacity:.85}}
footer .marca{{font-size:26px}}
</style>
</head>
<body>
<header><div class="w"><div class="marca">IA além<br>do básico<i></i></div><div class="arroba">{M.ARROBA}</div></div></header>

<main class="w">
<section class="hero">
  <div class="rot">pacote digital · para usar no Claude Code</div>
  <h1>{O.NOME_PRODUTO}</h1>
  <p class="sub">{O.SUBTITULO_PRODUTO}, do briefing à entrega.</p>
  <div class="linha" aria-hidden="true"><div class="px">{pix}</div><div class="masc">{masc}</div></div>
  <div class="de">de <s>{O.PRECO_ANTES}</s> por</div><div class="preco"><b>{O.PRECO}</b><span>{O.PRECO_NOTA}</span></div>
  {botao('Quero a agência')}
  <p class="nota">O pacote não inclui a assinatura do Claude. Veja os pré-requisitos abaixo.</p>
</section>

<section>
  <h2>O que é</h2>
  <p>Uma agência de social media em forma de arquivos de texto. São 17 agentes que ensinam o Claude Code a trabalhar como um time: cada um tem uma função, sabe o que ler, o que entregar e para quem passar.</p>
  <p style="margin-top:12px">Quem conduz é o gerente de projetos. Você digita o nome do cliente, ele abre a pasta do job e passa cada etapa para o agente certo. Nada sai sem você mandar.</p>
</section>

<section>
  <h2>Para quem é</h2>
  <ul class="l">
    <li>Quem faz social media para clientes, sozinho ou numa agência pequena.</li>
    <li>Dono de negócio que cuida do próprio perfil e quer um processo organizado para os posts.</li>
    <li>Quem já usa o Claude no chat e quer ver ele trabalhando com arquivos.</li>
  </ul>
  <h3 style="margin-top:22px">Não é para você se</h3>
  <ul class="l nao">
    <li>você não tem e não quer ter um plano pago do Claude ou conta no Console;</li>
    <li>você procura algo que poste sozinho: os agentes preparam, quem publica é você.</li>
  </ul>
</section>

<section>
  <h2>O que vem no pacote</h2>
  <ul class="l">
    <li><b>Os 17 agentes</b>, um arquivo por cargo: gerente, atendimento, pesquisa, estratégia, arte, design, vídeo, texto, roteiro, três revisores, entrega e resultados.</li>
    <li><b>O manual da esteira</b> (skill <code>estudio-social</code>): etapas, portões e regras de revisão.</li>
    <li><b>O guia de instalação e uso</b> em PDF, do zero até o primeiro job, com problemas comuns.</li>
    <li><b>O organograma</b> e a tabela da cadeia, para consultar.</li>
  </ul>
  <div class="card preto"><pre>agencia-17-agentes/
├── .claude/agents/   <span class="p">← 17 agentes</span>
├── .claude/skills/estudio-social/
├── docs/estudio-social.md
├── guia-instalacao.pdf
└── LEIAME.md</pre></div>
  <p class="nota">Entrega digital: um arquivo .zip para baixar depois da confirmação do pagamento.</p>
</section>

<section>
  <h2>Como a agência trabalha</h2>
  <ol class="passos">
    <li>O atendimento transforma a conversa com o cliente num briefing.</li>
    <li class="portao"><b>Portão 1:</b> o cliente confirma o entendimento.</li>
    <li>Pesquisa, estratégia, referências e 2 a 3 caminhos visuais.</li>
    <li class="portao"><b>Portão 2:</b> o cliente escolhe o caminho.</li>
    <li>Calendário, textos, roteiros, peças e vídeos. Três revisores conferem tudo.</li>
    <li class="portao"><b>Portão 3:</b> o cliente aprova as peças.</li>
    <li>Entrega e relatório do mês.</li>
  </ol>
  <p class="nota" style="margin-top:16px">Em cada portão, o gerente para e te entrega a mensagem pronta para mandar ao cliente.</p>
</section>

<section>
  <h2>Pré-requisitos</h2>
  <div class="card">
    <h3>Claude Code</h3>
    <p style="margin-top:6px">Vem nos planos pagos do Claude (Pro, Max, Ultra, Team e Enterprise) ou funciona com uma conta do Console, com cobrança por uso. Preços em <a href="https://claude.com/pricing">claude.com/pricing</a>.</p>
    <p class="nota">fonte: support.claude.com e code.claude.com/docs · conferido em 03/12/2026</p>
  </div>
  <div class="card">
    <h3>Um computador</h3>
    <p style="margin-top:6px">macOS, Linux ou Windows, onde o Claude Code roda. O guia mostra a instalação nos três.</p>
  </div>
</section>

<section class="oferta">
  <div class="rot" style="opacity:.8">{O.NOME_PRODUTO} · pacote completo</div>
  <div class="de">de <s>{O.PRECO_ANTES}</s> por</div><div class="preco"><b>{O.PRECO}</b><span>{O.PRECO_NOTA}</span></div>
  {botao('Quero a agência')}
  <p class="nota" style="opacity:.85">7 dias para desistir, como manda o CDC. Nenhum resultado é garantido: a agência organiza o trabalho, o resultado depende do uso.</p>
</section>

<section style="padding-top:8px;border-top:none">
  <h2>Perguntas</h2>
  {faq}
</section>
</main>

<footer><div class="w">
  <div class="marca">IA além<br>do básico<i></i></div>
  <p class="mono">{M.ARROBA}</p>
  <p>Perfil independente, sem vínculo com a Anthropic. Claude e Claude Code são produtos da Anthropic, citados só para dizer onde os agentes rodam.</p>
  <p>Vendedor: {O.VENDEDOR} · Contato: {O.CONTATO}</p>
  <p>Fontes Archivo Black, Inter e Space Mono (SIL Open Font License).</p>
</div></footer>
</body>
</html>
"""


def main():
    copiar_fontes()
    pagina = AQUI / "index.html"
    pagina.write_text(html(), encoding="utf-8")
    M.render_png_inteira(pagina, AQUI / "conferencia-390.png", 390)
    print(f"ok: {pagina}")
    O.avisar_placeholders()


if __name__ == "__main__":
    main()
