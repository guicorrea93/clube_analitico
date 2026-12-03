"""O mesmo par com o mesmo mando 2+ vezes na mesma edição, fase e grupo (num turno e returno o mando inverte), por edição:
pacote de 22/11 (commit f1933349) x pacote de hoje. Uso: python -I revisao/RC4/mando_repetido.py"""
import csv, io, subprocess, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding="utf-8")
L = ["bra-serie-c", "bra-serie-d", "bra-copa-do-brasil", "bra-sp-1", "bra-sp-2", "arg-1", "uru-1", "par-1", "chi-1", "col-1", "per-1", "ecu-1",
     "eng-1", "esp-1", "ita-1", "ger-1", "fra-1", "por-1"]
def conta(txt):
    b = defaultdict(int)
    for p in csv.DictReader(io.StringIO(txt)):
        if "Desempate" in p["fase"] or "Final" in p["fase"] or "final" in p["fase"].lower() and "fase" not in p["fase"].lower(): continue
        b[(p["temporada"], p["fase"], p["grupo"], p["mandante"], p["visitante"])] += 1
    return Counter(k[0] for k, n in b.items() if n > 1)
for s in L:
    old = subprocess.run(["git", "show", f"f1933349:data/coleta/{s}/pacote/partidas.csv"], capture_output=True)
    a = conta(old.stdout.decode("utf-8")) if old.returncode == 0 else Counter()
    b = conta(open(f"data/coleta/{s}/pacote/partidas.csv", encoding="utf-8").read())
    pior = {k: (a.get(k, 0), v) for k, v in b.items() if v > a.get(k, 0)}
    print(f"{s}: total {sum(a.values())} -> {sum(b.values())}; pioraram {len(pior)}: {dict(sorted(pior.items())[:25])}")
