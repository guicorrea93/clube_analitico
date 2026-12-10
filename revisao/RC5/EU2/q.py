# consulta rápida: python -I q.py slug arquivo "expr python sobre r" [campos]
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, sys
slug, arq, expr = sys.argv[1:4]
campos = sys.argv[4].split(",") if len(sys.argv) > 4 else None
for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/{arq}", encoding="utf-8")):
    if eval(expr):
        print(" | ".join(r[c] for c in campos) if campos else " | ".join(f"{v}" for v in r.values()))
