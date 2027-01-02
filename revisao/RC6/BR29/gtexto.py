"""BR29: RC5-509 e RC5-508. Todo jogo cujo gols_texto ou observacao mudou do 8e11eb4a8 ao 596e7d9d7 (pelo mesmo id e mesmos clubes),
com o antes e o depois, e o nº de gols do jogo no gols.csv (antes -> depois). Saída: gtexto.txt"""
import sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR29")
from comum import *
def ng(c, s):
    k = Counter(); n = {}
    rows = show(c, s, "gols.csv")
    for g in rows: k[g["partida_id"]] += 1
    return k, rows
tot = Counter()
for s in LIGAS:
    a = {p["id"]: p for p in show(PREV, s, "partidas.csv")}; b = {p["id"]: p for p in show(ATUAL, s, "partidas.csv")}
    ka, ra = ng(PREV, s); kb, rb = ng(ATUAL, s)
    hdr = False
    for i in sorted(set(a) & set(b)):
        x, y = a[i], b[i]
        if (x["mandante"], x["visitante"]) != (y["mandante"], y["visitante"]): continue
        if x["gols_texto"] != y["gols_texto"] or x["observacao"] != y["observacao"] or ka[i] != kb[i]:
            tot[s] += 1
            print(f"{s} {i} {y['data']} {y['mandante']} {y['gols_mandante']}-{y['gols_visitante']} {y['visitante']} | gols {ka[i]}->{kb[i]}")
            if x["gols_texto"] != y["gols_texto"]: print(f"    GT antes: {x['gols_texto'][:300]}\n    GT agora: {y['gols_texto'][:300]}")
            if x["observacao"] != y["observacao"]: print(f"    OB antes: {x['observacao'][:300]}\n    OB agora: {y['observacao'][:300]}")
    # gols de partidas que não existem / por clube
    ga = Counter((g["partida_id"], g.get("clube", "")) for g in ra); gb = Counter((g["partida_id"], g.get("clube", "")) for g in rb)
    for k in sorted(set(ga) | set(gb)):
        if ga[k] != gb[k] and k[0] in a and k[0] in b and a[k[0]]["gols_texto"] == b[k[0]]["gols_texto"]:
            print(f"{s} {k[0]} GOLS-POR-CLUBE {k[1]} {ga[k]}->{gb[k]} (gols_texto igual)")
print("TOTAL", dict(tot), sum(tot.values()))
