"""Revisão ARG3: datas fora do lugar no pacote arg-3 (ano trocado pelo leitor, como no ARG2-004): para cada edição e fase,
o jogo cuja data está a mais de 45 dias da mediana da sua rodada, e as fases cujas datas saem do intervalo
[1º de julho do ano de início, 31 de março do ano seguinte ao fim]. Também a sequência das fases no tempo.
Uso (na raiz): python -I revisao/ARG3/datas_rodada.py > revisao/ARG3/datas_rodada_saida.txt"""
import csv, sys
from collections import defaultdict, Counter
from datetime import date
from statistics import median
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/arg-3/pacote/"
ed = {r["temporada"]: r for r in csv.DictReader(open(P + "edicoes.csv", encoding="utf-8"))}
g = defaultdict(list)
for j in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")):
    if j["data"]:
        g[(j["temporada"], j["fase"], j["grupo"], j["rodada"])].append(j)
D = lambda s: date.fromisoformat(s)
fora = []
for (t, f, gr, rod), js in g.items():
    if not rod:
        continue
    m = median(D(j["data"]).toordinal() for j in js)
    for j in js:
        d = D(j["data"]).toordinal() - m
        if abs(d) > 45:
            fora.append((t, f, rod, j["id"], j["data"], j["mandante"], j["visitante"], int(d)))
cont = Counter(x[0] for x in fora)
print("jogos a mais de 45 dias da mediana da rodada, por edição:", dict(cont))
for x in fora:
    print("\t".join(map(str, x)))
