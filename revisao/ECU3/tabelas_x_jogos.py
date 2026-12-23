"""Cada tabela publicada (tabelas_publicadas.csv) x a soma dos jogos do pacote entre os clubes dessa tabela (mesma
temporada e mesma fase, quando a fase da tabela existe nos jogos). Uso: python -I revisao/ECU3/tabelas_x_jogos.py <slug>"""
import csv, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding="utf-8")
s = sys.argv[1] if len(sys.argv) > 1 else "ecu-3"
P = f"data/coleta/{s}/pacote/"
tabs = defaultdict(list)
for r in csv.DictReader(open(P + "tabelas_publicadas.csv", encoding="utf-8")): tabs[(r["temporada"], r["fase"], r["grupo"], r["fonte"])].append(r)
jogos = defaultdict(list)
for j in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")): jogos[j["temporada"]].append(j)
ed = {r["temporada"]: r for r in csv.DictReader(open(P + "edicoes.csv", encoding="utf-8"))}
ntab = nok = 0
for (t, f, g, fo), rs in sorted(tabs.items()):
    cl = {r["clube"] for r in rs}; pv = int(ed[t]["pontos_vitoria"])
    fases = {j["fase"] for j in jogos[t]}
    js = [j for j in jogos[t] if j["mandante"] in cl and j["visitante"] in cl and j["gols_mandante"] != "" and (f not in fases or j["fase"] == f)]
    st = defaultdict(lambda: [0] * 6)
    for j in js:
        gm, gv = int(j["gols_mandante"]), int(j["gols_visitante"])
        for a, b, x, y in ((j["mandante"], j["visitante"], gm, gv), (j["visitante"], j["mandante"], gv, gm)):
            v = st[a]; v[0] += 1; v[4] += x; v[5] += y
            v[1 if x > y else 2 if x == y else 3] += 1
    ntab += 1; dif = []
    for r in rs:
        v = st[r["clube"]]; pub = [int(r[k] or 0) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra")]
        if pub != v: dif.append(f"{r['clube']}: tabela {pub} jogos {v}")
    if dif: print(f"{t} | {f} | {g} | {fo}\n   " + "\n   ".join(dif))
    else: nok += 1
print(f"tabelas: {ntab}, fecham com os jogos: {nok}", file=sys.stderr)
