"""PDFs da palavra AGÊNCIA · IA além do básico (@ia.alemdobasico).

Modelo "isca grátis + venda" (decisão do Caio, 03/12/2026). Gera dois documentos (1080x1350, identidade v2):

  isca  ../agencia-isca.pdf              grátis pela DM do ManyChat: o time, a esteira, um exemplo
                                         do que a agência entrega e a página de oferta ("Saiba mais").
                                         NÃO traz os agentes nem a instalação.
  guia  ../produto/guia-instalacao.pdf   parte do produto pago: instalação e uso completos.
                                         Vai dentro do .zip (producao/pipeline/empacotar_agentes.py --produto).

Preço e links vêm de ../oferta.py (variável única). HTML e PNG de conferência de cada página
ficam em isca/ e guia/.

    python3 producao/reels/2026-12-07-agencia/04-pecas/pdf-agencia/gerar_pdf.py [isca|guia]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[4]
PECAS = AQUI.parent
sys.path.insert(0, str(RAIZ / "producao" / "pipeline"))
sys.path.insert(0, str(PECAS))
import marca as M  # noqa: E402
import oferta as O  # noqa: E402

W, H = 1080, 1350
ROD = "<!--ROD-->"


def fluido(svg: str) -> str:
    return re.sub(r'^<svg([^>]*?) width="\d+" height="\d+"', r"<svg\1", svg, count=1)


MASC = fluido(M.mascote_svg("normal"))
MASC_BRILHO = fluido(M.mascote_svg("brilho"))
MASC_CLARO = fluido(M.mascote_claro_svg())


def css(html_dir: Path) -> str:
    return f"""
{M.font_face_css(M.rel(html_dir / 'x.html', M.FONTES))}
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
.botao{{display:inline-flex;align-items:center;gap:18px;background:{M.LARANJA};color:{M.TINTA};text-decoration:none;
  font-family:'Archivo Black';font-size:44px;letter-spacing:-.02em;border-radius:20px;padding:24px 40px;border:4px solid {M.TINTA}}}
"""


# ---------------------------------------------------------------- capas
def capa_isca():
    pix = M.pixel_svg("AGÊNCIA", cel=14, cor=M.TINTA)
    return f"""<section class="pg laranja">
<div class="rot">grátis pela palavra · {M.ARROBA}</div>
<h1 style="font-size:124px;margin-top:34px">A agência<br>por dentro</h1>
<p class="lead" style="font-size:34px;font-weight:700;max-width:640px">17 agentes de social media para o Claude Code. Como o time trabalha e um exemplo do que ele entrega.</p>
<div class="px" style="width:560px;margin-top:44px">{pix}</div>
<div class="masc" style="position:absolute;right:70px;bottom:112px;width:380px">{MASC_BRILHO}</div>
{ROD}</section>"""


def capa_guia():
    pix = M.pixel_svg("AGÊNCIA", cel=14, cor=M.TINTA)
    return f"""<section class="pg laranja">
<div class="rot">pacote completo · {M.ARROBA}</div>
<h1 style="font-size:118px;margin-top:34px">Guia de<br>instalação<br>e uso</h1>
<p class="lead" style="font-size:34px;font-weight:700;max-width:640px">{O.NOME_PRODUTO}: {O.SUBTITULO_PRODUTO}.</p>
<div class="px" style="width:560px;margin-top:44px">{pix}</div>
<div class="masc" style="position:absolute;right:70px;bottom:112px;width:380px">{MASC_BRILHO}</div>
{ROD}</section>"""


# ---------------------------------------------------------------- páginas comuns
def p_oque():
    return f"""<section class="pg papel">
<div class="rot">o que é</div>
<h2>Uma agência<br>numa <span class="hl">pasta</span>.</h2>
<p class="lead">São arquivos de texto que ensinam o Claude Code a trabalhar como uma agência de social media.
Cada agente tem uma função, sabe o que ler, o que entregar e para quem passar.</p>
<div style="display:flex;gap:22px;margin-top:40px">
  <div class="card c-borda" style="flex:1"><h3>17 agentes</h3><p style="margin-top:12px;font-size:26px">um arquivo por cargo, em <code style="font-size:22px">.claude/agents/</code></p></div>
  <div class="card c-preto" style="flex:1"><h3>1 manual</h3><p style="margin-top:12px;font-size:26px">a skill <code style="font-size:22px">estudio-social</code>, com a esteira e as regras</p></div>
  <div class="card c-laranja" style="flex:1"><h3>1 mapa</h3><p style="margin-top:12px;font-size:26px">o organograma e a tabela da cadeia em <code style="font-size:22px">docs/</code></p></div>
</div>
<h3 style="margin-top:52px">O que o time faz por você</h3>
<ul class="l">
<li>Transforma a conversa com o cliente num briefing.</li>
<li>Pesquisa o perfil, monta estratégia, calendário, textos, roteiros, peças e vídeos.</li>
<li>Revisa português, design e regras de publicidade antes de você ver.</li>
<li>Prepara a entrega e o relatório do mês.</li>
</ul>
<p style="margin-top:34px;font-weight:700">Você continua no comando: nada é enviado ao cliente nem publicado sem você mandar.</p>
{ROD}</section>"""


NUCLEOS = [
    ("Atendimento e Estratégia", "estrategista", ["atendimento", "pesquisador"]),
    ("Criação Visual", "diretor de arte", ["curador de referências", "designer", "editor de vídeo"]),
    ("Conteúdo", "planejador editorial", ["redator", "roteirista"]),
    ("Qualidade", "diretor de criação", ["revisor de texto", "revisor de design", "compliance"]),
    ("Entrega e Resultado", None, ["produtor de entrega", "analista de resultados"]),
]


def p_time():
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
<div class="rot">o time</div>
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
{ROD}</section>"""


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


def p_quem():
    linhas = "".join(
        f'<div style="display:flex;gap:18px;padding:8px 0;border-bottom:1.5px solid rgba(20,20,20,.18)">'
        f'<div class="mono" style="width:370px;flex:none;font-size:22px;font-weight:700;line-height:1.5">{a}</div>'
        f'<div style="font-size:24px;line-height:1.36">{b}</div></div>' for a, b in QUEM)
    return f"""<section class="pg papel">
<div class="rot">quem faz o quê</div>
<h2 style="font-size:60px">Um cargo por arquivo.</h2>
<div style="margin-top:24px">{linhas}</div>
<div class="mono" style="font-size:20px;margin-top:14px;opacity:.75">o nome da esquerda é o nome do arquivo e o que você chama com @</div>
{ROD}</section>"""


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


def p_esteira():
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
<div class="rot">a esteira</div>
<h2 style="font-size:58px">Um entrega,<br>o próximo continua.</h2>
<p class="lead" style="font-size:25px;margin-top:20px">Cada etapa grava um arquivo em <code style="font-size:22px">trabalhos/&lt;cliente&gt;/</code>. A próxima só começa com o anterior pronto.</p>
<div style="margin-top:22px">{itens}</div>
{ROD}</section>"""


# ---------------------------------------------------------------- só na isca
ARQUIVOS_JOB = [
    ("00-ficha.md", "status, prazos e portões", True),
    ("01-briefing.md", "o que o cliente quer", True),
    ("02-diagnostico.md", "perfil, Google, concorrentes", True),
    ("03-estrategia.md", "ideia central e pilares", True),
    ("04-referencias.md", "moodboard comentado", True),
    ("05-direcao-visual.md", "3 caminhos para escolher", True),
    ("06-calendario.md", "posts do mês", False),
    ("07-textos.md", "legendas e ganchos", False),
    ("08-pecas/", "posts e carrosséis", False),
    ("09-revisao.md", "texto, design e compliance", False),
]


def p_exemplo():
    linhas = "".join(
        f'<div style="display:flex;align-items:baseline;gap:14px;padding:7px 0;border-bottom:1.5px solid rgba(243,239,230,.14)">'
        f'<span class="mono" style="width:30px;flex:none;font-size:22px;color:{M.VERDE if ok else "rgba(243,239,230,.35)"}">{"✓" if ok else "·"}</span>'
        f'<span class="mono" style="width:330px;flex:none;font-size:23px;{"" if ok else "opacity:.55"}">{a}</span>'
        f'<span style="font-size:22px;{"opacity:.85" if ok else "opacity:.5"}">{b}</span></div>' for a, b, ok in ARQUIVOS_JOB)
    return f"""<section class="pg papel">
<div class="rot">um exemplo do que ela entrega</div>
<h2 style="font-size:60px">Um job, arquivo<br>por arquivo.</h2>
<p class="lead" style="font-size:26px;margin-top:18px">Você digita <code style="font-size:24px">/estudio-social Clínica Exemplo</code>. O gerente abre a pasta do job e cada agente grava a parte dele. Aqui, o job parado no Portão 2.</p>
<div class="card c-preto" style="margin-top:26px;padding:22px 28px">
<div class="mono" style="font-size:22px;color:{M.LARANJA};margin-bottom:8px">trabalhos/clinica-exemplo/</div>
{linhas}
</div>
<div class="card c-laranja" style="margin-top:24px;padding:22px 28px">
<div class="mono" style="font-size:20px;font-weight:700">PORTÃO 2 · mensagem pronta para você mandar ao cliente</div>
<p style="font-size:27px;margin-top:10px;line-height:1.36">"Oi! Preparei 3 caminhos visuais para o Instagram da clínica. Me diz qual tem mais a cara de vocês. Com a sua escolha, eu monto o calendário do mês."</p>
</div>
<p class="mono" style="font-size:19px;margin-top:16px;opacity:.75">exemplo ilustrativo, com cliente fictício. O conteúdo real depende do que você manda ao gerente.</p>
{ROD}</section>"""


def p_oferta():
    n_guia = len(GUIA)
    return f"""<section class="pg preto">
<div class="rot">a agência no seu Claude Code</div>
<h2 style="font-size:80px;margin-top:26px">Quer usar<br>a agência?</h2>
<p class="lead" style="font-size:28px;max-width:860px">Este PDF mostra a agência por dentro. Os agentes ficam no pacote completo, prontos para copiar para o seu computador:</p>
<ul class="l" style="margin-top:14px">
<li style="font-size:27px">os 17 agentes, um arquivo por cargo</li>
<li style="font-size:27px">o manual da esteira (skill <code style="font-size:23px">estudio-social</code>)</li>
<li style="font-size:27px">o guia de instalação e uso em PDF ({n_guia} páginas)</li>
</ul>
<div class="mono" style="font-size:26px;margin-top:30px">de <s>{O.PRECO_ANTES}</s> por</div>
<div style="display:flex;align-items:flex-end;gap:28px;margin-top:8px">
  <div style="font-family:'Archivo Black';font-size:120px;line-height:.85;letter-spacing:-.04em;color:{M.LARANJA}">{O.PRECO}</div>
  <div class="mono" style="font-size:22px;padding-bottom:8px">{O.PRECO_NOTA}</div>
</div>
<a class="botao" href="{O.LINK_PAGINA_DE_VENDA}" style="margin-top:34px">Saiba mais <span>→</span></a>
<div class="mono" style="font-size:19px;margin-top:12px;opacity:.7">{O.LINK_PAGINA_DE_VENDA}</div>
<p style="font-size:23px;line-height:1.4;margin-top:24px;max-width:650px;opacity:.85">Para usar, você precisa do Claude Code, que vem nos planos pagos do Claude ou numa conta do Console (cobrança por uso). Preços do Claude em claude.com/pricing (conferido em 03/12/2026).</p>
<p style="font-size:23px;line-height:1.4;margin-top:12px;max-width:650px;opacity:.85">Perfil independente, sem vínculo com a Anthropic. Compra online: 7 dias para desistir (art. 49 do CDC). Nenhum resultado é garantido.</p>
<div class="masc" style="position:absolute;right:64px;bottom:110px;width:250px">{MASC_CLARO}</div>
{ROD}</section>"""


# ---------------------------------------------------------------- só no guia
def p_pacote():
    return f"""<section class="pg papel">
<div class="rot">o que veio no pacote</div>
<h2 style="font-size:68px">Abra o .zip.</h2>
<p class="lead" style="font-size:27px">Dentro de <code style="font-size:24px">{O.ARQUIVO_ZIP}</code> tem uma pasta só:</p>
<div class="cmd" style="font-size:24px;margin-top:20px">agencia-17-agentes/
├── .claude/
│   ├── agents/          <span class="p">← os 17 agentes (.md)</span>
│   └── skills/
│       └── estudio-social/SKILL.md  <span class="p">← o manual</span>
├── docs/estudio-social.md   <span class="p">← organograma</span>
├── guia-instalacao.pdf      <span class="p">← este guia</span>
├── LEIAME.md
└── .gitignore           <span class="p">← deixa trabalhos/ fora do Git</span></div>
<ul class="l" style="margin-top:30px">
<li style="font-size:27px">Tudo é texto comum (Markdown). Abre em qualquer editor e dá para mudar.</li>
<li style="font-size:27px">Não tem programa para instalar além do próprio Claude Code.</li>
<li style="font-size:27px">Os nomes de cliente nos exemplos são fictícios, como a "Clínica Exemplo".</li>
</ul>
{ROD}</section>"""


def p_requisitos():
    return f"""<section class="pg papel">
<div class="rot">antes de instalar</div>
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
{ROD}</section>"""


def p_instalar():
    passo = lambda n, titulo, corpo: (
        f'<div style="display:flex;gap:22px;margin-top:28px"><div class="num">{n}</div>'
        f'<div style="flex:1"><h3>{titulo}</h3>{corpo}</div></div>')
    return f"""<section class="pg papel">
<div class="rot">instalar os agentes</div>
<h2 style="font-size:68px">Quatro passos.</h2>
{passo(1, 'Descompacte o .zip', f'<p style="font-size:26px;margin-top:6px">O arquivo <code style="font-size:24px;white-space:nowrap">{O.ARQUIVO_ZIP}</code> vira a pasta <code style="font-size:24px">agencia-17-agentes/</code>.</p>')}
{passo(2, 'Monte a pasta da agência', '''<p style="font-size:26px;margin-top:6px">Use a própria <code style="font-size:24px">agencia-17-agentes/</code> como projeto ou crie outra (ex.: <code style="font-size:24px">minha-agencia</code>) com a pasta <code style="font-size:24px">.claude/</code> e a pasta <code style="font-size:24px">docs/</code> dentro:</p>
<div class="cmd" style="font-size:22px">minha-agencia/
├── .claude/agents/    ← os 17 agentes
├── .claude/skills/estudio-social/SKILL.md
└── docs/estudio-social.md</div>
<p class="mono" style="font-size:20px;margin-top:8px;opacity:.75">a pasta começa com ponto e fica oculta: no Mac, Cmd+Shift+. no Finder; no Windows, Exibir › Itens ocultos</p>''')}
{passo(3, 'Abra o Claude Code nessa pasta', '<div class="cmd" style="font-size:24px"><span class="p">$</span> cd minha-agencia\n<span class="p">$</span> claude</div>')}
{passo(4, 'Chame a agência', '''<div class="cmd" style="font-size:24px"><span class="p">&gt;</span> /estudio-social Nome do Cliente</div>
<p style="font-size:26px;margin-top:10px">ou um agente só: digite <code style="font-size:24px">@</code>, escolha o agente na lista e peça. Escrevendo à mão, use <code style="font-size:24px">@agent-</code> + o nome, ex.: <code style="font-size:24px;white-space:nowrap">@agent-pesquisador</code> <code style="font-size:24px">diagnostique o perfil da Clínica Exemplo</code></p>''')}
{ROD}</section>"""


def p_primeiro_uso():
    return f"""<section class="pg papel">
<div class="rot">primeiro uso</div>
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
{ROD}</section>"""


def p_dia_a_dia():
    item = lambda titulo, corpo: (f'<div style="margin-top:24px"><h3 style="font-size:30px">{titulo}</h3>{corpo}</div>')
    return f"""<section class="pg papel">
<div class="rot">no dia a dia</div>
<h2 style="font-size:64px">Usar e ajustar.</h2>
{item('Continuar um job outro dia', '<p style="font-size:25px;margin-top:6px">Abra o Claude Code na mesma pasta e peça: <code style="font-size:22px">continue o job da Clínica Exemplo</code>. O gerente lê a <code style="font-size:22px">00-ficha.md</code> e acha a próxima etapa pelos arquivos que já existem.</p>')}
{item('Uma etapa só', '<div class="cmd" style="font-size:22px"><span class="p">&gt;</span> @agent-revisor-de-design revise trabalhos/clinica-exemplo/08-pecas</div>')}
{item('Ver os agentes instalados', '<p style="font-size:25px;margin-top:6px">Digite <code style="font-size:22px">@</code> no Claude Code: os agentes aparecem na lista, junto com os arquivos.</p>')}
{item('Mudar o jeito de um agente', '<p style="font-size:25px;margin-top:6px">Abra o arquivo dele em <code style="font-size:22px">.claude/agents/</code> e edite o texto: nicho, tom, regras do seu conselho. Feche e abra o Claude Code para valer.</p>')}
<div class="card c-borda" style="margin-top:30px;padding:20px 26px">
<h3 style="font-size:28px">Se algo não aparecer</h3>
<ul class="l" style="margin-top:8px">
<li style="font-size:24px">O <code style="font-size:21px">/estudio-social</code> não aparece: confira se <code style="font-size:21px">.claude/skills/estudio-social/SKILL.md</code> está na pasta onde você rodou <code style="font-size:21px">claude</code>.</li>
<li style="font-size:24px">O <code style="font-size:21px">@</code> não mostra os agentes: confira se os 17 arquivos estão em <code style="font-size:21px">.claude/agents/</code>, na raiz dessa pasta.</li>
<li style="font-size:24px">Depois de mexer nos arquivos, feche e abra o Claude Code.</li>
</ul></div>
{ROD}</section>"""


def p_fim():
    return f"""<section class="pg preto">
<div class="rot">bom trabalho</div>
<h2 style="font-size:84px;margin-top:30px">A agência<br>é sua.<br><span class="hl">Mexa nela.</span></h2>
<div style="margin-top:44px;max-width:620px">
<h3 style="font-size:30px">Uso</h3>
<p style="font-size:24px;margin-top:8px">Use e edite nos seus projetos e com os seus clientes. Não revenda nem redistribua os arquivos.</p>
<h3 style="font-size:30px;margin-top:26px">Dúvidas sobre a compra</h3>
<p style="font-size:24px;margin-top:8px">{O.CONTATO}. Arrependimento em até 7 dias da compra (art. 49 do CDC), pela plataforma onde você comprou.</p>
<p style="font-size:22px;margin-top:26px;opacity:.8">Perfil independente, sem vínculo com a Anthropic. "Claude" e "Claude Code" são produtos da Anthropic, citados só para dizer onde os agentes rodam.</p>
</div>
<div style="position:absolute;left:84px;top:1080px">
<div style="font-family:'Archivo Black';font-size:56px;line-height:.9;letter-spacing:-.035em">IA além<br>do básico<span style="display:inline-block;width:.42em;height:.7em;margin-left:.08em;background:{M.LARANJA}"></span></div>
<div class="mono" style="font-size:24px;margin-top:12px">{M.ARROBA}</div></div>
<div class="masc" style="position:absolute;right:60px;bottom:110px;width:330px">{MASC_CLARO}</div>
{ROD}</section>"""


# ---------------------------------------------------------------- montagem
ISCA = [capa_isca, p_oque, p_time, p_quem, p_esteira, p_exemplo, p_oferta]
GUIA = [capa_guia, p_oque, p_pacote, p_time, p_quem, p_esteira, p_requisitos, p_instalar, p_primeiro_uso, p_dia_a_dia, p_fim]

DOCS = {
    "isca": dict(paginas=ISCA, pasta=AQUI / "isca", pdf=PECAS / "agencia-isca.pdf", tag="AGÊNCIA",
                 titulo="A agência por dentro · IA além do básico"),
    "guia": dict(paginas=GUIA, pasta=AQUI / "guia", pdf=PECAS / "produto" / "guia-instalacao.pdf", tag="GUIA DA AGÊNCIA",
                 titulo="Guia de instalação e uso · A Agência · IA além do básico"),
}

# Nada da instalação pode vazar para a isca.
PROIBIDO_NA_ISCA = ["install.sh", "install.ps1", "Quatro passos", "Descompacte", "minha-agencia", "SKILL.md"]


def rod(n: int, total: int, tag: str) -> str:
    return f'<div class="rod"><span>{M.ARROBA} · {tag}</span><span>{n}/{total}</span></div>'


def doc(secoes: str, titulo: str, pasta: Path) -> str:
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{titulo}</title>'
            f'<style>{css(pasta)}</style></head><body>{secoes}</body></html>')


def gerar(nome: str) -> None:
    d = DOCS[nome]
    pasta: Path = d["pasta"]
    pasta.mkdir(parents=True, exist_ok=True)
    d["pdf"].parent.mkdir(parents=True, exist_ok=True)
    total = len(d["paginas"])
    secoes = []
    for i, f in enumerate(d["paginas"], 1):
        s = f().replace(ROD, rod(i, total, d["tag"]))
        secoes.append(s)
        html = pasta / f"pagina-{i:02d}.html"
        html.write_text(doc(s, f"{d['tag']} {i}/{total}", pasta), encoding="utf-8")
        M.render_png(html, pasta / f"pagina-{i:02d}.png", W, H)
    if nome == "isca":
        vazou = [t for t in PROIBIDO_NA_ISCA if t in "".join(secoes)]
        if vazou:
            raise SystemExit(f"erro: a isca tem conteúdo de instalação: {vazou}")
    completo = pasta / "documento.html"
    completo.write_text(doc("".join(secoes), d["titulo"], pasta), encoding="utf-8")
    M.render_pdf(completo, d["pdf"], W, H)
    print(f"ok: {d['pdf']} ({total} páginas)")


def main():
    alvos = sys.argv[1:] or list(DOCS)
    for nome in alvos:
        gerar(nome)
    O.avisar_placeholders()


if __name__ == "__main__":
    main()
