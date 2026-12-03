"""Datas suspeitas no pacote: jogo cuja data se afasta mais de 25 dias da mediana dos 8 vizinhos na ordem da página da RSSSF
(fonte_id rsssf:<pag>:<linha>). Uso: python -I revisao/CCB/datas_fora.py slug [-v]"""
import csv, sys, re, statistics
from datetime import date
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]; v = "-v" in sys.argv
P = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")))
def d(s):
    try: return date.fromisoformat(s).toordinal()
    except Exception: return None
por = {}
for p in P: por.setdefault(p["temporada"], []).append(p)
casos = []
for t, js in por.items():
    def chave(p):
        m = re.search(r"rsssf:([^: ]+):(\d+)", p["fonte_id"])
        return (m.group(1), int(m.group(2))) if m else ("~", 0)
    js = [p for p in sorted(js, key=chave) if d(p["data"])]
    for i, p in enumerate(js):
        viz = [d(q["data"]) for q in js[max(0, i-4):i] + js[i+1:i+5]]
        if len(viz) < 3: continue
        m = statistics.median(viz); x = d(p["data"])
        if abs(x - m) > 25:
            casos.append((t, p["fase"], p["data"], p["mandante"], p["gols_mandante"], p["gols_visitante"], p["visitante"],
                          "ESPN" if "espn:" in p["fonte_id"] else "RSSSF", f"{int(x-m):+d} dias", p["fonte_id"]))
print(slug, "casos:", len(casos), "| da ESPN:", sum(c[7] == "ESPN" for c in casos))
print("  ", Counter(c[0] for c in casos).most_common(50))
if v:
    for c in casos: print(*c, sep=" | ")
