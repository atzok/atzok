#!/usr/bin/env bash
# Delega geração de texto pesado (roteiros, títulos, análises) a IAs gratuitas via OmniRoute.
# Uso: tools/ia.sh "prompt"            (modelo padrão: gratis-chat)
#      echo "prompt" | tools/ia.sh -    (lê do stdin)
#      IA_MODEL=gratis-rapido tools/ia.sh "prompt"
set -euo pipefail
MODEL="${IA_MODEL:-gratis-chat}"
PROMPT="${1:--}"; [ "$PROMPT" = "-" ] && PROMPT="$(cat)"
KEY="$(cat ~/.omniroute/client-api-key)"
for M in "$MODEL" gratis-rapido; do
  OUT=$(python3 -c 'import json,sys;print(json.dumps({"model":sys.argv[1],"messages":[{"role":"user","content":sys.argv[2]}]}))' "$M" "$PROMPT" |
    curl -s -m 180 localhost:20128/v1/chat/completions -H "Authorization: Bearer $KEY" -H 'Content-Type: application/json' -d @- |
    python3 -c 'import json,sys;d=json.load(sys.stdin);print(d["choices"][0]["message"]["content"])' 2>/dev/null) && [ -n "$OUT" ] && { echo "$OUT"; exit 0; }
done
echo "ERRO: nenhum modelo gratuito respondeu" >&2; exit 1
