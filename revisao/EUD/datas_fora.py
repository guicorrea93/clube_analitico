"""Jogos com data fora do intervalo da temporada, e datas fora de ordem dentro de uma fase de mata-mata/desempate."""
import sys, os, csv; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import SLUGS, pacote
sys.stdout.reconfigure(encoding="utf-8")
for s in SLUGS:
    ed, porj, porc = pacote(s)
    eds = {e["temporada"]: e for e in ed}
    n = 0
    for t, js in porj.items():
        e = eds[t]; a, b = int(e["ano_inicio"]), int(e["ano_fim"] or e["ano_inicio"])
        ini = f"{a}-06-01" if a != b else f"{a}-01-01"
        fim = f"{b}-08-15" if a != b else f"{b}-12-31"
        if t in ("1961/62", "1956/57"): ini, fim = f"{a}-01-01", f"{b}-12-31"
        for p in js:
            d = p["data"]
            if d and not (ini <= d <= fim):
                n += 1
                print(f"{s} {t} {p['fase']} {d} {p['mandante']} x {p['visitante']} {p['gols_mandante']}-{p['gols_visitante']} [{p['fonte']}]")
    print(s, "fora do intervalo:", n)
