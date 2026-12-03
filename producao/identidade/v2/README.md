# Identidade v2 · IA além do básico (@ia.alemdobasico)

Muda só o nome. Mascote (Caio 8-bit), cores (papel `#F3EFE6`, tinta `#141414`, laranja `#EB4E12`) e tipos (Archivo Black, Inter, Space Mono, pixel 5×7) são os do pacote v1.
Detalhe novo: um cursor laranja em bloco no fim do nome (o prompt continua depois do básico). Sobre fundo laranja, o cursor fica tinta.

| Arquivo | Uso |
|---|---|
| `folha-resumo-v2.png` (1080×1350) | resumo da identidade v2 |
| `wordmark-tinta.png`, `wordmark-claro.png`, `wordmark-sobre-laranja.png` | nome + @, fundo transparente |
| `lockup-papel.png`, `lockup-preto.png`, `lockup-laranja.png` (1600×800) | mascote + nome |
| `perfil-laranja.png/.svg` (principal), `perfil-papel`, `perfil-preto` (1080×1080) | foto de perfil |
| `perfil-avaliacao.png` | por que a foto de perfil leva só o mascote |
| `assinatura-reel.png` (1080×1920) | card final do reel, dentro da zona segura |
| `fonts/` | fontes da marca (woff2) e licenças OFL |
| `fonte/*.html` | HTML-fonte de cada peça |

Decisão da foto de perfil: só o mascote. Em ~110 px (tamanho do perfil no app) o nome vira borrão; o nome fica no campo de nome e no @. Os arquivos de perfil são os do v1, sem mudança (não tinham nome escrito).

Gerar de novo: `python3 producao/identidade/v2/gerar_identidade.py`.
