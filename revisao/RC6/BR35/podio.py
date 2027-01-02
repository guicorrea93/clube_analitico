"""BR32: campeão, vice, 3º (posicao 3) e rebaixados por edição: dfaa0825b x site e x 596e7d9d7; nº de jogos e gols por edição."""
import sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR35")
from comum import *
REN = {"Atl. Três Corações": "Atlético Três Corações", "Nacional Atl. Muriaé": "Nacional de Muriaé", "13 De Maio": "13 de Maio"}
R = lambda n: REN.get(n, n)
def resumo(c, s):
    e = {r["temporada"]: (R(r["campeao"]), R(r["vice"])) for r in show(c, s, "edicoes.csv")}
    t3 = {}; reb = defaultdict(set)
    for r in show(c, s, "classificacao_final.csv"):
        if r["posicao"] == "3": t3[r["temporada"]] = R(r["clube"])
        if "rebaix" in r["situacao"]: reb[r["temporada"]].add(R(r["clube"]))
    j = Counter(r["temporada"] for r in show(c, s, "partidas.csv"))
    return e, t3, reb, j
for modo in ("site", "prev"):
    n3 = 0
    print(f"#### contra {modo}")
    for s in LIGAS:
        b = SITE[s] if modo == "site" else PREV
        e0, t0, r0, j0 = resumo(b, s); e1, t1, r1, j1 = resumo(ATUAL, s)
        for t in sorted(set(e0) | set(e1)):
            if e0.get(t) != e1.get(t): print(s, t, "CAMPEAO/VICE", e0.get(t), "->", e1.get(t))
        for t in sorted(set(t0) | set(t1)):
            if t0.get(t) != t1.get(t): print(s, t, "3o", t0.get(t), "->", t1.get(t)); n3 += 1
        for t in sorted(set(r0) | set(r1)):
            if r0.get(t, set()) != r1.get(t, set()): print(s, t, "REBAIX", sorted(r0.get(t, set())), "->", sorted(r1.get(t, set())))
        dj = {t: (j0[t], j1[t]) for t in set(j0) | set(j1) if j0[t] != j1[t]}
        if dj: print(s, "JOGOS", dict(sorted(dj.items())))
    print(f"## {modo}: 3os diferentes = {n3}")
