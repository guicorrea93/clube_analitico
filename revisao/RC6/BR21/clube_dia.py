"""BR21: casos clube-dia (mesmo clube com 2+ jogos no mesmo dia), 6121ddd97 x fa589a5a9, e os novos."""
import csv, io, subprocess, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
L = "bra-sc-1 bra-sp-1 bra-pa-1 bra-al-1 bra-am-1 bra-ba-1 bra-go-1 bra-mg-1 bra-pe-1 bra-pr-1 bra-rs-1 bra-rj-1 bra-ce-1 bra-mt-1 bra-sp-2 bra-serie-c bra-serie-d bra-copa-do-brasil".split()
import os
ATUAL = "f0a64d701"; BASES = {"bra-sp-1": "fa589a5a9"}; MODO = os.environ.get("MODO", "site")
def casos(c, s):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{s}/pacote/partidas.csv"], capture_output=True)
    k = Counter()
    for p in csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))):
        if p["data"]:
            k[(p["data"], p["mandante"])] += 1; k[(p["data"], p["visitante"])] += 1
    return {x for x, v in k.items() if v > 1}
for s in L:
    BASE = BASES.get(s, "6121ddd97") if MODO == "site" else "fa589a5a9"
    a, b = casos(BASE, s), casos(ATUAL, s)
    print(s, len(a), "->", len(b), "| novos:", sorted(b - a)[:8], "| saíram:", len(a - b))
