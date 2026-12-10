"""RC5/SA1: clube que joga a 1ª e a 2ª divisão no mesmo período (pacotes, sem o banco). Versão de revisao/SAB/duas_divisoes.py."""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
for pais in sys.argv[1:]:
    per = defaultdict(list)
    for div in ("1", "2"):
        slug = f"{pais}-{div}"
        for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")):
            if not r["data"]:
                continue
            for c in (r["mandante"], r["visitante"]):
                per[(c, slug, r["temporada"])].append(r["data"])
    porclube = defaultdict(list)
    for (c, slug, t), ds in per.items():
        porclube[c].append((slug, t, min(ds), max(ds), len(ds)))
    n = 0
    for c, l in porclube.items():
        for a in [x for x in l if x[0].endswith("-1")]:
            for b in [x for x in l if x[0].endswith("-2")]:
                if a[2] <= b[3] and b[2] <= a[3]:
                    n += 1
                    print(f"  {c}: {a[0]} {a[1]} {a[2]}..{a[3]} ({a[4]} j) x {b[0]} {b[1]} {b[2]}..{b[3]} ({b[4]} j)")
    print(f"== {pais}: {n} cruzamentos")
