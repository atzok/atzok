# HUMANAS SEM SONO: identidade do curso

O curso de humanas do canal @curiosidades.historicas.ia (playlist "Humanas Sem Sono · ENEM").
São aulas horizontais (1920×1080) de 6 a 8 minutos, apresentadas pelo **Prof. Anacrônico**.

Prévias de cada peça: `identidade/previa/*.jpg`. O código das peças está em `identidade/tools/cenas.py` e o do personagem em `identidade/tools/professor.py`.

## O nome

**HUMANAS SEM SONO.** Na marca, o "zzz" aparece riscado em vermelho, como uma promessa: aula de humanas que não dá sono.
- **Slogan:** "a aula de humanas que não te deixa dormir".
- **Bordão de abertura:** "Fala, viajante do tempo! Senta que lá vem prova!"

## O Prof. Anacrônico

Um professor de história que se perdeu no tempo. O medalhão no peito é a moeda dourada do canal, que funciona como a máquina do tempo dele. Por isso ele aparece em qualquer época, sempre no lugar errado. O nome é uma piada interna: "anacronismo" é um conceito que cai no ENEM.

**Visual:**
- careca no topo, com um topete em mola;
- dois tufos de cabelo branco "explodidos" dos lados;
- óculos redondos enormes, sobrancelhas e bigodão brancos;
- paletó de tweed marrom, gravata-borboleta amarela (a cor do canal) e giz na mão.

**Personalidade:**
- Fala rápido, se empolga e não sabe explicar sem gesticular.
- Quando chega num ponto que cai na prova, os olhos viram espirais ("modo eureka") e ele grita "ANOTA AÍ!".
- Trata o aluno como "viajante".

**Bordões:**

| Momento | Fala |
|---|---|
| Abertura | "Fala, viajante do tempo!" |
| Conceito-chave | "Anota aí, que isso cai!" |
| Pegadinha | "Opa, opa, opa! Aqui o ENEM te pega." |
| Questão | "Pausa o vídeo! Eu espero." |
| Fechamento | "Aula dada é aula estudada. Até a próxima viagem!" |

**Poses do rig** (`professor(prefixo, pose)`):
- `aponta`: indicador para cima.
- `pausa`: palma aberta.

**Animações prontas:**
- `entra_js`: salta de baixo, com antecipação e mola.
- `fala_js`: boca em 3 formas. Na aula, ela vai sincronizada com a narração.
- `pisca_js`: piscada.
- `respira_js`: respiração e pêndulo do medalhão.
- `eureka_js`: olhos em espiral, sobrancelhas para cima e braço dando um tranco.

**A voz:** "Prof. Anacrônico", uma voz própria criada na ElevenLabs (id `Rqta1OpE5KCTk1dyFBWk`) e escolhida entre 5 amostras (`vozes/`). Modelo eleven_multilingual_v2, velocidade 1,12. A narração sai de `tools/tts_prof.py`. Os Shorts continuam com a voz Ätzøk.

## Paleta

| Nome | Hex | Uso |
|---|---|---|
| Amarelo | `#FFD400` | Destaques, palavra ativa da legenda, sublinhados |
| Lousa | `#15221D` (degradê até `#0A110E`) | Fundo de todas as cenas |
| Giz | `#EFECE2` | Desenhos à mão, textos manuscritos |
| História | `#FF5A36` | Etiquetas, capas e selo "CAI NO ENEM" das aulas de História |
| Geografia | `#1FC8B4` | O mesmo, nas aulas de Geografia |
| Filosofia e Sociologia | `#B07CFF` | O mesmo, nas aulas de Filosofia e Sociologia |

## Tipografia

| Fonte | Uso |
|---|---|
| Montserrat Black | Títulos, números e legendas karaokê |
| Oswald | Rótulos e etiquetas, em caixa alta e espaçada |
| Caveat Brush | A "letra do professor": anotações em giz e subtítulos |
| Permanent Marker | Gritos: "ANOTA AÍ!", "PAUSA O VÍDEO!" |

Caveat Brush e Permanent Marker estão em `identidade/assets/fonts/`, com licença OFL.

## Peças fixas de toda aula

| Peça | Duração | O que acontece |
|---|---|---|
| Vinheta | 5 s | Risco de giz, moeda girando, "HUMANAS / SEM SONO" batendo, "zzz" riscado, professor saltando e a etiqueta "AULA NN · FRENTE" |
| Capítulo | 4 s | Número gigante em giz apagado, etiqueta da frente, título e sublinhado amarelo desenhado; o professor aponta |
| Explicação | variável | Quadro colado com fita amarela (desenho em giz, mapa ou pintura), cartão de conceito e legenda karaokê embaixo; o professor fala ao lado |
| Anota aí | 4 s | Post-it amarelo que entra girando, carimbo "CAI NO ENEM" e o professor em modo eureka |
| Questão | cerca de 15 s | Questão autoral estilo ENEM em cartão claro, "PAUSA O VÍDEO!" e timer de 5 s; a correta fica verde, as outras apagam, e vem a explicação |
| Resumão | 8 a 10 s | Tópicos com check desenhado em giz |
| Próxima aula | 6 s | Número e título da próxima aula, moeda, @ e "INSCREVA-SE · ATIVA O SINO" |

## Movimento

O arquétipo é **Brincalhão e enérgico**. As constantes:
- **Curva-assinatura:** `back.out(1.8)` para tudo que entra. Saídas usam `power2.in` e são 30% mais curtas que as entradas.
- **Durações:** 0,2 s para batidas e carimbos, 0,35 s para cartões e títulos, 0,6 s para traços de giz e revelações manuscritas.
- **Entrada padrão:** o texto "bate", saindo de escala 1,4–1,6 para 1 com overshoot. Escrita à mão se revela da esquerda para a direita, como giz.
- **Camadas:**
  - primária: título ou cartão;
  - secundária: sublinhado, check ou carimbo;
  - ambiente: poeira de giz flutuando, respiração do professor e pêndulo do medalhão.
- **Personagem:**
  - Toda mudança de humor tem antecipação → ação → assentamento.
  - Ele pisca a cada 3–5 s e respira sempre.
  - A cabeça lidera e o braço vem depois.
- No máximo 1/3 dos elementos se mexendo ao mesmo tempo.

## Capas (thumbnails)

São 1920×1080, exportadas em 1280×720, e seguem sempre a mesma fórmula:

1. **Faixa diagonal** na cor da frente, ocupando 55% da tela, à esquerda.
2. **Selo** "HUMANAS SEM SONO · AULA NN", com a moeda.
3. **Número ou fato chocante** em amarelo gigante, de até 2 palavras.
4. **Complemento** em branco, de 2 a 3 palavras.
5. **Linha manuscrita** com a ironia ("na 'democracia' de Atenas").
6. **Professor**, grande, em modo eureka (olhos em espiral e boca aberta), cortado na borda direita.

## Estrutura de cada aula (6–8 min)

1. **Gancho, 0–20 s:** o fato da capa dito logo de cara, a pergunta que a aula responde e "Fica até o fim que tem questão estilo ENEM".
2. **Vinheta, 5 s.**
3. **Três a cinco capítulos,** que viram os capítulos do YouTube na descrição. Cada um traz um "ANOTA AÍ".
4. **Pegadinha:** o erro que o ENEM costuma explorar.
5. **Questão estilo ENEM:** autoral, nunca copiada de prova.
6. **Resumão e próxima aula.**
