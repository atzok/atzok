# earshot + real-sound (instalação)

Fonte: https://github.com/Leonxlnx/earshot (MIT, Leon Lin), commit 7a7f7c5, skills copiadas de `skills/`.

A ferramenta Python não fica no repositório. Numa sessão nova, reinstale:

    python3 -m venv ~/.venvs/earshot
    ~/.venvs/earshot/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu
    ~/.venvs/earshot/bin/pip install "earshot[listen,mcp] @ git+https://github.com/Leonxlnx/earshot@7a7f7c5"
    ~/.venvs/earshot/bin/earshot doctor --fetch   # baixa os modelos de escuta (~1,1 GB)

Para as skills, `{{PY}}` = `~/.venvs/earshot/bin/python`.
Regras do perfil continuam valendo: só a voz do Caio (earshot não gera voz), só áudio com licença conferida, créditos no CREDITOS-AUDIO.md.
