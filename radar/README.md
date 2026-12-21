# Radar de clínicas

Encontra dentistas e clínicas de estética em volta de casa, mede a distância de cada uma e dá uma nota de potencial de cliente. O resultado vira um painel com radar de distância e lista filtrável.

## Peças
| Arquivo | O que faz |
|---|---|
| `config.json` | Endereço de casa (CEP e coordenadas), raio da coleta, buscas por nicho, nomes de redes e franquias |
| `coletar.js` | Busca no Google Maps em 5 pontos (casa + 4 em volta) e grava `dados/bruto.jsonl` |
| `processar.py` | Junta duplicados, calcula km de casa e potencial, grava `dados/clinicas.json` e `dados/clinicas.csv` |
| `enriquecer.js` | Abre a página de cada clínica e anota site, tipo de site, telefone e se o perfil do Google tem dono (`dados/detalhes.json`) |
| `painel/index.html` | O painel: radar, controle de raio, filtros e lista |

## Atualizar
```bash
node radar/coletar.js radar/dados/bruto.jsonl 10
python3 -I radar/processar.py
node radar/enriquecer.js 8 4.5
python3 -I radar/processar.py
cp radar/dados/clinicas.json radar/painel/clinicas.json
```
Apague `dados/bruto.jsonl` antes de uma coleta nova para não misturar datas. Depois de atualizar, publique o painel de novo.

## Mudar a casa ou os nichos
Edite `config.json`: troque `casa` (CEP, endereço, latitude e longitude) e as listas em `buscas`. Para trocar o raio máximo da coleta, mude `raioColetaKm`.

## Como o potencial é calculado (0 a 100)
- Nota no Google: 4,8 a 4,9 vale mais que 5,0, que costuma ter poucas avaliações (até 30)
- Distância de casa: quanto mais perto, mais pontos (até 25)
- Lacuna digital: sem site (25), só rede social (18), página simples (12), perfil do Google sem dono (+8)
- Independente, não é rede ou franquia (12)

## Limites
- A distância é em linha reta, não o trajeto de carro.
- A coleta usa a visualização pública do Google Maps, que não mostra o número de avaliações.
- Notas, telefones e sites mudam: confira no Maps antes de abordar.
