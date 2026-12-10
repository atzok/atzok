#!/usr/bin/env bash
# Delega geração de texto: Gemini primeiro (se houver chave), depois IAs gratuitas via OmniRoute.
# Uso: tools/ia.sh "prompt" | echo "prompt" | tools/ia.sh -
# IA_MODEL=gratis-rapido tools/ia.sh "..."  (pula o Gemini e usa esse modelo)
set -uo pipefail
PROMPT="${1:--}"; [ "$PROMPT" = "-" ] && PROMPT="$(cat)"
gemini() {
  local auth=(); [ -n "${GEMINI_API_KEY:-}" ] && auth=(-H @<(printf 'x-goog-api-key: %s\n' "$GEMINI_API_KEY"))
  python3 -c 'import json,sys;print(json.dumps({"contents":[{"parts":[{"text":sys.argv[1]}]}],"generationConfig":{"temperature":0.9}}))' "$PROMPT" |
    curl -s -m 120 "https://generativelanguage.googleapis.com/v1beta/models/${GEMINI_MODEL:-gemini-2.5-flash}:generateContent" "${auth[@]}" -H 'Content-Type: application/json' -d @- |
    python3 -c 'import json,sys;d=json.load(sys.stdin);t=d["candidates"][0]["content"]["parts"][0]["text"];assert t;print(t)' 2>/dev/null
}
omni() {
  local key; key="$(cat ~/.omniroute/client-api-key)"
  python3 -c 'import json,sys;print(json.dumps({"model":sys.argv[1],"messages":[{"role":"user","content":sys.argv[2]}]}))' "$1" "$PROMPT" |
    curl -s -m 180 localhost:20128/v1/chat/completions -H @<(printf 'Authorization: Bearer %s\n' "$key") -H 'Content-Type: application/json' -d @- |
    python3 -c 'import json,sys;t=json.load(sys.stdin)["choices"][0]["message"]["content"];assert t;print(t)' 2>/dev/null
}
if [ -z "${IA_MODEL:-}" ] && OUT=$(gemini) && [ -n "$OUT" ]; then echo "$OUT"; exit 0; fi
for M in "${IA_MODEL:-gratis-chat}" gratis-rapido; do OUT=$(omni "$M") && [ -n "$OUT" ] && { echo "$OUT"; exit 0; }; done
echo "ERRO: nenhuma IA respondeu" >&2; exit 1
