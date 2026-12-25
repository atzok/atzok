# Seu Anselmo Antena, design do canal

## Intenção
Canal novo de vídeos verticais que explicam coisas úteis e curiosas do dia a dia, no formato 3D do @explicando3d, com personagem e textos próprios. O dono quer **monetizar rápido**, com **um vídeo por dia**.

## Decidido pelo dono
- **Personagem:** Seu Anselmo Antena, senhor preto, bigode, sempre de boné, meio chato e ranzinza, que gosta de fazer as coisas e vai ensinando. Visual aprovado sem mudanças: `anselmo/referencia/visual-aprovado.jpg`.
- **Voz:** Ätzøk, da conta do dono (`uryfaA1hk373NdUgXjsg`). Substitui a voz nordestina, reprovada depois do primeiro vídeo.
- **Fala:** mineiro natural, pouca gíria, sem caricatura. A voz narra e o boneco age; não há sincronia de boca.
- **Posicionamento:** arquitetura, sustentabilidade e a passagem da cidade pro campo.
- **Temas:** quintal e varanda sustentável, casa fresca e bem construída, terreno, camping, conserto da casa. Sempre útil ou interessante.
- **Canal separado** do canal da família do Caê.
- **Nome e @:** Seu Anselmo Antena, `@seuanselmoantena`, se estiver livre.

## Propostas (o dono pode corrigir)
- **Duração:** 65 a 80 s. O programa do TikTok paga vídeos com mais de 1 minuto.
- **Redes:** o mesmo vídeo no TikTok (foco), Instagram e YouTube Shorts. O dono posta.
- **Bordões:** abre com bronca; fecha com elogio a contragosto ("É… até que ficou bom.").
- **Ordem dos temas:** começar por água, para reaproveitar canos, registros e banheiro.

## Não objetivos
Postagem automática, vídeos longos, novos personagens fixos.

## O que não pode acontecer
- Traços de caricatura racista (boca vermelha exagerada, nariz de palhaço) ou deboche do sotaque.
- Informação técnica errada. Todo roteiro passa por checagem em fonte confiável; eletricidade, gás e altura levam aviso de segurança na fala, e o que exige profissional é dito.
- Vídeos quase iguais. Cada tema tem cena, problema e piada próprios.
- Copiar roteiro, cenário ou marca do @explicando3d.

## Molde do vídeo
1. **0–3 s, bronca:** o problema já acontecendo na tela.
2. **Causa:** a câmera entra no objeto em corte.
3. **3 a 5 passos:** problema → "então tu faz…" → nome da peça em título amarelo.
4. **Teste final:** a prova de que funcionou.
5. **Fecho:** elogio a contragosto e pedido de comentário de uma palavra.

Na tela: uma palavra por vez, amarelo nas palavras fortes, etiquetas coloridas nos objetos, algo novo a cada 2 ou 3 s. Texto importante fora das áreas cobertas pelos botões dos apps.

## Abordagens
- **A) 3D em código com Three.js (escolhida):** sem custo por geração de vídeo, personagem sempre igual, peças reaproveitáveis. Luz mais simples.
- **B) Blender:** luz melhor, render mais pesado sem placa de vídeo.
- **C) Vídeo por IA:** custo por vídeo e personagem inconsistente.

O dono aprovou o visual de A no teste.

## Partes
- **Personagem:** poses reutilizáveis (ouvir, apontar, segurar, dedo em riste, mão na cintura, andar, agachar) e expressões (bravo, desconfiado, surpreso, contrariado-satisfeito).
- **Biblioteca de objetos:** vaso, torneira, chuveiro, caixa d'água, canos, horta, ferramentas; cada um com versão em corte.
- **Cenários:** banheiro, cozinha, quintal, telhado, terreno.
- **Roteiro:** texto mais marcações de câmera, pose, objeto e etiqueta, presas às palavras da fala.
- **Som:** voz, música baixa e efeitos gerados uma vez e guardados.
- **Saída por vídeo:** MP4 1080×1920, capa, título, legenda do post e checklist.

## Produção diária
Tema → roteiro → **dono aprova o texto** → voz → cena → conferência dos quadros → render → **dono aprova o vídeo**. No teste, 13 s levaram cerca de 2min40 de render, então 75 s devem levar uns 15 a 17 min. IA gratuita sugere temas e títulos; o roteiro final é do Claude, porque as gratuitas escreveram mal no outro canal.

## Episódios feitos
1. Quintal sustentável
2. Quintal nível máximo
3. Varanda em São Paulo
4. Barraca na chuva
5. Casa quente
6. Terreno em morro
7. Água da chuva
8. Casa de terra ensacada
9. Fogueira com pouca fumaça
10. Largar a cidade

## Ideias da primeira lista (conserto da casa)
1. Descarga que não para de correr
2. Torneira pingando
3. Como a caixa d'água enche e para sozinha
4. Chuveiro que não esquenta (disjuntor desligado antes de mexer)
5. Ralo com mau cheiro: para que serve o sifão
6. Cebolinha que rebrota no copo
7. Horta em garrafa PET que se rega sozinha
8. Composteira de balde sem fedor
9. Água de chuva: como captar para regar o quintal
10. Terreno de 10×25 com casa, horta e galinheiro

## Roteiro do vídeo 1 (para aprovar)
> Tá ouvindo essa água correndo? É dinheiro teu descendo pelo vaso! E tu dormindo.
> Quer ver? Pinga corante na caixa e espera vinte minutos, sem dar descarga. A água do vaso pintou? Então tá vazando, criatura.
> Abre a tampa. Não morde, não. Lá no fundo tem uma borrachinha que segura a água toda. Esse é o obturador. Com o tempo ele resseca, entorta e não veda mais.
> Então fecha o registro. Fecha primeiro, que eu te conheço! Dá descarga pra esvaziar a caixa.
> Solta a correntinha, tira a borracha velha e leva ela na loja. Leva, que tem mais de um modelo!
> Agora limpa a sede, que é onde a borracha senta. Sujeira aqui, e vaza tudo de novo.
> Encaixa a nova e prende a corrente com uma folguinha. Esticada demais, a borracha não fecha.
> Abre o registro, espera encher e escuta. Tá ouvindo? Nem eu. Silêncio.
> É… até que ficou bom. Comenta "descarga" se a tua tava cantando de noite.

Vale para caixa acoplada com obturador de borracha; na de torre com botão, a peça é o anel de vedação. Isso vai na legenda do post.

## Fica para quem constrói
Estrutura dos arquivos, formato do roteiro marcado, ajustes de luz, aceleração do render e correção dos defeitos do teste (braço atravessando o corpo ao virar, filetes de água simples).

## Qualidade e chamadas (a partir do vídeo 10)
- A régua é o vídeo 2: lugar único e cheio, câmera variada, Anselmo participando, frases que se ligam. Detalhes no `anselmo/LEIA.md`.
- Vídeos 1 a 9 ficam como estão.
- Cada vídeo sai em duas versões. Instagram: comentar, seguir, salvar, compartilhar. YouTube: comentar, se inscrever, sininho.

## Série da cidade (vídeos 11 a 15)
Enchente, calor, rio fedido, trânsito, árvore que cai e luz que acaba. Cada um mostra o problema, explica por que acontece e termina com o conserto. Fontes no `post.md` de cada episódio.

## Série do campo (vídeos 16 a 20)

| Nº | Tema | Palavra para comentar |
|---|---|---|
| 16 | Casa de campo chique que não vira forno | casa |
| 17 | Sítio que se sustenta em cinco rodas | sítio |
| 18 | Bioconstrução contada pelos três porquinhos | palha, bambu ou barro |
| 19 | Época certa de plantar no Sudeste | planta |
| 20 | Onde pôr a casa num lote de 10 por 25 | lote |

Mesmo padrão da série da cidade: um render, dois finais (Instagram e YouTube).
