"""RC5/SA2: por edição de copa, maior nº de jogos na mesma data e datas repetidas entre fases diferentes (herança). Uso: python revisao/RC5/SA2/datas_herdadas.py slug anos..."""
import csv, collections, sys
s = sys.argv[1]; anos = sys.argv[2:]
ps = list(csv.DictReader(open(f"data/coleta/{s}/pacote/partidas.csv", encoding="utf-8")))
for t in anos:
    q = [p for p in ps if p["temporada"] == t]
    fz = collections.defaultdict(set); n = collections.Counter()
    for p in q:
        if p["data"]:
            fz[p["data"]].add(p["fase"]); n[p["data"]] += 1
    multi = {d: (n[d], sorted(f)) for d, f in fz.items() if len(f) > 1}
    print(t, "jogos", len(q), "sem data", sum(1 for p in q if not p["data"]), "maior dia", n.most_common(1), "datas em >1 fase:", multi)
