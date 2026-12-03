"""PDF da palavra AGÊNCIA (presente do ManyChat) · IA além do básico (@ia.alemdobasico).

Gera as páginas HTML (1080x1350, padrão do guia A Máquina), os PNG de cada página
e o PDF final em ../agencia-17-agentes.pdf.

    python3 producao/reels/2026-12-07-agencia/04-pecas/pdf-agencia/gerar_pdf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[4]
sys.path.insert(0, str(RAIZ / "producao" / "pipeline"))
import marca as M  # noqa: E402

PECAS = AQUI.parent
W, H = 1080, 1350
TOTAL = 9


def fluido(svg: str) -> str:
    return re.sub(r'^<svg([^>]*?) width="\d+" height="\d+"', r"<svg\1", svg, count=1)


MASC = fluido(M.mascote_svg("normal"))
MASC_BRILHO = fluido(M.mascote_svg("brilho"))
MASC_CLARO = fluido(M.mascote_claro_svg())

CSS = f"""
{M.font_face_css(M.rel(AQUI / 'x.html', M.FONTES))}
@page {{ size: {W}px {H}px; margin: 0 }}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:'Inter';color:{M.TINTA};-webkit-font-smoothing:antialiased}}
.pg{{position:relative;width:{W}px;height:{H}px;overflow:hidden;padding:84px;page-break-after:always;break-after:page}}
.pg:last-child{{page-break-after:auto;break-after:auto}}
.papel{{background:{M.PAPEL};{M.grade_css('rgba(20,20,20,.06)')}}}
.laranja{{background:{M.LARANJA};{M.grade_css('rgba(20,20,20,.07)')}}}
.preto{{background:{M.TINTA};color:{M.PAPEL};{M.grade_css('rgba(243,239,230,.06)')}}}
.rot{{font-family:'Space Mono';font-size:24px;letter-spacing:.14em;text-transform:uppercase;opacity:.75}}
h1,h2{{font-family:'Archivo Black';font-weight:400;letter-spacing:-.035em;line-height:.95}}
h1{{font-size:112px;margin-top:26px}}
h2{{font-size:76px;margin-top:22px}}
h3{{font-family:'Archivo Black';font-weight:400;font-size:34px;letter-spacing:-.02em;line-height:1.05}}
p,li{{font-size:30px;line-height:1.38}}
.lead{{margin-top:26px;max-width:900px}}
.mono{{font-family:'Space Mono'}}
.hl{{color:{M.LARANJA}}}
.masc svg,.px svg{{display:block;width:100%;height:auto}}
.rod{{position:absolute;left:84px;right:84px;bottom:52px;display:flex;justify-content:space-between;
  font-family:'Space Mono';font-size:20px;opacity:.6}}
.card{{border-radius:22px;padding:24px 26px}}
.c-borda{{border:3px solid {M.TINTA};background:#F9F7F2}}
.c-preto{{background:{M.TINTA};color:{M.PAPEL}}}
.c-laranja{{background:{M.LARANJA};color:{M.TINTA}}}
code,.cmd{{font-family:'Space Mono';font-size:26px}}
.cmd{{display:block;background:{M.TINTA};color:{M.PAPEL};border-radius:16px;padding:18px 22px;margin-top:12px;line-height:1.4;white-space:pre-wrap}}
.cmd .p{{color:{M.LARANJA}}}
ul.l{{list-style:none;margin-top:18px}}
ul.l li{{position:relative;padding-left:34px;margin-top:10px}}
ul.l li:before{{content:'';position:absolute;left:0;top:15px;width:16px;height:16px;background:{M.LARANJA}}}
.num{{font-family:'Archivo Black';font-size:30px;width:56px;height:56px;border-radius:50%;background:{M.TINTA};color:{M.PAPEL};
  display:flex;align-items:center;justify-content:center;flex:none}}
"""


def rod(n: int, claro: bool = False) -> str:
    return f'<div class="rod"><span>{M.ARROBA} · AGÊNCIA</span><span>{n}/{TOTAL}</span></div>'


# ---------------------------------------------------------------- páginas
def p1():
    pix = M.pixel_svg("AGÊNCIA", cel=14, cor=M.TINTA)
    return f"""<section class="pg laranja">
<div class="rot">presente da palavra · {M.ARROBA}</div>
<h1 style="font-size:124px;margin-top:34px">A agência<br>dentro do<br>Claude</h1>
<p class="lead" style="font-size:34px;font-weight:700;max-width:640px">17 agentes de social media para o Claude Code. O time, a esteira e como instalar.</p>
<div class="px" style="width:560px;margin-top:44px">{pix}</div>
<div class="masc" style="position:absolute;right:70px;bottom:112px;width:380px">{MASC_BRILHO}</div>
{rod(1)}</section>"""


def p2():
    return f"""<section class="pg papel">
<div class="rot">01 · o que é</div>
<h2>Uma agência<br>numa <span class="hl">pasta</span>.</h2>
<p class="lead">São arquivos de texto que ensinam o Claude Code a trabalhar como uma agência de social media.
Cada agente tem uma função, sabe o que ler, o que entregar e para quem passar.</p>
<div style="display:flex;gap:22px;margin-top:40px">
  <div class="card c-borda" style="flex:1"><h3>17 agentes</h3><p style="margin-top:12px;font-size:26px">um arquivo por cargo, em <code style="font-size:22px">.claude/agents/</code></p></div>
  <div class="card c-preto" style="flex:1"><h3>1 manual</h3><p style="margin-top:12px;font-size:26px">a skill <code style="font-size:22px">estudio-social</code>, com a esteira e as regras</p></div>
  <div class="card c-laranja" style="flex:1"><h3>1 guia</h3><p style="margin-top:12px;font-size:26px">o organograma e a tabela da cadeia em <code style="font-size:22px">docs/</code></p></div>
</div>
<h3 style="margin-top:52px">O que o time faz por você</h3>
<ul class="l">
<li>Transforma a conversa com o cliente num briefing.</li>
<li>Pesquisa o perfil, monta estratégia, calendário, textos, roteiros, peças e vídeos.</li>
<li>Revisa português, design e regras de publicidade antes de você ver.</li>
<li>Prepara a entrega e o relatório do mês.</li>
</ul>
<p style="margin-top:34px;font-weight:700">Você continua no comando: nada é enviado ao cliente nem publicado sem você mandar.</p>
{rod(2)}</section>"""


NUCLEOS = [
    ("Atendimento e Estratégia", "estrategista", ["atendimento", "pesquisador"]),
    ("Criação Visual", "diretor de arte", ["curador de referências", "designer", "editor de vídeo"]),
    ("Conteúdo", "planejador editorial", ["redator", "roteirista"]),
    ("Qualidade", "diretor de criação", ["revisor de texto", "revisor de design", "compliance"]),
    ("Entrega e Resultado", None, ["produtor de entrega", "analista de resultados"]),
]


def p3():
    blocos = ""
    for i, (nome, lider, esp) in enumerate(NUCLEOS):
        n = len(esp) + (1 if lider else 0)
        itens = (f'<li style="font-weight:700">{lider} <span class="hl">★</span></li>' if lider else "")
        itens += "".join(f"<li>{e}</li>" for e in esp)
        blocos += f"""<div class="card c-borda" style="width:290px;min-height:300px;padding:20px 20px">
<div class="mono" style="font-size:19px;opacity:.7">núcleo {i+1} · {n} agentes</div>
<h3 style="margin-top:8px;font-size:28px;min-height:60px">{nome}</h3>
<ul style="list-style:none;margin-top:10px">{itens}</ul></div>"""
    return f"""<section class="pg papel">
<style>.org li{{font-size:24px;line-height:1.32;margin-top:4px}}</style>
<div class="rot">02 · o time</div>
<h2>17 agentes,<br>5 núcleos.</h2>
<div class="card c-preto" style="margin-top:40px;display:flex;align-items:center;gap:22px">
  <div class="masc" style="width:92px">{MASC_CLARO}</div>
  <div><div class="mono" style="font-size:20px;opacity:.75">acima de todos, responde a você</div>
  <h3 style="font-size:40px;margin-top:4px">gerente de projetos</h3>
  <div style="font-size:24px;margin-top:4px">conduz a esteira, cobra cada etapa e para nos portões</div></div>
</div>
<div class="org" style="display:flex;flex-wrap:wrap;gap:21px;margin-top:22px">{blocos}
<div style="width:290px;padding:20px 4px;font-size:23px;line-height:1.36"><span class="hl" style="font-family:'Archivo Black'">★</span> líder do núcleo: recebe o pedido do gerente e aciona os especialistas do núcleo.<br><br>Gerente → líder → especialista: três camadas, dentro do limite padrão do Claude Code.</div>
</div>
{rod(3)}</section>"""


QUEM = [
    ("gerente-de-projetos", "abre o job, distribui etapas, controla portões"),
    ("atendimento", "transforma a conversa em briefing"),
    ("pesquisador", "diagnóstico do perfil e dos concorrentes"),
    ("estrategista ★", "ideia central, pilares e metas de 90 dias"),
    ("diretor-de-arte ★", "caminhos visuais e coordena a produção"),
    ("curador-de-referencias", "moodboard e direções de estilo"),
    ("designer", "posts, carrosséis, stories e PDFs"),
    ("editor-de-video", "reels, motion e legendas na tela"),
    ("planejador-editorial ★", "calendário do mês e coordena os textos"),
    ("redator", "legendas, ganchos e textos das peças"),
    ("roteirista", "roteiros com guia de gravação"),
    ("diretor-de-criacao ★", "junta as revisões e aprova ou devolve"),
    ("revisor-de-texto", "português, fatos, tom e vícios de IA"),
    ("revisor-de-design", "leitura no celular, cortes, consistência"),
    ("compliance", "conselhos, CONAR, CDC, LGPD, imagem"),
    ("produtor-de-entrega", "pacote final e agendamento em rascunho"),
    ("analista-de-resultados", "relatório do mês e o que mudar"),
]


def p4():
    linhas = "".join(
        f'<div style="display:flex;gap:18px;padding:8px 0;border-bottom:1.5px solid rgba(20,20,20,.18)">'
        f'<div class="mono" style="width:370px;flex:none;font-size:22px;font-weight:700;line-height:1.5">{a}</div>'
        f'<div style="font-size:24px;line-height:1.36">{b}</div></div>' for a, b in QUEM)
    return f"""<section class="pg papel">
<div class="rot">03 · quem faz o quê</div>
<h2 style="font-size:60px">Um cargo por arquivo.</h2>
<div style="margin-top:24px">{linhas}</div>
<div class="mono" style="font-size:20px;margin-top:14px;opacity:.75">o nome da esquerda é o nome do arquivo e o que você chama com @</div>
{rod(4)}</section>"""


ETAPAS = [
    ("01", "Briefing", "atendimento", None),
    (None, "Portão 1 · o cliente confirma o entendimento", None, 1),
    ("02–04", "Diagnóstico, estratégia, referências", "pesquisador, estrategista, curador", None),
    ("05", "Direção visual: 2 a 3 caminhos", "diretor de arte", None),
    (None, "Portão 2 · o cliente escolhe o caminho", None, 2),
    ("06–08", "Calendário, textos, roteiros, peças e vídeos", "planejador, redator, roteirista, designer, editor", None),
    ("09–10", "Revisão e aprovação interna (até 2 rodadas)", "3 revisores + diretor de criação", None),
    (None, "Portão 3 · o cliente aprova as peças", None, 3),
    ("11–12", "Entrega e relatório do mês", "produtor, analista", None),
]


def p5():
    itens = ""
    for num, txt, quem, portao in ETAPAS:
        if portao:
            itens += (f'<div style="display:flex;align-items:center;gap:18px;margin:8px 0;background:{M.LARANJA};'
                      f'border-radius:16px;padding:16px 22px"><div class="mono" style="font-size:22px;font-weight:700;'
                      f'background:{M.TINTA};color:{M.PAPEL};border-radius:10px;padding:6px 12px">P{portao}</div>'
                      f'<div style="font-size:28px;font-weight:800">{txt}</div></div>')
        else:
            itens += (f'<div style="display:flex;gap:20px;padding:9px 4px;border-left:4px solid {M.TINTA};margin-left:30px;padding-left:26px">'
                      f'<div class="mono" style="width:110px;flex:none;font-size:24px;font-weight:700">{num}</div>'
                      f'<div><div style="font-size:28px;font-weight:700;line-height:1.25">{txt}</div>'
                      f'<div class="mono" style="font-size:20px;opacity:.7;margin-top:4px">{quem}</div></div></div>')
    return f"""<section class="pg papel">
<div class="rot">04 · a esteira</div>
<h2 style="font-size:58px">Um entrega,<br>o próximo continua.</h2>
<p class="lead" style="font-size:25px;margin-top:20px">Cada etapa grava um arquivo em <code style="font-size:22px">trabalhos/&lt;cliente&gt;/</code>. A próxima só começa com o anterior pronto.</p>
<div style="margin-top:22px">{itens}</div>
{rod(5)}</section>"""


def p6():
    return f"""<section class="pg papel">
<div class="rot">05 · antes de instalar</div>
<h2>O que você<br>precisa.</h2>
<div class="card c-borda" style="margin-top:34px">
<h3>Claude Code</h3>
<p style="margin-top:10px;font-size:27px">É a versão do Claude que trabalha com arquivos no seu computador. Ele vem nos planos pagos do Claude (Pro, Max, Ultra, Team e Enterprise) e também pode ser usado com uma conta do Console, com cobrança por uso.</p>
<p class="mono" style="margin-top:12px;font-size:20px;opacity:.75">fonte: support.claude.com, "Use Claude Code with your Pro, Max, or Ultra plan" e code.claude.com/docs · conferido em 03/12/2026 · preços em claude.com/pricing</p>
</div>
<h3 style="margin-top:40px">Instalar o Claude Code</h3>
<p style="margin-top:8px;font-size:26px">macOS, Linux ou WSL, no Terminal:</p>
<div class="cmd"><span class="p">$</span> curl -fsSL https://claude.ai/install.sh | bash</div>
<p style="margin-top:16px;font-size:26px">Windows, no PowerShell:</p>
<div class="cmd"><span class="p">&gt;</span> irm https://claude.ai/install.ps1 | iex</div>
<p style="margin-top:16px;font-size:26px">Feche e abra o terminal, rode <code>claude</code> e entre com a sua conta do Claude. Prefere sem terminal? Existe o app de desktop do Claude Code (code.claude.com/docs).</p>
{rod(6)}</section>"""


def p7():
    passo = lambda n, titulo, corpo: (
        f'<div style="display:flex;gap:22px;margin-top:28px"><div class="num">{n}</div>'
        f'<div style="flex:1"><h3>{titulo}</h3>{corpo}</div></div>')
    return f"""<section class="pg papel">
<div class="rot">06 · instalar os agentes</div>
<h2 style="font-size:68px">Quatro passos.</h2>
{passo(1, 'Baixe e descompacte o .zip', '<p style="font-size:26px;margin-top:6px">O link veio na mesma mensagem deste PDF: <code style="font-size:24px;white-space:nowrap">agencia-17-agentes.zip</code>.</p>')}
{passo(2, 'Copie a pasta .claude/ para a raiz do projeto', '''<p style="font-size:26px;margin-top:6px">Crie uma pasta para a agência (ex.: <code style="font-size:24px">minha-agencia</code>) e coloque dentro dela a pasta <code style="font-size:24px">.claude/</code> e a pasta <code style="font-size:24px">docs/</code>:</p>
<div class="cmd" style="font-size:22px">minha-agencia/
├── .claude/agents/    ← os 17 agentes
├── .claude/skills/estudio-social/SKILL.md
└── docs/estudio-social.md</div>
<p class="mono" style="font-size:20px;margin-top:8px;opacity:.75">a pasta começa com ponto e fica oculta: no Mac, Cmd+Shift+. no Finder; no Windows, Exibir › Itens ocultos</p>''')}
{passo(3, 'Abra o Claude Code nessa pasta', '<div class="cmd" style="font-size:24px"><span class="p">$</span> cd minha-agencia\n<span class="p">$</span> claude</div>')}
{passo(4, 'Chame a agência', '''<div class="cmd" style="font-size:24px"><span class="p">&gt;</span> /estudio-social Nome do Cliente</div>
<p style="font-size:26px;margin-top:10px">ou um agente só: digite <code style="font-size:24px">@</code>, escolha na lista e peça, ex.: <code style="font-size:24px">@pesquisador diagnostique o perfil da Clínica Exemplo</code></p>''')}
{rod(7)}</section>"""


def p8():
    return f"""<section class="pg papel">
<div class="rot">07 · primeiro uso</div>
<h2 style="font-size:68px">Comece com<br>um cliente teste.</h2>
<ul class="l" style="margin-top:28px">
<li>Mande tudo o que tiver do cliente de uma vez: prints, links, áudio transcrito.</li>
<li>O gerente cria <code style="font-size:24px">trabalhos/&lt;cliente&gt;/00-ficha.md</code> e para em cada portão com a mensagem pronta para você mandar ao cliente.</li>
<li>Os agentes vêm afinados para saúde, estética e negócio local (ex.: regras do CFO e do CFM). Para outro nicho, edite os .md: é texto comum.</li>
<li>Algumas skills citadas nos agentes são opcionais. Se não estiverem instaladas, o agente segue sem elas.</li>
<li>Se usar Git, deixe <code style="font-size:24px">trabalhos/</code> no <code style="font-size:24px">.gitignore</code>: material de cliente não vai para o GitHub.</li>
</ul>
<div class="card c-borda" style="margin-top:36px">
<h3 style="font-size:30px">Leia antes de usar com cliente</h3>
<p style="margin-top:10px;font-size:25px">Arquivos de exemplo, feitos pelo perfil independente {M.ARROBA}, sem vínculo com a Anthropic. Revise tudo antes de enviar. A revisão de compliance aponta riscos, mas não substitui advogado nem o seu conselho profissional. Nenhum resultado é garantido.</p>
</div>
{rod(8)}</section>"""


def p9():
    return f"""<section class="pg preto">
<div class="rot">o que vem a seguir</div>
<h2 style="font-size:92px;margin-top:30px">Cada reel,<br>uma coisa que<br>dá para fazer<br><span class="hl">hoje</span> com<br>o Claude.</h2>
<p class="lead" style="font-size:30px;max-width:560px">Siga <b>{M.ARROBA}</b> no Instagram e no TikTok para ver os próximos fluxos por dentro.</p>
<div style="position:absolute;left:84px;top:1010px">
<div style="font-family:'Archivo Black';font-size:64px;line-height:.9;letter-spacing:-.035em">IA além<br>do básico<span style="display:inline-block;width:.42em;height:.7em;margin-left:.08em;background:{M.LARANJA}"></span></div>
<div class="mono" style="font-size:26px;margin-top:14px">{M.ARROBA}</div></div>
<div class="masc" style="position:absolute;right:60px;bottom:110px;width:430px">{MASC_CLARO}</div>
{rod(9)}</section>"""


PAGINAS = [p1, p2, p3, p4, p5, p6, p7, p8, p9]


def doc(secoes: str, titulo: str) -> str:
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{titulo}</title>'
            f'<style>{CSS}</style></head><body>{secoes}</body></html>')


def main():
    secoes = []
    for i, f in enumerate(PAGINAS, 1):
        s = f()
        secoes.append(s)
        html = AQUI / f"pagina-{i:02d}.html"
        html.write_text(doc(s, f"AGÊNCIA {i}/{TOTAL}"), encoding="utf-8")
        M.render_png(html, AQUI / f"pagina-{i:02d}.png", W, H)
    completo = AQUI / "documento.html"
    completo.write_text(doc("".join(secoes), "A agência dentro do Claude · IA além do básico"), encoding="utf-8")
    M.render_pdf(completo, PECAS / "agencia-17-agentes.pdf", W, H)


if __name__ == "__main__":
    main()
