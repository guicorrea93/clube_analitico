"""Revisão PAR2: quem some da par-2 (sem subir à par-1) x marca "rebaixado" na classificação, 1999-2025 (só leitura)."""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
L = lambda s, f: list(csv.DictReader(open(f"data/coleta/{s}/pacote/{f}", encoding="utf-8")))
p2 = defaultdict(set); reb = defaultdict(set); pos = {}
for r in L("par-2", "classificacao_final.csv"):
    a = int(r["temporada"]); p2[a].add(r["clube"]); pos[(a, r["clube"])] = r["posicao"]
    if r["situacao"] == "rebaixado": reb[a].add(r["clube"])
p1 = defaultdict(set)
for f in ("classificacao_final.csv", "partidas.csv"):
    for r in L("par-1", f):
        a = int(r["temporada"][:4])
        p1[a] |= {r[k] for k in ("clube", "mandante", "visitante") if r.get(k)}
for a in range(2000, 2026):
    if not p2[a]: continue
    b = a + 1 if a != 2019 else 2021
    if not p2[b] and b <= 2025: continue
    sumiu = {c for c in p2[a] if c not in p2[b] and c not in p1[a + 1]} if b <= 2025 else set()
    print(a, "num", len(p2[a]), "| rebaixados marcados:", sorted(f"{c} ({pos[(a,c)]}º)" for c in reb[a]),
          "| sumiram (nem par-2 nem par-1 seguinte):", sorted(f"{c} ({pos[(a,c)]}º)" for c in sumiu),
          "| subiram:", sorted(c for c in p2[a] if c in p1[a + 1]))
