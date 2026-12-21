# Aula 01 · Humanas Sem Sono

**Atenas inventou a democracia… mas só 10% podia votar**: História, 4:55, 1920×1080, com o Prof. Anacrônico.

## Como gerar

```bash
python3 tools/narra.py        # narração por bloco (ElevenLabs, voz Prof. Anacrônico) → assets/audio/narracao.mp3, words.json, tools/secoes.json
python3 tools/aula.py         # cenas, professor com boca sincronizada, legendas, cartelas e index.html; lista de efeitos em tools/sfx.json
node <hyperframes>/plugin-cli.mjs check
node <hyperframes>/plugin-cli.mjs render -w 4 -o renders/raw.mp4
python3 tools/finaliza.py renders/raw.mp4 renders/aula01_humanas_sem_sono.mp4   # efeitos + -14 LUFS
```

O texto da aula fica em `roteiro.json`. Os tempos das cenas vêm das palavras da narração. Se você mudar uma fala, rode os dois scripts de novo.

## Macetes da aula

- **SÓ CLICA PÉ:** Sólon, Clístenes, Péricles, na ordem.
- **Eclésia → igreja:** o lugar onde todo mundo se reúne.
- **Iso = igual:** isonomia e isegoria, como o triângulo isósceles.
- **ME, ME, ESQUECE:** mulheres, metecos e escravizados ficavam de fora.

## Créditos

- Música: "Sneaky Snitch", Kevin MacLeod (incompetech.com), CC BY 4.0.
- Imagens:
  - *Akropolis*, Leo von Klenze (1846), domínio público.
  - *Discurso fúnebre de Péricles*, gravura a partir de Philipp Foltz, Rijksmuseum, CC0.
- Efeitos sonoros: sintetizados com o ffmpeg (`tools/finaliza.py`).
