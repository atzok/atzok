# 04 · Peças · AGÊNCIA

Responsável: designer (sob o diretor-de-arte) · 03/12/2026

| Peça | Arquivo | Fonte |
|---|---|---|
| PDF da palavra AGÊNCIA (9 páginas, 1080×1350) | `agencia-17-agentes.pdf` | `pdf-agencia/gerar_pdf.py` (HTML por página em `pdf-agencia/pagina-*.html`, PNG de conferência `pagina-*.png`) |
| .zip dos 17 agentes (versão agência, limpa) | `agencia-17-agentes.zip` | `../fonte-agentes-agencia/` + `producao/pipeline/empacotar_agentes.py` |

## Páginas do PDF
1. Capa: A agência dentro do Claude · 2. O que é · 3. O time (gerente + 5 núcleos) · 4. Quem faz o quê (17 linhas) · 5. A esteira com os 3 portões · 6. O que você precisa (Claude Code, com fonte e data) · 7. Instalar em 4 passos · 8. Primeiro uso e aviso · 9. O que vem a seguir (seguir @ia.alemdobasico).

## Limpeza do .zip (dados de cliente e gosto pessoal)
- `docs/estudio-social.md`: "Dra. Bruna Almeida" → "Clínica Exemplo" (2 vezes).
- `curador-de-referencias.md`: "sempre azul cobalto" → "sempre a mesma cor de destaque"; arquivo de exemplo `ref-02-pop-ortodontia.jpg` → `ref-02-pop-colorido.jpg`.
- `diretor-de-arte.md`: exemplos "uma análise antes de qualquer procedimento" e "linhas douradas de análise facial" trocados por exemplos neutros.
- `estrategista.md`: exemplo "falta a doutora aparecer" → "falta a dona do negócio aparecer".
- `designer.md`: exemplo `carrossel_lentes` → `carrossel_dicas`.
- Adicionados `LEIAME.md` (instalação + aviso de arquivos de exemplo, sem vínculo com a Anthropic) e `.gitignore` (`trabalhos/`).
- O empacotador varre nomes de clientes, CEP, telefone, e-mail e o nome antigo do perfil; com achado, não gera o .zip.

## Fontes e imagens
Archivo Black, Inter e Space Mono (SIL OFL, licenças em `producao/identidade/v2/fonts/`). Mascote: Caio 8-bit do pacote v1. Nenhuma imagem de terceiros.

## Não feito (de propósito)
Nada foi enviado ao Drive nem compartilhado. Os links do PDF e do .zip entram na DM do ManyChat depois da aprovação do Caio.
