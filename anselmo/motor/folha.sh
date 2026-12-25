# 1ª folha de um episódio novo: grava tempos.json e chama as três folhas críticas. folha.sh <ep> <prefixo de saída>
cd "$(dirname "$0")/.."; T=$(mktemp -d); PREVIA=$T timeout 100 node motor/render.cjs $1 0.7 | grep -v " s$"; rm -rf $T; for f in ${3:-.62}; do bash motor/crit.sh $1 $2$f.jpg $f; done
