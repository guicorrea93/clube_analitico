"""Casos clube-dia com 2+ jogos (adversários diferentes ou não), dfd9b513 x atual, por liga."""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
LIGAS = "bra-al-1 bra-am-1 bra-ba-1 bra-ce-1 bra-go-1 bra-mg-1 bra-mt-1 bra-pa-1 bra-pe-1 bra-pr-1 bra-rj-1 bra-rs-1 bra-sc-1 bra-sp-1 bra-serie-c bra-sp-2".split()
def casos(c, slug):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True)
    d = defaultdict(list)
    for p in csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))):
        if p["data"]:
            d[(p["data"], p["mandante"])].append(p["id"]); d[(p["data"], p["visitante"])].append(p["id"])
    return {k for k, v in d.items() if len(v) > 1}
for s in LIGAS:
    a, b = casos("dfd9b513", s), casos("origin/main", s)
    print(s, len(a), "->", len(b), "saíram", sorted(a - b)[:6], "entraram", sorted(b - a)[:6])
