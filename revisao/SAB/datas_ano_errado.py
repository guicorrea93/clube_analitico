"""Revisão SAB: conta, por edição do pacote, os jogos com data depois do fim possível da temporada (ano errado).
Fim possível: temporada de um ano -> 28/fev do ano seguinte; temporada "aaaa/bb" -> 31/ago de ano_fim.
Uso: python -I revisao/SAB/datas_ano_errado.py <slug> (lê data/coleta/<slug>/pacote/)"""
import csv, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]
ed = {r["temporada"]: r for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/edicoes.csv", encoding="utf-8"))}
c = collections.Counter(); ex = {}
for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")):
    e = ed[r["temporada"]]; a0, a1 = int(e["ano_inicio"]), int(e["ano_fim"] or e["ano_inicio"])
    fim = f"{a1+1}-02-28" if a0 == a1 else f"{a1}-08-31"
    if r["data"] and (r["data"] > fim or r["data"] < f"{a0}-01-01"):
        c[r["temporada"]] += 1
        ex.setdefault(r["temporada"], f'{r["data"]} {r["mandante"]} {r["gols_mandante"]}-{r["gols_visitante"]} {r["visitante"]} ({r["fonte_id"]})')
for t, n in c.items():
    print(f"{t}: {n} jogos; ex.: {ex[t]}")
print("total:", sum(c.values()))
