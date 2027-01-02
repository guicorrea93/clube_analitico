"""BR29: classificação final que muda entre dois commits (posição, clube, J V E D GP GC P, situação), por edição. Uso: classif_parte.py A B"""
import sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR29")
from comum import *
A, B = sys.argv[1], sys.argv[2]
K = ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "ajuste_pontos", "situacao")
for s in LIGAS:
    a, b = defaultdict(dict), defaultdict(dict)
    for r in show(A, s, "classificacao_final.csv"): a[r["temporada"]][r["clube"]] = r
    for r in show(B, s, "classificacao_final.csv"): b[r["temporada"]][r["clube"]] = r
    for t in sorted(set(a) | set(b)):
        x, y = a.get(t, {}), b.get(t, {})
        d = []
        for c in sorted(set(x) | set(y), key=lambda c: int((y.get(c) or x.get(c))["posicao"] or 99)):
            p, q = x.get(c), y.get(c)
            if not p or not q: d.append(f"{c} {'saiu' if p else 'entrou'}"); continue
            m = [k for k in ("posicao",) + K if p[k] != q[k]]
            if m: d.append(f"{c} " + " ".join(f"{k[:4]} {p[k]}->{q[k]}" for k in m))
        if d: print(s, t, "|", "; ".join(d))
