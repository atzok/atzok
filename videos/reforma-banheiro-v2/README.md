# Reforma do banheiro, versão 2 (fotos reais)

As duas fotos (`a.jpg` antes, `d.jpg` depois) viram cenário e adesivos; nada é gerado por IA paga.
Fotos, modelos e mídia ficam fora do git. Os scripts esperam ficar dentro da pasta da versão 1
(`../node_modules`, `../sfx`).

1. Modelos em `m/`: `enc.onnx` e `dec.onnx` (SAM ViT-B), `lama.onnx` (LaMa).
2. `cal.py` calcula a câmera da foto (`cam.json`). `sam.py` recorta os objetos em `k/`.
3. `placas.py a`, `placas.py d` e `placas2.py` criam os cenários vazios em `p/`; `sprites.py` cria os adesivos.
   Faltam aqui `p/piso.jpg` e `p/marmore.jpg`: o piso é `osso` com o chão de `d0`; o mármore é
   `ret(a, 'L', .55, 1.25, 2.35, 3.1, 520)` invertido na vertical.
4. `b.sh T1 T2 ...` gera quadros de teste; `mix.py` faz o áudio; `tudo.sh` renderiza; `capa.cjs` faz a capa.
