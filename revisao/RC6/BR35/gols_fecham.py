"""BR35: jogos com gols no gols.csv cuja soma por clube não bate com o placar (mais gols que o placar, ou clube de fora),
no ATUAL e na base do site; lista os novos (casando por temporada, data, clubes)."""
import sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR35")
from comum import *
def ruins(c, s):
    P = {p["id"]: p for p in show(c, s, "partidas.csv")}; G = Counter(); n = Counter()
    for g in show(c, s, "gols.csv"): G[(g["partida_id"], g["clube"])] += 1; n[g["partida_id"]] += 1
    out = {}
    for i in n:
        p = P.get(i)
        if not p: out[("?", i)] = "gol sem jogo"; continue
        gm, gv = int(p["gols_mandante"] or 0), int(p["gols_visitante"] or 0)
        a, b = G[(i, p["mandante"])], G[(i, p["visitante"])]
        if a > gm or b > gv or a + b < n[i]:
            out[(p["temporada"], p["data"], p["mandante"], p["visitante"])] = f"{i} {p['mandante']} {gm}-{gv} {p['visitante']} gols.csv {a}-{b} (+{n[i]-a-b} de fora)"
    return out
tot = Counter()
for s in LIGAS:
    a, b = ruins(SITE[s], s), ruins(ATUAL, s)
    tot[(s, "site")] = len(a); tot[(s, "atual")] = len(b)
    for k in sorted(set(b) - set(a), key=str): print(s, "NOVO", b[k])
    for k in sorted(set(a) - set(b), key=str): print(s, "saiu", a[k])
for k, v in sorted(tot.items()):
    if v: print("TOTAL", k, v)
