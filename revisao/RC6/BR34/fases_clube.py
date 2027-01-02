"""BR34: por clube de uma edição, as fases que jogou (nº de jogos e pontos em cada) no 518a58421. Uso: ver fases_clube.py uf ano"""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
uf, t = sys.argv[1], sys.argv[2]
rev = sys.argv[3] if len(sys.argv) > 3 else "518a58421"
r = subprocess.run(["git", "show", f"{rev}:data/coleta/bra-{uf}-1/pacote/partidas.csv"], capture_output=True)
ps = [l for l in csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))) if l["temporada"] == t]
print(list(ps[0].keys()) if ps else "sem jogos")
d = defaultdict(lambda: defaultdict(lambda: [0, 0]))
ordem = []
for p in ps:
    f = p["fase"] + (f"/{p['grupo']}" if p.get("grupo") else "")
    if f not in ordem:
        ordem.append(f)
    try:
        gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
    except (ValueError, KeyError):
        continue
    for c, a, b in ((p["mandante"], gm, gv), (p["visitante"], gv, gm)):
        d[c][f][0] += 1
        d[c][f][1] += 3 if a > b else 1 if a == b else 0
print("fases:", ordem)
for c, fs in d.items():
    print(f"  {c:<26} " + "; ".join(f"{f}: {j}J {p}p" for f, (j, p) in fs.items()))
