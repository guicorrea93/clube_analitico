"""ita-1 (eras de 1898-1929): (a) o mesmo jogo (data, mandante, visitante, placar) em duas fases; (b) o mesmo par com o mesmo mando
2+ vezes na mesma fase/grupo (num turno e returno o mando inverte). Lê o pacote. Uso: python -I revisao/RC4/ita_pares.py"""
import csv, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding="utf-8")
r = [p for p in csv.DictReader(open("data/coleta/ita-1/pacote/partidas.csv", encoding="utf-8")) if p["temporada"] < "1929"]
a = defaultdict(list); b = defaultdict(list)
for p in r:
    if p["data"]: a[(p["temporada"], p["data"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"])].append(p["fase"])
    b[(p["temporada"], p["fase"], p["grupo"], p["mandante"], p["visitante"])].append(p)
dup = {k: v for k, v in a.items() if len(v) > 1}
print("(a) jogos repetidos em duas fases:", len(dup))
for k, v in dup.items(): print("   ", k[0], k[1], k[2], f"{k[4]}x{k[5]}", k[3], "|", " / ".join(v))
mm = Counter(k[0] for k, v in b.items() if len(v) > 1)
print("(b) pares com o mesmo mando 2+ vezes, por temporada:", dict(mm), "total", sum(mm.values()))
