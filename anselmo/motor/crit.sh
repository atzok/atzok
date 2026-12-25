# folha crítica (obrigatória antes do render): um quadro por plano. crit.sh <ep> <saida> [fração do plano: .1 começo, .62 meio, .92 fim]
cd "$(dirname "$0")/.."; P=episodios/$1; q=$(python3 -c "
import json;t=json.load(open('$P/tempos.json'));c=t['cortes']+[t['total']]
print(*[round(a+(b-a)*${3:-.62},2) for a,b in zip(c,c[1:])])"); bash motor/folhap.sh $1 $2 $q 2>&1 | head -4
