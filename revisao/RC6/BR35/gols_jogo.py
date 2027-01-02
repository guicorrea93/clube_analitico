"""BR35 (de BR29): A pode ser "site" (a base de cada liga). gols por JOGO (temporada, data, mandante, visitante; não pelo id) do 8e11eb4a8 ao 596e7d9d7: autores que saíram,
entraram ou trocaram de clube. Uso: gols_jogo.py [A B]. Saída: gols_jogo.txt"""
import sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR35")
from comum import *
A, B = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else (PREV, ATUAL)
def por_jogo(c, s):
    P = {p["id"]: p for p in show(c, s, "partidas.csv")}
    g = defaultdict(Counter)
    for r in show(c, s, "gols.csv"):
        p = P.get(r["partida_id"])
        if not p: g[("?", r["partida_id"])][(r["clube"], r["jogador"])] += 1; continue
        g[(p["temporada"], p["data"], p["mandante"], p["visitante"])][(r["clube"], r["jogador"])] += 1
    return g, {(p["temporada"], p["data"], p["mandante"], p["visitante"]): p for p in P.values()}
tot = Counter()
for s in LIGAS:
    ga, pa = por_jogo(SITE[s] if A == 'site' else A, s); gb, pb = por_jogo(B, s)
    for k in sorted(set(ga) | set(gb), key=str):
        x, y = ga.get(k, Counter()), gb.get(k, Counter())
        if x == y: continue
        if k not in pa: tot[(s, "jogo novo")] += sum(y.values()); continue
        sai, ent = x - y, y - x
        tipo = "PERDEU" if sai and not ent else "GANHOU" if ent and not sai else "TROCOU"
        tot[(s, tipo)] += 1
        print(f"{s} {tipo} {k[0]} {k[1]} {k[2]} x {k[3]} ({pb[k]['gols_mandante'] if k in pb else '?'}-{pb[k]['gols_visitante'] if k in pb else '?'}) "
              f"| saiu: {dict(sai)} | entrou: {dict(ent)}")
for k, v in sorted(tot.items()): print("TOTAL", k, v)
