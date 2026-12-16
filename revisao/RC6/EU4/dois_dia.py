# RC6 / EU4: clube com 2 jogos no mesmo dia, 773deb0b x atual (os casos novos).
# Uso: python -I revisao/RC6/EU4/dois_dia.py slug...
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, io, subprocess, collections


def casos(rows):
    d = collections.defaultdict(list)
    for p in rows:
        if p["data"]:
            d[(p["data"], p["mandante"])].append(f"{p['mandante']} x {p['visitante']}")
            d[(p["data"], p["visitante"])].append(f"{p['mandante']} x {p['visitante']}")
    return {k: tuple(sorted(v)) for k, v in d.items() if len(v) > 1}


for slug in sys.argv[1:]:
    t = subprocess.run(["git", "show", f"773deb0b:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True).stdout.decode()
    o = casos(csv.DictReader(io.StringIO(t)))
    n = casos(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")))
    print(f"## {slug}: {len(o)} -> {len(n)}")
    for k in sorted(set(n) - set(o)):
        print("   novo:", k, n[k])
    for k in sorted(set(o) - set(n)):
        print("   saiu:", k, o[k])
