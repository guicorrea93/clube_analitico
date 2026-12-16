"""RC6/SA3: datas herdadas: mesma data com jogos de 2+ rodadas (rodadas numéricas que diferem em 2+) ou de 2+ fases,
atual x 773deb0b. Uso: python -I revisao/RC6/SA3/herdadas.py -> herdadas.txt"""
import csv, io, os, subprocess, sys
from collections import defaultdict
RAIZ = os.getcwd(); REF = "773deb0b"
COMPS = ["arg-1", "uru-1", "par-1", "chi-1", "col-1", "per-1", "ecu-1"]
def ler(s, ref):
    if ref:
        r = subprocess.run(["git", "show", f"{REF}:data/coleta/{s}/pacote/partidas.csv"], capture_output=True, cwd=RAIZ)
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
    return list(csv.DictReader(open(f"data/coleta/{s}/pacote/partidas.csv", encoding="utf-8")))
def casos(s, ref):
    g = defaultdict(lambda: {"rod": set(), "fase": set(), "n": 0})
    for p in ler(s, ref):
        if not p["data"]:
            continue
        k = (p["temporada"], p["data"]); g[k]["n"] += 1
        g[k]["fase"].add(p["fase"])
        if p["rodada"].isdigit():
            g[k]["rod"].add(int(p["rodada"]))
    out = set()
    for (t, d), v in g.items():
        r = sorted(v["rod"])
        if (r and r[-1] - r[0] >= 2) or len(v["fase"]) > 1:
            out.add(f"{t} {d}: {v['n']} jogos, rodadas {r}, fases {sorted(v['fase'])}")
    return out
L = []
for s in COMPS:
    a, r = casos(s, False), casos(s, True)
    L.append(f"===== {s}: 773deb0b {len(r)} -> atual {len(a)}")
    L += ["  NOVO " + x for x in sorted(a - r)]
    L += ["  [sumiu] " + x for x in sorted(r - a)]
    L += ["  " + x for x in sorted(a & r)]
open("revisao/RC6/SA3/herdadas.txt", "w", encoding="utf-8").write("\n".join(L) + "\n")
