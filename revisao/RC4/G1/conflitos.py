"""RC4/G1: clube com 2+ jogos no mesmo dia (TL-002, TL-003, RC-001), Séries A e B."""
from collections import Counter
from comum import *
con = banco()
import sys
for s in (sys.argv[1:] or ["bra-serie-a", "bra-serie-b"]):
    out = []
    for (t,) in con.execute("SELECT e.temporada FROM edicao e JOIN competicao c USING(competicao_id) WHERE c.slug=? ORDER BY 1", (s,)):
        n = Counter(); jogos = Counter()
        rows = jogos_banco(con, s, t)
        for r in rows:
            if r[1]: n[(r[1], r[2])] += 1; n[(r[1], r[3])] += 1
        ruins = {k for k, v in n.items() if v > 1}
        nj = sum(1 for r in rows if r[1] and ((r[1], r[2]) in ruins or (r[1], r[3]) in ruins))
        if nj: out.append(f"{t}:{nj}")
    print(s, "jogos em conflito por ano:", ", ".join(out))
