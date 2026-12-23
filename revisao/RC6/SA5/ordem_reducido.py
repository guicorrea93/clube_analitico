"""RC6/SA5: ordem da classificação pela fase alcançada (ARG3-003): para cada edição, a fase mais alta de cada clube
(ordem do fases.csv) e se a classificação respeita essa ordem. Só leitura do pacote atual da arg-3."""
import csv, sys
from collections import defaultdict
P = "data/coleta/arg-3/pacote/"
eds = sys.argv[1:] or ["1999/00", "2000/01", "2001/02", "2022", "2024", "2004/05"]
fases = defaultdict(dict)
for r in csv.DictReader(open(P + "fases.csv", encoding="utf-8")):
    fases[r["temporada"]][r["fase"]] = int(r["ordem"])
alc = defaultdict(lambda: defaultdict(int))
nome = defaultdict(dict)
for r in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")):
    t = r["temporada"]
    if t not in eds:
        continue
    o = fases[t].get(r["fase"], 0)
    for c in (r["mandante"], r["visitante"]):
        if o > alc[t][c]:
            alc[t][c] = o
            nome[t][c] = r["fase"]
for t in eds:
    cl = [r for r in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8")) if r["temporada"] == t]
    print("=====", t)
    ant = 99
    for r in cl[:12]:
        o = alc[t].get(r["clube"], 0)
        flag = "  <== fora de ordem" if o > ant else ""
        print(f"  {r['posicao']:>2} {r['clube']:<38} {r['pontos']:>3}p  fase máx: {nome[t].get(r['clube'],'-')}{flag}")
        ant = min(ant, o) if o else ant
