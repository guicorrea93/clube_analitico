"""AS22: grafias do mesmo jogador no mesmo clube e temporada (só leitura, git show). Uso: python grafias.py slug commit"""
import csv, io, subprocess, sys, re, unicodedata
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
s, c = sys.argv[1:3]
def L(a):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{s}/pacote/{a}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
P = {r["id"]: r["temporada"] for r in L("partidas")}
def norm(n):
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", n)
for arq in ("gols", "cartoes"):
    cont = defaultdict(Counter)
    for r in L(arq):
        cont[(P.get(r["partida_id"]), r["clube"])][r["jogador"]] += 1
    iguais, dentro = [], []
    for k, cn in cont.items():
        nomes = list(cn)
        g = defaultdict(list)
        for n in nomes:
            g[norm(n)].append(n)
        for v in g.values():
            if len(v) > 1:
                iguais.append((k, {x: cn[x] for x in v}))
        for a in nomes:
            for b in nomes:
                if a != b and len(a) >= 6 and norm(a) != norm(b) and norm(a) in norm(b):
                    dentro.append((k, a, cn[a], b, cn[b]))
    print(f"== {s} {arq}: mesmo nome sem acento/apóstrofo/maiúscula no mesmo clube e temporada: {len(iguais)}; nome dentro do outro: {len(dentro)}")
    for x in iguais[:15]:
        print("   =", x)
    for x in dentro[:40]:
        print("   <", x)
