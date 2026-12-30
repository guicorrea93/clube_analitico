"""Pontos por clube numa fase do pacote f0a64d701 (vitória = argv4 pontos). Uso: python revisao/RC6/BR22/pontos_fase.py <slug> <ano> <fase> [pv]"""
import csv, io, subprocess, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
slug, ano, fase = sys.argv[1:4]; pv = int(sys.argv[4]) if len(sys.argv) > 4 else 3
P = csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"f0a64d701:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True).stdout.decode("utf-8")))
t = collections.defaultdict(lambda: [0, 0, 0, 0, 0, 0])
for p in P:
    if p["temporada"] != ano or not p["fase"].startswith(fase) or p["gols_mandante"] == "":
        continue
    a, b = int(p["gols_mandante"]), int(p["gols_visitante"])
    for c, x, y in ((p["mandante"], a, b), (p["visitante"], b, a)):
        r = t[c]; r[0] += 1; r[4] += x; r[5] += y
        r[1 if x > y else 2 if x == y else 3] += 1
for c, r in sorted(t.items(), key=lambda kv: -(kv[1][1] * pv + kv[1][2])):
    print(c, "J V E D GP GC", r, "pts", r[1] * pv + r[2])
