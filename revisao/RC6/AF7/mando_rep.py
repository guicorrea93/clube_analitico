"""Pares com o mesmo mandante 2+ vezes numa fase de liga (ida e volta), pacote atual x de 16/12."""
import sys
from collections import defaultdict
from pk import pac, OLD
S = sys.argv[1]
def rep(c):
    d = defaultdict(list)
    for r in pac(S, "partidas", c):
        d[(r["temporada"], r["fase"], r["grupo"], r["mandante"], r["visitante"])].append(r)
    return {k: v for k, v in d.items() if len(v) > 1}
a, b = rep(None), rep(OLD[S])
print("atual", len(a), "antes", len(b))
for k in sorted(set(a) - set(b)):
    print("NOVO", k, [(r["data"], r["rodada"], r["gols_mandante"] + "-" + r["gols_visitante"], r["observacao"][:80]) for r in a[k]])
for k in sorted(set(b) - set(a)):
    print("SAIU", k)
