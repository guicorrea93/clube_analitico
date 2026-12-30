"""BR26: campeão, vice (edicoes.csv e classificacao_final), nº de jogos e de gols por edição: 8e11eb4a8 x site e x f0a64d701."""
import sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR26")
from comum import *
REN = {"Atl. Três Corações": "Atlético Três Corações", "Nacional Atl. Muriaé": "Nacional de Muriaé", "13 De Maio": "13 de Maio"}
R = lambda n: REN.get(n, n)
def resumo(c, s):
    e = {r["temporada"]: (R(r["campeao"]), R(r["vice"]), R(r.get("co_campeao", ""))) for r in show(c, s, "edicoes.csv")}
    cf = {}
    for r in show(c, s, "classificacao_final.csv"):
        if r["situacao"] in ("campeao", "vice"): cf[(r["temporada"], r["situacao"], R(r["clube"]))] = 1
    j = Counter(r["temporada"] for r in show(c, s, "partidas.csv"))
    g = Counter()
    for r in show(c, s, "partidas.csv"):
        g[r["temporada"]] += int(r["gols_mandante"] or 0) + int(r["gols_visitante"] or 0)
    return e, set(cf), j, g
for modo in ("site", "f0"):
    print(f"#### contra {modo}")
    for s in LIGAS:
        b = SITE[s] if modo == "site" else F0
        e0, c0, j0, g0 = resumo(b, s); e1, c1, j1, g1 = resumo(ATUAL, s)
        for t in sorted(set(e0) | set(e1)):
            if e0.get(t) != e1.get(t): print(s, t, "EDIÇÃO", e0.get(t), "->", e1.get(t))
        for x in sorted(c0 ^ c1): print(s, "CLASSIF", x, "só no", b if x in c0 else ATUAL)
        dj = {t: (j0[t], j1[t]) for t in set(j0) | set(j1) if j0[t] != j1[t]}
        dg = {t: (g0[t], g1[t]) for t in set(g0) | set(g1) if g0[t] != g1[t]}
        if dj or dg: print(s, "jogos", dict(sorted(dj.items())), "gols", dict(sorted(dg.items())))
