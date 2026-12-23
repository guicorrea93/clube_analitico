"""RC6/SA6: chi-1 1985 (CH-007): classificação calculada dos jogos do pacote x a classificacao_final do pacote.
Uso: PYTHONIOENCODING=utf-8 python -I revisao/RC6/SA6/chi1_1985.py"""
import csv
from collections import defaultdict
t = defaultdict(lambda: [0] * 6)
for r in csv.DictReader(open("data/coleta/chi-1/pacote/partidas.csv", encoding="utf-8")):
    if r["temporada"] != "1985" or r["fase"] != "Fase única":
        continue
    a, b = int(r["gols_mandante"]), int(r["gols_visitante"])
    for c, gp, gc in ((r["mandante"], a, b), (r["visitante"], b, a)):
        x = t[c]; x[0] += 1; x[4] += gp; x[5] += gc
        x[1 if gp > gc else 2 if gp == gc else 3] += 1
cl = {r["clube"]: r for r in csv.DictReader(open("data/coleta/chi-1/pacote/classificacao_final.csv", encoding="utf-8"))
      if r["temporada"] == "1985"}
for c, x in sorted(t.items(), key=lambda kv: -(2 * kv[1][1] + kv[1][2])):
    p = cl.get(c, {})
    print(f"{c}: jogos {x[0]} {x[1]}-{x[2]}-{x[3]} {x[4]}:{x[5]} {2*x[1]+x[2]}p | pacote {p.get('posicao')}º "
          f"{p.get('vitorias')}-{p.get('empates')}-{p.get('derrotas')} {p.get('gols_pro')}:{p.get('gols_contra')} {p.get('pontos')}p {p.get('situacao')}")
