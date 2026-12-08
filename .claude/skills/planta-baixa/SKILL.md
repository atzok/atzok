---
name: planta-baixa
description: Ler, analisar e desenhar plantas baixas residenciais. Use quando o Caio mandar foto, PDF ou medidas de um cômodo/imóvel, quiser ver o layout atual ou propor um novo (antes e depois), testar posições de móveis, calcular áreas, checar circulação ou gerar uma planta simples em SVG com cotas. Funciona junto com reforma-casa e design-interiores.
---

# Planta baixa

## Ler uma planta existente
1. Identifique escala (cota conhecida, régua, ou peça padrão: porta = 80 cm, cama casal = 138×188 cm). Se não der para ter certeza, diga e peça uma medida real.
2. Liste cômodos com medidas e área (m²), portas, janelas, pontos fixos (prumadas de água e esgoto, ralos, shafts, quadro elétrico, gás, pilares).
3. Aponte problemas: circulação apertada, cômodo sem ventilação, porta que bate em móvel, área morta, cozinha sem bancada suficiente, falta de armazenamento.
4. Marque o que é caro ou arriscado mudar: paredes possivelmente estruturais, pontos hidráulicos e de esgoto (mudar de lugar exige caimento), gás.

## Coletar medidas (quando não houver planta)
Peça ao Caio, com trena: comprimento e largura de cada cômodo, pé-direito, posição e largura de portas e janelas (distância até um canto), altura do peitoril, posição de tomadas, interruptores, pontos de água e ralos. Um desenho à mão fotografado já ajuda.

## Desenhar (SVG)
- Escala fixa: 1 cm real = 1 unidade no viewBox (ex.: cômodo de 4,20 × 3,10 m → viewBox 0 0 420 310, com margem para cotas).
- Paredes: externas 15 cm, internas 10 cm, preenchidas em cinza escuro. Portas com arco de abertura; janelas em linha dupla fina.
- Móveis em contorno com nome e medida real (sofá 210×90, cama 158×198, mesa 160×90 etc.).
- Cotas externas em cm, área de cada cômodo no centro (m², 2 casas decimais).
- Sempre entregue **antes** e **depois** lado a lado ou em abas, com legenda do que mudou.
- Publique como artifact HTML com o SVG embutido (tema claro e escuro), ou salve o .svg quando pedirem o arquivo.
- Inclua um aviso discreto: "Estudo de layout, não é projeto executivo."

## Testar layouts
Para cada proposta, cheque e informe: circulação mínima (80 cm passagem principal, 60 cm secundária), abertura de portas e gavetas sem conflito, distâncias de conforto (ver skill design-interiores), luz natural sobre a área de uso, ponto elétrico perto de onde o móvel vai. Dê 2 ou 3 variações quando houver dúvida e compare em tabela (prós, contras, custo de obra).

## Áreas e quantidades
Calcule área de piso (com 10% de perda para porcelanato reto, 15% para diagonal/espinha), área de parede a pintar (descontando vãos maiores que 2 m²), metros lineares de rodapé. Mostre a conta.

## Limites
Nada de cálculo estrutural, dimensionamento elétrico/hidráulico ou laudo. Quando a mudança envolver parede, prumada, gás ou fachada, diga que precisa de profissional com ART/RRT e, em apartamento, de aprovação do condomínio (NBR 16.280).
