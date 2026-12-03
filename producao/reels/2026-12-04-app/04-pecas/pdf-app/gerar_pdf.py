"""PDF grátis da palavra APP · IA além do básico (@ia.alemdobasico).

Isca do reel APP (04/12/2026): como instalar um artefato do Claude como app no computador, com
5 ideias de app e o prompt exato de cada uma. Uma ideia por página, 1080x1350, identidade v2.
No fim, "Saiba mais" do pacote AGÊNCIA (Hotmart), sem preço, e "Me segue".

Fatos conferidos em 03/12/2026:
  https://support.claude.com/pt/articles/18516354-instalar-um-artefato-como-um-app
  https://support.claude.com/en/articles/18516354
  https://claude.com/changelog/install-claude-artifacts-as-apps (24/11/2026)
  https://claude.com/download

    python3 producao/reels/2026-12-04-app/04-pecas/pdf-app/gerar_pdf.py

Saída: ../app-isca.pdf + pagina-NN.html/.png de conferência nesta pasta.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[4]
PECAS = AQUI.parent
sys.path.insert(0, str(RAIZ / "producao" / "pipeline"))
import marca as M  # noqa: E402

W, H = 1080, 1350
ROD = "<!--ROD-->"
TAG = "APP"
HOTMART = "https://hotmart.com/pt-br/marketplace/produtos/claude-agencia-de-social-media/Q108784742H"
AJUDA = "https://support.claude.com/pt/articles/18516354-instalar-um-artefato-como-um-app"
CONFERIDO = "03/12/2026"


def fluido(svg: str) -> str:
    return re.sub(r'^<svg([^>]*?) width="\d+" height="\d+"', r"<svg\1", svg, count=1)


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
h1{{font-size:120px;margin-top:26px}}
h2{{font-size:78px;margin-top:22px}}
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
code{{font-family:'Space Mono';font-size:25px}}
.prompt{{margin-top:26px;background:{M.TINTA};color:{M.PAPEL};border-radius:22px;padding:26px 30px 30px}}
.prompt .t{{font-family:'Space Mono';font-size:22px;letter-spacing:.12em;color:{M.LARANJA};text-transform:uppercase}}
.prompt .c{{font-family:'Space Mono';font-size:27px;line-height:1.45;margin-top:14px;white-space:pre-wrap}}
ul.l{{list-style:none;margin-top:18px}}
ul.l li{{position:relative;padding-left:34px;margin-top:10px}}
ul.l li:before{{content:'';position:absolute;left:0;top:15px;width:16px;height:16px;background:{M.LARANJA}}}
.num{{font-family:'Archivo Black';font-size:30px;width:56px;height:56px;border-radius:50%;background:{M.TINTA};color:{M.PAPEL};
  display:flex;align-items:center;justify-content:center;flex:none}}
.passo{{display:flex;gap:24px;align-items:flex-start;margin-top:30px}}
.tag{{display:inline-block;font-family:'Space Mono';font-size:22px;font-weight:700;border:3px solid {M.TINTA};border-radius:30px;padding:6px 16px;margin-top:22px}}
.botao{{display:inline-flex;align-items:center;gap:18px;background:{M.LARANJA};color:{M.TINTA};text-decoration:none;
  font-family:'Archivo Black';font-size:44px;letter-spacing:-.02em;border-radius:20px;padding:24px 40px;border:4px solid {M.TINTA}}}
a{{color:inherit}}
"""


# ---------------------------------------------------------------- páginas
def capa():
    pix = M.pixel_svg("APP", cel=30, cor=M.TINTA)
    return f"""<section class="pg laranja">
<div class="rot">grátis pela palavra · {M.ARROBA}</div>
<h1 style="font-size:126px;margin-top:34px">Uma frase<br>vira um app</h1>
<p class="lead" style="font-size:34px;font-weight:700;max-width:640px">Como pedir um app pro Claude e instalar no seu computador, com ícone e janela própria. E 5 ideias pra copiar.</p>
<div class="px" style="width:510px;margin-top:40px">{pix}</div>
<div class="masc" style="position:absolute;right:70px;bottom:112px;width:340px">{MASC_BRILHO}</div>
{ROD}</section>"""


def p_oque():
    return f"""<section class="pg papel">
<div class="rot">o que é</div>
<h2>O app sai<br>da <span class="hl">conversa</span>.</h2>
<p class="lead">Quando você pede alguma coisa interativa, o Claude monta ali na conversa um <b>artefato</b>: uma telinha que funciona, como um cronômetro ou uma calculadora.</p>
<p class="lead">Agora dá pra <b>instalar esse artefato como app</b> no Mac ou no Windows. Ele ganha ícone e janela própria e abre como qualquer programa.</p>
<div class="card c-borda" style="margin-top:40px">
<h3>Você não precisa saber programar</h3>
<p style="margin-top:10px;font-size:27px">Você descreve o que quer em português. Se não ficou do jeito que você queria, pede o ajuste na mesma conversa.</p>
</div>
<p style="margin-top:34px;font-size:22px;opacity:.7" class="mono">Fonte: central de ajuda do Claude, "Instalar um artefato como um app" (conferido em {CONFERIDO}).</p>
{ROD}</section>"""


def p_antes():
    return f"""<section class="pg papel">
<div class="rot">antes de começar</div>
<h2>O que você<br><span class="hl">precisa</span></h2>
<ul class="l" style="margin-top:34px">
<li><b>O app do Claude no computador</b>, Mac ou Windows, versão 6.28899.0 ou mais nova. Baixa grátis em <code>claude.com/download</code>.</li>
<li><b>Qualquer plano</b>, inclusive o grátis. A função está em teste (beta) e sendo liberada aos poucos.</li>
<li><b>Internet</b>: pra abrir o app, você precisa estar online e conectado na sua conta do Claude.</li>
</ul>
<div class="card c-preto" style="margin-top:40px">
<h3 style="color:{M.LARANJA}">Onde não funciona (por enquanto)</h3>
<p style="margin-top:10px;font-size:27px">No celular, no navegador e no Linux. Em conta de empresa (Team ou Enterprise), quem administra pode ter deixado desligado.</p>
</div>
{ROD}</section>"""


def p_passos():
    passos = [
        ("Peça o app", "Abra o Claude no computador e descreva o app numa frase. As páginas seguintes têm 5 prompts prontos."),
        ("Teste ali mesmo", "O app aparece na conversa. Clique, use, peça ajustes até ficar bom."),
        ("Instale", "Abra o menu do artefato (no título dele, ou clique com o botão direito) e escolha <b>Instalar como app</b>. Confirme em <b>Instalar</b>."),
        ("Abra quando quiser", "Mac: pasta <b>Claude Apps</b> dentro de Aplicativos (ou pelo Spotlight). Windows: menu Iniciar, pasta <b>Claude Apps</b>, ou o atalho na área de trabalho."),
    ]
    blocos = "".join(f'<div class="passo"><div class="num">{i}</div><div><h3>{t}</h3><p style="margin-top:6px;font-size:27px">{d}</p></div></div>'
                     for i, (t, d) in enumerate(passos, 1))
    return f"""<section class="pg papel">
<div class="rot">passo a passo</div>
<h2>Do pedido<br>ao <span class="hl">ícone</span></h2>
{blocos}
<p style="margin-top:34px;font-size:24px"><b>Não achou "Instalar como app"?</b> Atualize o Claude. Mac: menu Claude &gt; Verificar atualizações. Windows: botão ☰ &gt; Ajuda &gt; Verificar atualizações.</p>
{ROD}</section>"""


IDEIAS = [
    ("Lembrete de alongar", "pra quem passa o dia sentado",
     "Crie um app pequeno para o meu computador que me lembre de alongar a cada 1 hora. "
     "Em cada lembrete, mostre um alongamento simples diferente, com uma frase de instrução. "
     "Quero um botão para pausar e outro para pular. Visual limpo e letras grandes.",
     "Notificações. O app pede antes; você responde Permitir ou Não permitir.",
     "Não é orientação de saúde: se sentir dor, pare e procure um profissional."),
    ("Timer de foco", "na barra de cima do Mac ou perto do relógio no Windows",
     "Crie um timer de foco de 25 minutos com pausa de 5 minutos que fique na barra de menus do Mac "
     "(ou na bandeja do sistema, no Windows). Mostre o tempo que falta e me avise quando cada bloco acabar. "
     "Quero começar, pausar e zerar com um clique.",
     "Item na barra de menus (Mac) ou ícone na bandeja (Windows), e notificações.",
     "Com ícone na barra ou na bandeja, o app continua rodando depois que você fecha a janela. Pra parar: Cmd+Q no Mac, ou Sair no menu do ícone no Windows."),
    ("Calculadora de preço", "pra quem vende produto",
     "Crie uma calculadora de preço de venda para o meu pequeno negócio. Eu digito o custo do produto, "
     "a taxa da maquininha em porcentagem, outros custos por unidade e a margem que eu quero. "
     "Mostre o preço de venda sugerido e quanto sobra para mim por unidade, e explique a conta embaixo em português simples.",
     "Nenhuma. Ela só faz conta na tela.",
     "Confira a fórmula com uma venda real e, se tiver, com o seu contador. Impostos mudam de negócio pra negócio."),
    ("Cronômetro de reunião", "que fica por cima das outras janelas",
     "Crie um cronômetro pequeno que fique por cima das outras janelas, para eu controlar o tempo de reuniões e chamadas. "
     "Eu escolho os minutos. Ele fica verde, muda para amarelo no último minuto e para vermelho quando o tempo estoura. "
     "Quero poder arrastar para o canto da tela.",
     "Ficar sobre outras janelas.",
     "Se ele atrapalhar, tire a permissão (veja a página de avisos) ou feche o app."),
    ("Renomear fotos por data", "pra organizar a pasta de fotos",
     "Crie um app para o meu computador que renomeie as fotos de uma pasta pela data em que foram tiradas, "
     "no formato 2026-12-04_001.jpg. Antes de renomear, mostre uma lista com o nome antigo e o novo "
     "e só aplique quando eu confirmar.",
     "Acesso total ao computador, porque ele mexe nos seus arquivos.",
     "Só libere porque foi você que pediu o app. Teste antes numa CÓPIA da pasta."),
]


def p_ideia(i: int):
    nome, sub, prompt, perm, aviso = IDEIAS[i]
    return f"""<section class="pg papel">
<div class="rot">ideia {i + 1} de 5</div>
<h2 style="font-size:84px">{nome}</h2>
<p style="margin-top:12px;font-size:30px;font-weight:700" class="hl">{sub}</p>
<div class="prompt"><div class="t">o prompt exato · copie e cole</div><div class="c">{prompt}</div></div>
<div style="display:flex;gap:22px;margin-top:28px">
  <div class="card c-borda" style="flex:1"><h3 style="font-size:28px">Permissão que ele pede</h3><p style="margin-top:8px;font-size:25px">{perm}</p></div>
  <div class="card c-borda" style="flex:1"><h3 style="font-size:28px">Fica de olho</h3><p style="margin-top:8px;font-size:25px">{aviso}</p></div>
</div>
<p style="margin-top:26px;font-size:25px">Depois: menu do artefato &gt; <b>Instalar como app</b> &gt; <b>Instalar</b>.</p>
{ROD}</section>"""


def p_avisos():
    return f"""<section class="pg preto">
<div class="rot">avisos honestos</div>
<h2>Antes de<br>dar <span class="hl">permissão</span></h2>
<ul class="l" style="margin-top:30px">
<li style="font-size:27px">O app pede antes de usar notificação, atalho de teclado, ficar sobre janelas, barra de menus ou acesso total.</li>
<li style="font-size:27px"><b>Acesso total</b> deixa o app rodar programas e ler, mudar ou apagar seus arquivos. A Anthropic não revisa os apps antes da instalação. <b>Não dê acesso total a app de outra pessoa.</b></li>
<li style="font-size:27px">Toda vez que o app muda, até por um ajuste seu, ele pede as permissões de novo.</li>
<li style="font-size:27px">Criar e usar o app gasta o limite de uso do seu plano.</li>
<li style="font-size:27px">O Claude pode errar. Teste o app antes de confiar nele.</li>
</ul>
<p style="margin-top:26px;font-size:24px">Tirar permissão: com o app aberto, no Mac clique no nome do app na barra de menus &gt; Permissões; no Windows, botão direito na barra de título &gt; Permissões. Desinstalar: no Claude, Arquivo &gt; Apps &gt; Desinstalar.</p>
<p class="mono" style="margin-top:22px;font-size:20px;opacity:.75">Fonte: <a href="{AJUDA}">support.claude.com, "Instalar um artefato como um app"</a>, conferido em {CONFERIDO}. Função em beta: pode mudar.</p>
{ROD}</section>"""


def p_saiba_mais():
    return f"""<section class="pg laranja">
<div class="rot">saiba mais</div>
<h2 style="font-size:84px;margin-top:30px">Curtiu pedir<br>coisa pro Claude?</h2>
<p class="lead" style="font-size:32px;max-width:820px">No primeiro post do perfil eu mostrei uma agência de social media inteira dentro do Claude Code: 17 agentes que passam o trabalho um pro outro, e nada sai sem você aprovar.</p>
<p class="lead" style="font-size:28px;max-width:820px">Os agentes e o guia de instalação são um pacote pago, na Hotmart. Pra usar, você precisa do Claude Code, que vem nos planos pagos do Claude.</p>
<div style="margin-top:44px"><a class="botao" style="background:{M.TINTA};color:{M.PAPEL}" href="{HOTMART}">Saiba mais →</a></div>
<p class="mono" style="margin-top:22px;font-size:20px;word-break:break-all">{HOTMART}</p>
{ROD}</section>"""


def p_fim():
    return f"""<section class="pg preto">
<div class="rot">gostou?</div>
<h2 style="font-size:120px;margin-top:40px">Me<br><span class="hl">segue</span></h2>
<p class="lead" style="font-size:34px;max-width:620px">Um reel = uma coisa que você consegue fazer hoje com o Claude.</p>
<div style="position:absolute;left:84px;top:800px">
<div style="font-family:'Archivo Black';font-size:64px;line-height:.9;letter-spacing:-.035em">IA além<br>do básico<span style="display:inline-block;width:.42em;height:.7em;margin-left:.08em;background:{M.LARANJA}"></span></div>
<div class="mono" style="font-size:34px;margin-top:16px">{M.ARROBA}</div>
<p style="font-size:20px;margin-top:30px;opacity:.75;max-width:560px">Perfil independente, sem vínculo com a Anthropic. "Claude" é produto da Anthropic, citado só pra explicar onde o app roda.</p></div>
<div class="masc" style="position:absolute;right:60px;bottom:110px;width:330px">{MASC_CLARO}</div>
{ROD}</section>"""


PAGINAS = [capa, p_oque, p_antes, p_passos] + [lambda i=i: p_ideia(i) for i in range(5)] + [p_avisos, p_saiba_mais, p_fim]


def rod(n: int, total: int) -> str:
    return f'<div class="rod"><span>{M.ARROBA} · {TAG}</span><span>{n}/{total}</span></div>'


def doc(secoes: str, titulo: str) -> str:
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{titulo}</title>'
            f'<style>{css(AQUI)}</style></head><body>{secoes}</body></html>')


def main():
    total = len(PAGINAS)
    secoes = []
    for i, f in enumerate(PAGINAS, 1):
        s = f().replace(ROD, rod(i, total))
        secoes.append(s)
        html = AQUI / f"pagina-{i:02d}.html"
        html.write_text(doc(s, f"{TAG} {i}/{total}"), encoding="utf-8")
        M.render_png(html, AQUI / f"pagina-{i:02d}.png", W, H)
    texto = "".join(secoes)
    for proibido in ("ia.descomplicando", "R$", "—"):
        if proibido in texto:
            raise SystemExit(f"erro: o PDF tem '{proibido}'")
    completo = AQUI / "documento.html"
    completo.write_text(doc(texto, "Uma frase vira um app · IA além do básico"), encoding="utf-8")
    pdf = PECAS / "app-isca.pdf"
    M.render_pdf(completo, pdf, W, H)
    print(f"ok: {pdf} ({total} páginas)")


if __name__ == "__main__":
    main()
