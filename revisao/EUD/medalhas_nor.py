import sys, os, re; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from baixar import wiki
from wt import tabelas
from base import pacote
from titulos import igual
sys.stdout.reconfigure(encoding="utf-8")
w = wiki("no", "Eliteserien i fotball for menn")
tb = tabelas(w)[5]
ed, porj, porc = pacote("nor-1")
ed = [e for e in ed if "/" not in e["temporada"]]; porc = {t: v for t, v in porc.items() if "/" not in t}
c1 = Counter(e["campeao"] for e in ed); c2 = Counter(e["vice"] for e in ed)
c3 = Counter(x["clube"] for t in porc for x in porc[t] if x["posicao"] == "3")
vistos = set()
for r in tb[1:]:
    nome = r[0][1]; g, s, b = (int(r[k][1] or 0) for k in (1, 2, 3))
    cl = [k for k in set(c1) | set(c2) | set(c3) if igual(k, nome)]
    k = cl[0] if cl else None
    vistos.add(k)
    pg, ps, pb = c1.get(k, 0), c2.get(k, 0), c3.get(k, 0)
    marca = "" if (g, s, b) == (pg, ps, pb) else "  <== DIFERE"
    print(f"{nome:22s} -> {k}: no.wiki {g}/{s}/{b}  pacote {pg}/{ps}/{pb}{marca}")
for k in (set(c1) | set(c2) | set(c3)) - vistos:
    print("so no pacote:", k, c1.get(k, 0), c2.get(k, 0), c3.get(k, 0))
