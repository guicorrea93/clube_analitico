"""RC6/SA5: rodada com a data (mediana) mais de 150 dias fora da sequência das rodadas vizinhas (ano trocado),
e saltos de mais de 250 dias entre rodadas seguidas (para frente e depois para trás: bloco de rodadas no ano errado).
Só leitura do pacote atual. Uso: python -I revisao/RC6/SA5/rodada_fora.py arg-1 arg-2 arg-3"""
import csv, sys
from datetime import date
from statistics import median
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
for slug in sys.argv[1:] or ["arg-1", "arg-2", "arg-3"]:
    g = defaultdict(lambda: defaultdict(list))
    for p in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")):
        if p["data"] and p["rodada"].isdigit():
            g[(p["temporada"], p["fase"], p["grupo"])][int(p["rodada"])].append(date.fromisoformat(p["data"]).toordinal())
    print(f"== {slug}")
    for k, rs in sorted(g.items()):
        ordem = sorted(rs)
        med = {r: median(rs[r]) for r in ordem}
        for i, r in enumerate(ordem):
            viz = [med[ordem[j]] for j in (i - 1, i + 1) if 0 <= j < len(ordem)]
            if len(viz) == 2 and all(abs(med[r] - v) > 150 for v in viz) and abs(viz[0] - viz[1]) < 150:
                print(f"  {k[0]} | {k[1]} {k[2]} | rodada {r}: {date.fromordinal(int(med[r]))} ({len(rs[r])} jogos); "
                      f"vizinhas {date.fromordinal(int(viz[0]))} e {date.fromordinal(int(viz[1]))}")
        for a, b in zip(ordem, ordem[1:]):
            if med[a] - med[b] > 250:
                print(f"  {k[0]} | {k[1]} {k[2]} | SALTO PARA TRÁS: rodada {a} {date.fromordinal(int(med[a]))} -> rodada {b} {date.fromordinal(int(med[b]))}")
