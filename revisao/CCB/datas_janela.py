"""Jogos com data fora da janela da edição: fora de [ano_inicio, ano_fim] ou a mais de 130 dias da mediana da edição.
Uso: python -I revisao/CCB/datas_janela.py slug"""
import csv, sys, statistics
from datetime import date
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]
E = {e["temporada"]: e for e in csv.DictReader(open(f"data/coleta/{slug}/pacote/edicoes.csv", encoding="utf-8"))}
P = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")))
def o(s):
    try: return date.fromisoformat(s).toordinal()
    except Exception: return None
por = {}
for p in P: por.setdefault(p["temporada"], []).append(p)
n = 0
for t, js in por.items():
    ds = [o(p["data"]) for p in js if o(p["data"])]
    if not ds: continue
    med = statistics.median(ds); e = E[t]
    a, b = int(e["ano_inicio"]), int(e["ano_fim"] or e["ano_inicio"])
    for p in js:
        x = o(p["data"])
        if not x: continue
        y = date.fromordinal(x).year
        curto = ("Apertura" in t or "Clausura" in t or "Reordenamiento" in t)
        if y < a or y > b or (curto and abs(x - med) > 130):
            n += 1
            print(t, "|", p["fase"], "|", p["data"], "|", p["mandante"], p["gols_mandante"], "x", p["gols_visitante"], p["visitante"], "|", "ESPN" if "espn:" in p["fonte_id"] else "RSSSF", "|", p["fonte_id"], f"| mediana {date.fromordinal(int(med))}")
print(slug, "total", n)
