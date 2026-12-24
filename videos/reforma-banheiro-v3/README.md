# Reforma do banheiro, versão 3 (limpa)

Só as duas fotos reais, com câmera lenta, profundidade leve, luz e passagem do antes para o depois.
Sem recortes, olhinhos ou desenhos. Fotos, modelo de profundidade e mídia ficam fora do git.

1. `prep.py`: precisa de `../v2/a.jpg`, `../v2/d.jpg` e `depth.onnx` (Depth Anything V2 Small).
2. `r.py t 1.5 21.3`: quadros de teste. `r.py f 0 1`: todos os quadros em `fr/` (criar a pasta antes). Precisa de `anton.ttf`.
3. `mix.py`: áudio, com `voz.wav` e `../sfx`. `capa.cjs`: capa. A lista `C` em `r.py` define cada corte.
