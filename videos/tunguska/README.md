# Tunguska, 1908: a explosão no céu

Episódio de @curiosidades.historicas.ia. São duas versões, ambas em 1080×1920 e com o áudio em -14 LUFS:

| Versão | Duração | Arquivo |
|---|---|---|
| YouTube, com inscreva-se + sino | 57,2 s | `curiosidades_tunguska_yt.mp4` |
| Instagram/TikTok | 55 s | `curiosidades_tunguska.mp4` |

## Capa

`compositions/capa.html` ocupa os primeiros 0,65 s do vídeo e mostra "80 MILHÕES DE ÁRVORES". No YouTube, escolha esse quadro como capa do Short. Para Instagram e TikTok, use `renders/capa_tunguska.jpg`, que é o quadro em 0,3 s.

## Cenas

| # | Cena | Início (s) | Duração (s) |
|---|------|-----------|-------------|
| 0 | capa (sobreposta) | 0 | 0.65 |
| 1 | abertura (1908, Tunguska) | 0 | 4.45 |
| 2 | explosao (1.000× Hiroshima) | 4.45 | 3.25 |
| 3 | arvores (80 milhões, 2.150 km², padrão radial) | 7.7 | 8.3 |
| 4 | testemunha (Vanavara, 65 km, "o céu se partiu em dois") | 16.0 | 9.45 |
| 5 | quase | 25.45 | 2.65 |
| 6 | londres (noites claras, jornal à meia-noite) | 28.1 | 5.85 |
| 7 | kulik (1927, nenhuma cratera) | 33.95 | 6.9 |
| 8 | asteroide (~50 m, explosão a 5–10 km) | 40.85 | 6.3 |
| 9 | final (parte 2: Cheliabinsk 2013, comenta TUNGUSKA) | 47.15 | 10.05 |
| — | inscreva (só na versão YouTube) | 52.6 | 4.6 |

## Como gerar as versões

1. Rode `python3 tools/cenas.py` para gerar as cenas e `python3 tools/legendas.py` para as legendas.
2. Renderize. O `index.html` já está na versão YouTube.
3. Finalize com `tools/finaliza.sh raw.mp4 saida.mp4 52.6`. O script mixa o clique e o sino, normaliza para -14 LUFS e codifica.
4. Para a versão Instagram/TikTok, antes de renderizar:
   - remova o bloco `inscreva` do `index.html`;
   - mude a duração total para 55 e a da cena `final` para 7.85;
   - finalize com `tools/finaliza.sh` sem o terceiro argumento.

## Créditos

- Narração: voz "Ätzøk", ElevenLabs (eleven_multilingual_v2), na velocidade 1,07.
- Música: "Dark Times", de Kevin MacLeod (incompetech.com), licença CC BY 4.0 (http://creativecommons.org/licenses/by/4.0/).
- Imagens (Wikimedia Commons, domínio público):
  - Árvores derrubadas em Tunguska, expedição de Kulik, 1929 (Tunguska Ereignis-1.jpg).
  - Pântano no epicentro de Tunguska, 1930.
  - Retrato de Leonid Kulik, 1929.
  - James McNeill Whistler, *Nocturne: Grey and Gold, Westminster Bridge* (1871–72).

## Fontes

- Wikipedia, "Tunguska event".
- EBSCO Research Starters, "Tunguska event".
- APS News, "June 30, 1908: The Tunguska Event".
- Royal Museums Greenwich, "Tunguska event".
