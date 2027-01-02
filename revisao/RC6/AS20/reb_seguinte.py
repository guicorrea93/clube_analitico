# -*- coding: utf-8 -*-
"""RC6/AS20: rebaixados (alvo) que jogam a edição seguinte, e não rebaixados que somem (últimos colocados). Só leitura."""
import sys
from collections import defaultdict
from pk import P
for slug in sys.argv[1:]:
    cl = P(slug, "a", "classificacao_final"); ed = P(slug, "a", "edicoes")
    ts = [e["temporada"] for e in ed]
    por = defaultdict(set)
    for r in cl: por[r["temporada"]].add(r["clube"])
    print("==", slug)
    for r in cl:
        if "rebaix" in r["situacao"]:
            i = ts.index(r["temporada"])
            if i + 1 < len(ts) and r["clube"] in por[ts[i + 1]]:
                print("  rebaixado e joga a seguinte:", r["temporada"], r["clube"], "|", r["observacao"][:160])
