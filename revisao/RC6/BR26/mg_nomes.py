"""mg-1: as mudanças de partida_id contra 6121ddd97 são só os nomes trocados (BRAMG1-009)?"""
import sys, collections
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR26")
from comum import *
slug = sys.argv[1] if len(sys.argv) > 1 else "bra-mg-1"
a = {p["id"]: p for p in show(SITE[slug], slug, "partidas.csv")}; b = {p["id"]: p for p in show(ATUAL, slug, "partidas.csv")}
troca = collections.Counter(); outros = []
for i in a:
    if i not in b: continue
    x, y = a[i], b[i]
    if x["data"] != y["data"]: outros.append((i, "data", x["data"], y["data"])); continue
    for l in ("mandante", "visitante"):
        if x[l] != y[l]: troca[(x[l], y[l])] += 1
print(troca)
print(outros)
