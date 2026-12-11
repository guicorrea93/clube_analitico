# quantas linhas do CSV de datas revisadas estao no banco
import csv, sys, collections
from util import *
c = db()
slug, arq = sys.argv[1], sys.argv[2]
tot = collections.Counter(); ok = collections.Counter(); nao = collections.defaultdict(list)
for r in csv.DictReader(open(arq, encoding="utf-8")):
    a = r["ano"]; tot[a] += 1
    js = jogos(c, slug, a, r["mandante"], r["visitante"])
    js = [j for j in js if str(j[2]) == r["gols_mandante"] and str(j[3]) == r["gols_visitante"]] or js
    if any(j[0] == r["data"] for j in js): ok[a] += 1
    else: nao[a].append((r["mandante"], r["gols_mandante"]+"x"+r["gols_visitante"], r["visitante"], "csv", r["data"], "banco", [j[0] for j in js]))
for a in sorted(tot):
    print(a, "aplicadas", ok[a], "de", tot[a])
    for x in nao[a][:int(sys.argv[3]) if len(sys.argv)>3 else 6]: print("   ", x)
