# Lista clube com 2 jogos no mesmo dia no pacote atual. Uso: python revisao/RC6/BR6/dois_jogos.py <uf> [ano]
import csv, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
uf = sys.argv[1]; ano = sys.argv[2] if len(sys.argv) > 2 else None
d = collections.defaultdict(list)
for p in csv.DictReader(open(f"data/coleta/bra-{uf}-1/pacote/partidas.csv", encoding="utf-8")):
    if p["data"] and (ano is None or p["temporada"] == ano):
        d[(p["data"], p["mandante"])].append(p); d[(p["data"], p["visitante"])].append(p)
for (dt, c), ps in sorted(d.items()):
    if len(ps) > 1:
        print(dt, c, " ; ".join(f'{p["fase"]} {p["mandante"]} {p["gols_mandante"]}-{p["gols_visitante"]}{p["resultado_especial"]} {p["visitante"]} [{p["fonte"]}]' for p in ps))
