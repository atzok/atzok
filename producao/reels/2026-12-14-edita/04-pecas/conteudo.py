"""Textos da isca e do guia EDITA. Os prompts ficam aqui para irem iguais ao PDF e ao kit (prompts.md)."""
from oferta import CONFERIDO

FONTES = f"fontes conferidas em {CONFERIDO}: support.claude.com (\"Upload files to Claude\" e \"Use Claude Code with your Pro, Max, or Ultra plan\"), claude.com/pricing, code.claude.com/docs"

# ---------- prompts (título, quando usar, texto) ----------
PROMPTS = [
    ("Preparar", "uma vez por computador",
     "Quero editar vídeos nesta pasta. Confere se o ffmpeg e o Whisper da OpenAI estão instalados. "
     "Se faltar algum, me explica o que vai instalar e pede a minha permissão antes de rodar cada comando. "
     "No fim, roda ffmpeg -version e whisper --help pra provar que funcionou."),
    ("Transcrever", "todo vídeo, primeiro passo",
     "O vídeo bruto é bruto/video.mp4. Extrai o áudio em audio/voz.wav (mono, 16 kHz), transcreve em português com o Whisper, "
     "modelo small, com tempo por palavra, e salva em audio/transcricao.json e audio/transcricao.txt. "
     "Me mostra as 10 primeiras palavras com início e fim pra eu conferir se bateu."),
    ("Cortar", "silêncios e frases repetidas",
     "Usa o silencedetect do ffmpeg e a audio/transcricao.json pra achar: silêncios maiores que 0,4 s e frases que eu repeti "
     "(fica sempre com a última vez que eu falei). Antes de cortar, me mostra uma tabela com início, fim e motivo de cada corte. "
     "Deixa 0,08 s de folga em volta da fala pra não comer sílaba. Depois que eu aprovar, gera cortes/cortado.mp4 "
     "e transcreve de novo o vídeo cortado, pra legenda usar os tempos novos."),
    ("Reenquadrar", "vídeo deitado para 9:16",
     "O vídeo está em 16:9. Gera uma versão 1080x1920 (9:16) recortando o centro, mas antes extrai 3 quadros em PNG "
     "(começo, meio e fim), olha cada um e me diz se o meu rosto fica dentro do recorte. Se não ficar, propõe outro ponto de corte."),
    ("Legendar", "legenda palavra por palavra",
     "Cria a legenda queimada no vídeo cortado: no máximo 3 palavras na tela, a palavra que estou falando em destaque "
     "(fundo [SUA COR], texto branco), fonte [SUA FONTE] em negrito, centralizada, com a base a 380 px do rodapé pra fugir dos botões do Reels. "
     "Usa os tempos de palavra da transcrição nova. Renderiza só os primeiros 10 segundos pra eu aprovar antes do vídeo inteiro."),
    ("Animar", "títulos e motion em código",
     "Cria uma animação em HTML e CSS, 1080x1920, para a frase \"[SUA FRASE]\": entra palavra por palavra no tempo da fala "
     "(use a transcrição), fundo [SUA COR], fonte [SUA FONTE]. Expõe uma função renderAt(t) que desenha o quadro do segundo t. "
     "Depois captura os quadros com o Playwright a 30 fps e junta com o ffmpeg num .mov com fundo transparente ou num .mp4. "
     "Me mostra 3 quadros em PNG antes de renderizar tudo."),
    ("Áudio", "trilha, efeitos e volume",
     "Mistura o áudio do vídeo final: a voz na frente; a trilha musica/trilha.mp3 baixa e abaixando sozinha quando eu falo "
     "(sidechain); os efeitos da pasta efeitos/ nos cortes que eu listar. Nivela com o loudnorm do ffmpeg em duas passagens, "
     "alvo -14 LUFS integrado e pico -1 dBTP. Me mostra a medição antes e depois."),
    ("Exportar", "arquivo pronto para postar",
     "Exporta final/reel.mp4: 1080x1920, 30 fps constante, H.264, yuv420p, áudio AAC 48 kHz. "
     "Confere com ffprobe e me mostra duração, resolução, fps e tamanho do arquivo."),
    ("Revisar", "antes de mostrar pra alguém",
     "Revisa o final/reel.mp4 como um editor chato: extrai um quadro PNG a cada troca de cena e em cada palavra destacada da legenda, "
     "olha cada quadro e me aponta: texto cortado ou fora da zona segura, legenda atrasada em relação à fala, erro de português, "
     "corte no meio de palavra e trecho mudo. Não corrige nada sozinho: me passa a lista com o segundo de cada problema."),
    ("Capa", "capa do reel",
     "Cria a capa do reel em 1080x1920 com o título \"[SEU TÍTULO]\" em no máximo 3 linhas, legível no tamanho da grade do perfil "
     "(confere reduzindo pra 270 px de largura), nas minhas cores. Salva em final/capa.png e me mostra."),
]

ISCA = [  # 7 páginas, 1080x1350
    {"tipo": "capa", "linhas": ["O Claude", "edita o seu", "[vídeo]"], "rotulo": "O passo a passo · grátis", "sub": "o que ele faz, do que você precisa e 3 prompts para começar hoje"},
    {"tipo": "texto", "rotulo": "01 · A verdade", "titulo": ["Ele não", "[assiste]", "o vídeo"], "corpo": """
<p>Pelo chat, o Claude não abre arquivo de vídeo. A lista oficial de arquivos aceitos tem PDF, documentos, planilhas e imagens. MP4 e MOV não estão lá.</p>
<p>Quem edita é o <b>Claude Code</b>. Ele roda no seu computador, lê e cria arquivos e executa programas. Os programas que editam vídeo de verdade (ffmpeg, Whisper) são gratuitos, e ele usa esses programas por você.</p>
<p>Em vez de assistir, ele <b>mede</b>: transcreve a fala com o tempo de cada palavra, acha os silêncios pela forma de onda e tira fotos do vídeo pra olhar quadro a quadro.</p>"""},
    {"tipo": "texto", "rotulo": "02 · Do que você precisa", "titulo": ["4 coisas", "e [nenhuma]", "é editor"], "corpo": """
<ol>
<li><b>Claude Pro ou acima.</b> O Claude Code vem incluso no Pro, Max e Ultra. No plano grátis, não vem. Preço atual em claude.com/pricing.</li>
<li><b>Um computador</b> com Mac, Windows ou Linux, onde ficam o vídeo e os programas.</li>
<li><b>ffmpeg e Whisper</b>, gratuitos. O Claude instala com você, pedindo permissão a cada comando.</li>
<li><b>Uma pasta por vídeo</b>, com o arquivo bruto dentro. É ali que o Claude trabalha.</li>
</ol>"""},
    {"tipo": "fluxo", "rotulo": "03 · O fluxo", "titulo": ["5 passos", "do bruto ao [post]"], "passos": [
        ("Transcrever", "a fala vira texto com o tempo de cada palavra"),
        ("Cortar", "silêncios e frases repetidas saem, com a sua aprovação"),
        ("Legendar e animar", "legenda palavra por palavra e títulos feitos em código"),
        ("Áudio", "trilha baixa, efeitos e volume nivelado"),
        ("Revisar e exportar", "você aprova cada versão. Nada sai sem você ver"),
    ]},
    {"tipo": "prompts", "rotulo": "04 · Prompts prontos", "idx": [1, 2]},
    {"tipo": "prompts", "rotulo": "05 · Prompts prontos", "idx": [4], "depois": """
<div class="caixa"><b>Antes de postar, confira:</b> a legenda acende junto com a fala? Nenhum texto encosta na borda nem fica atrás dos botões do Reels? Algum corte comeu o começo de uma palavra? O volume está parecido com o dos outros vídeos do seu feed?</div>"""},
    {"tipo": "oferta"},
]

GUIA = [  # produto pago, 1080x1350
    {"tipo": "capa", "linhas": ["Edição", "com", "[Claude]"], "rotulo": "Guia completo", "sub": "do vídeo bruto ao reel pronto, editando com o Claude Code no seu computador"},
    {"tipo": "sumario"},
    {"tipo": "texto", "rotulo": "Como funciona", "titulo": ["Ele não vê.", "Ele [mede]."], "corpo": """
<p>O app do Claude não recebe vídeo. O Claude Code roda no seu computador, lê e escreve arquivos e executa programas. Editar vídeo com ele é pedir, em português, que ele use os programas certos e te mostre o resultado.</p>
<table>
<tr><td><b>Ouvir</b></td><td>Whisper transcreve a fala com o tempo de cada palavra.</td></tr>
<tr><td><b>Ver</b></td><td>ffmpeg tira quadros em PNG; o Claude Code lê imagens e descreve o que vê.</td></tr>
<tr><td><b>Medir</b></td><td>ffmpeg acha silêncios (silencedetect) e mede volume (loudnorm).</td></tr>
<tr><td><b>Fazer</b></td><td>ffmpeg corta, junta, reenquadra e exporta. HTML + CSS viram animação.</td></tr>
</table>
<p>A regra de ouro do guia inteiro: <b>ele propõe, você aprova</b>. Todo prompt aqui pede para ver a lista ou um trecho antes do vídeo inteiro.</p>"""},
    {"tipo": "texto", "rotulo": "Do que você precisa", "titulo": ["O kit [grátis]", "+ o Pro"], "corpo": """
<table>
<tr><td><b>Claude Code</b></td><td>Incluso no Pro, Max e Ultra; não incluso no grátis. Preço atual em claude.com/pricing.</td></tr>
<tr><td><b>ffmpeg</b></td><td>Grátis, código aberto. Corta, junta, mede e exporta.</td></tr>
<tr><td><b>Whisper</b></td><td>Grátis (MIT), da OpenAI. Roda no seu computador.</td></tr>
<tr><td><b>Playwright</b></td><td>Grátis. Fotografa a animação quadro a quadro.</td></tr>
<tr><td><b>HyperFrames</b></td><td>Opcional, grátis (Apache 2.0), da HeyGen: HTML vira vídeo.</td></tr>
</table>
<p class="nota">Remotion também faz vídeo com código, mas é "source-available": empresa acima de um certo tamanho precisa de licença paga. Confira a licença antes de usar em cliente.</p>
<p>Computador: Mac, Windows ou Linux. Comece pelo modelo <code>small</code> do Whisper.</p>"""},
    {"tipo": "texto", "rotulo": "Instalar", "titulo": ["Uma vez", "e [pronto]"], "corpo": """
<p><b>1. Claude Code</b> (comando oficial em code.claude.com/docs):</p>
<div class="cmd">Mac e Linux · curl -fsSL https://claude.ai/install.sh | bash</div>
<div class="cmd">Windows (PowerShell) · irm https://claude.ai/install.ps1 | iex</div>
<p>Feche e abra o terminal, rode <code>claude</code> e entre com a sua conta.</p>
<p><b>2. Crie a pasta do vídeo</b>, entre nela e abra o Claude:</p>
<div class="cmd">mkdir meu-reel &amp;&amp; cd meu-reel &amp;&amp; claude</div>
<p><b>3. Peça a instalação do resto</b> com o prompt "Preparar" (próxima página). Ele usa o instalador do seu sistema (Homebrew no Mac, winget no Windows, apt no Linux; Whisper pelo pip) e pede permissão antes de cada comando.</p>"""},
    {"tipo": "prompts", "rotulo": "Preparar", "idx": [0], "depois": """
<p><b>Organize a pasta assim</b> (o kit traz o modelo pronto):</p>
<div class="arvore">meu-reel/<br>├── CLAUDE.md      ← regras do seu estilo<br>├── bruto/         ← vídeo original, nunca editado<br>├── audio/         ← voz e transcrição<br>├── cortes/  animacao/  efeitos/  musica/<br>└── final/         ← o que vai pro ar</div>
<p>O <code>CLAUDE.md</code> é lido pelo Claude Code toda vez que você abre a pasta. Coloque nele as suas cores, fontes, tamanho da legenda e o que nunca fazer. Assim você não repete isso em todo prompt.</p>"""},
    {"tipo": "prompts", "rotulo": "Passo 1 · Transcrever", "idx": [1], "depois": """
<p><b>Por que primeiro:</b> todo o resto usa a transcrição. Corte, legenda e animação acontecem no tempo das palavras.</p>
<p><b>Modelos do Whisper:</b> tiny, base, small, medium e large. Quanto maior, mais preciso e mais lento. Comece no <code>small</code>; se errar muitos nomes, peça o <code>medium</code>.</p>
<p><b>Confira:</b> nomes próprios e termos em inglês. Peça: "troca X por Y na transcrição" antes de seguir.</p>"""},
    {"tipo": "prompts", "rotulo": "Passo 2 · Cortar", "idx": [2], "depois": """
<p><b>O que muda o resultado:</b></p>
<ul>
<li><b>0,4 s</b> de silêncio é um ponto de partida. Vídeo acelerado: 0,25 s. Conversa calma: 0,6 s.</li>
<li><b>Folga de 0,08 s</b> evita cortar a primeira sílaba.</li>
<li><b>Peça a tabela antes.</b> Riscar uma linha da tabela custa segundos. Refazer o vídeo custa minutos.</li>
</ul>
<p>Quer o "zoom no corte" dos vídeos falados? Peça: "a cada corte, alterna entre 100% e 110% de zoom pra esconder o pulo".</p>"""},
    {"tipo": "prompts", "rotulo": "Passo 3 · Reenquadrar", "idx": [3], "depois": """
<p><b>A técnica que muda tudo:</b> pedir para ele extrair quadros em PNG e <b>olhar</b>. O Claude Code lê imagens. É assim que ele "vê" o vídeo: por fotos nos momentos que importam.</p>
<p>Use isso em qualquer etapa: "extrai o quadro do segundo 12 e me diz se o texto está legível".</p>"""},
    {"tipo": "prompts", "rotulo": "Passo 4 · Legendar", "idx": [4], "depois": """
<p><b>Zona segura do Reels:</b> os botões e a descrição cobrem a parte de baixo e a lateral direita. Por isso o prompt sobe a legenda. Renderize 10 s e olhe no celular antes do vídeo inteiro.</p>
<p><b>Duas formas de fazer:</b> legenda ASS queimada pelo ffmpeg (rápida, simples) ou legenda em HTML capturada quadro a quadro (qualquer animação). Peça a primeira para começar.</p>"""},
    {"tipo": "prompts", "rotulo": "Passo 5 · Animar", "idx": [5], "depois": """
<p><b>Por que HTML:</b> tudo que dá pra fazer numa página (fontes, cores, blocos, movimento) vira vídeo. O segredo é a função <code>renderAt(t)</code>: com ela, cada quadro é desenhado no tempo exato, sem tremer.</p>
<p><b>Peça movimentos com nome:</b> "entra de baixo com máscara", "carimbo que cresce e assenta", "contador subindo". Se não souber o nome, descreva e peça: "qual o nome desse efeito?".</p>"""},
    {"tipo": "prompts", "rotulo": "Passo 6 · Áudio", "idx": [6], "depois": """
<p><b>-14 LUFS</b> é um alvo comum para vídeos em rede social (não é regra publicada por elas). O que importa: todos os seus vídeos no mesmo volume.</p>
<p><b>Música e efeitos:</b> use só o que você tem direito de usar (biblioteca da própria rede, bancos CC0 ou licença comprada). Guarde a origem num arquivo CREDITOS.md na pasta.</p>
<p><b>Duas passagens</b> no loudnorm medem primeiro e corrigem depois. Fica mais preciso que uma passagem só.</p>"""},
    {"tipo": "prompts", "rotulo": "Passo 7 · Exportar e capa", "idx": [7, 9]},
    {"tipo": "prompts", "rotulo": "Passo 8 · Revisar", "idx": [8], "depois": """
<p><b>Checklist do editor chato:</b></p>
<ul>
<li>A legenda acende junto com a palavra?</li>
<li>Algum texto encosta na borda ou fica atrás dos botões?</li>
<li>Algum corte comeu sílaba ou deixou respiração?</li>
<li>Algum trecho ficou sem som (fim da música, efeito faltando)?</li>
<li>Português conferido, inclusive acentos dentro dos destaques?</li>
</ul>"""},
    {"tipo": "texto", "rotulo": "Dia a dia", "titulo": ["A receita", "de [um reel]"], "corpo": """
<p>Depois de editar 2 ou 3 vídeos, junte os prompts que funcionaram numa receita. Cole no <code>CLAUDE.md</code>:</p>
<div class="prompt"><span>receita</span>Quando eu disser "edita o reel": transcreve bruto/video.mp4, me mostra a tabela de cortes e espera eu aprovar; corta e transcreve de novo; aplica a legenda do meu estilo; mistura o áudio em -14 LUFS; exporta final/reel.mp4; revisa como editor chato e me mostra a lista. Pare e espere a minha aprovação depois dos cortes e no fim.</div>
<p>A partir daí, um vídeo novo é: jogar o arquivo em <code>bruto/</code>, abrir o Claude na pasta e dizer "edita o reel". Você entra nos dois portões: cortes e versão final.</p>"""},
    {"tipo": "texto", "rotulo": "Problemas comuns", "titulo": ["Deu [ruim]?"], "corpo": """
<table class="prob">
<tr><td><b>Legenda atrasada</b></td><td>A transcrição é do vídeo antes do corte. Peça para transcrever de novo o vídeo cortado.</td></tr>
<tr><td><b>Corte come sílaba</b></td><td>Aumente a folga para 0,12 s nos cortes apontados.</td></tr>
<tr><td><b>Vídeo do celular dessincroniza</b></td><td>Celular grava com fps variável. Peça: "converte o bruto para 30 fps constante antes de tudo".</td></tr>
<tr><td><b>Cores lavadas (iPhone)</b></td><td>Vídeo em HDR. Peça: "converte de HDR para SDR (BT.709) antes de editar".</td></tr>
<tr><td><b>Fonte errada no vídeo</b></td><td>A fonte não está instalada ou não foi carregada no HTML. Peça para conferir com um quadro PNG.</td></tr>
<tr><td><b>Áudio estourado</b></td><td>Peça a medição do pico; o alvo é -1 dBTP.</td></tr>
<tr><td><b>Ficou lento</b></td><td>Peça para renderizar só o trecho que mudou e juntar com o resto.</td></tr>
</table>"""},
    {"tipo": "biblioteca"},
    {"tipo": "fim"},
]
