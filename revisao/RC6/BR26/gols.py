"""BR26: gols.csv por edição (linhas e autores com U+FFFD), f0a64d701 e site x 8e11eb4a8; jogos cujo nº de gols gravados
passou do placar."""
import sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR26")
from comum import *
for slug in LIGAS:
    for nome, base in (("f0", F0), ("site", SITE[slug])):
        if nome == "site" and base == F0: continue
        ed = lambda rows: Counter(r["partida_id"][:4] for r in rows)
        a, b = ed(show(base, slug, "gols.csv")), ed(show(ATUAL, slug, "gols.csv"))
        dif = {t: (a[t], b[t]) for t in sorted(set(a) | set(b)) if a[t] != b[t]}
        if dif: print(f"{slug} x {nome} ({base}): " + "; ".join(f"{t} {x}->{y}" for t, (x, y) in dif.items()))
    q = Counter(r["partida_id"][:4] for r in show(ATUAL, slug, "gols.csv") if "�" in r["jogador"])
    if q: print(f"  {slug} U+FFFD: {dict(q)}")
    # gols gravados > placar
    p = {r["id"]: r for r in show(ATUAL, slug, "partidas.csv")}
    n = Counter(); 
    for r in show(ATUAL, slug, "gols.csv"): n[(r["partida_id"], r["clube"])] += 1
    ex = []
    for (pid, cl), k in n.items():
        x = p.get(pid)
        if not x: ex.append((pid, cl, "jogo inexistente")); continue
        gm = x["gols_mandante"] or "0"; gv = x["gols_visitante"] or "0"
        lim = int(gm) if cl == x["mandante"] else int(gv) if cl == x["visitante"] else -1
        if lim < 0 or k > lim: ex.append((pid, cl, k, x["mandante"], gm, gv, x["visitante"]))
    if ex: print(f"  {slug} gols > placar ou clube fora do jogo: {len(ex)} {ex[:4]}")
