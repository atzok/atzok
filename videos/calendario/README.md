# Os 10 dias que sumiram (1582)

Episódio de @curiosidades.historicas.ia: 55 s, 1080×1920, áudio em -14 LUFS.

Santa Teresa de Ávila morreu na noite de 4 de outubro de 1582, e o dia seguinte foi 15 de outubro. O episódio explica a reforma gregoriana e por que a Revolução de Outubro aconteceu em novembro. Gancho da parte 2: o ano de 445 dias.

## Cenas

| # | Cena | Início (s) | Duração (s) |
|---|------|-----------|-------------|
| 1 | abertura (Teresa, 1582) | 0 | 5.45 |
| 2 | pulo (folha de outubro de 1582) | 5.45 | 6.45 |
| 3 | minutos (Júlio César, 365d 6h × 365d 5h 49min) | 11.9 | 9.1 |
| 4 | acumulo (46 a.C. → 1582 = 10 dias) | 21.0 | 4.9 |
| 5 | papa (Gregório XIII, quinta 4 → sexta 15) | 25.9 | 6.05 |
| 6 | quase | 31.95 | 2.35 |
| 7 | inglaterra (Hogarth, −11 dias) | 34.3 | 6.6 |
| 8 | russia (25 out = 7 nov) | 40.9 | 5.85 |
| 9 | final (parte 2, comenta CALENDÁRIO) | 46.75 | 8.25 |

As cenas são geradas por `tools/cenas.py`, e as legendas por `tools/legendas.py`.

## Créditos

- Narração: voz "Ätzøk", ElevenLabs (eleven_multilingual_v2).
- Música: "Lightless Dawn", Kevin MacLeod (incompetech.com), licença CC BY 4.0 (http://creativecommons.org/licenses/by/4.0/).
- Imagens (Wikimedia Commons):
  - *Santa Teresa de Jesús*, Museo del Prado (domínio público).
  - *Retrato do papa Gregório XIII*, Lavinia Fontana (domínio público).
  - *Bust of Julius Caesar* (CC0).
  - William Hogarth, *An Election Entertainment*, Plate I, 1755, Metropolitan Museum of Art (CC0).
  - *Palácio de Inverno após a tomada*, Petrogrado, 1917 (domínio público).

## Fontes

- Wikipedia, "Adoption of the Gregorian calendar" e a lista de datas de adoção.
- catholic.com e Aleteia, sobre a morte e a festa de Santa Teresa.
- tondering.dk, Calendar FAQ.

## Versão YouTube (inscreva-se + sino)

`compositions/inscreva.html` é um bloco de 4,6 s, reaproveitável em qualquer episódio. Um botão vermelho "INSCREVA-SE" é clicado e vira "INSCRITO ✓"; em seguida o sino é clicado, fica amarelo e balança.

- **Montagem.** O bloco entra no `index.html` por cima da cartela final, cerca de 6 s depois do início dela, com `z-index` 25.
- **Cartela final.** Foi esticada para 10,75 s, e o vídeo passou a ter 57,5 s.
- **Sons.** O clique e o "plim" do sino são sintetizados com ffmpeg e mixados antes do loudnorm:
  - cliques em 54,05 s e 54,95 s;
  - sino em 55,1 s.
- **Instagram e TikTok.** Para essas plataformas, sem o CTA, remova o bloco `inscreva` do `index.html` e volte a cartela final para 8,25 s.
