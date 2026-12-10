"""Compara fn_comparar_<slug>.txt (atual) com o _fd10782e (03/12), edição a edição."""
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
A = Path(__file__).resolve().parent
def ler(p):
    d = {}
    for l in p.read_text(encoding="utf-8").split("\n\nTOTAL")[0].splitlines():
        c = l.split("\t"); t = c[0]
        d[t] = {k: v for k, v in (x.split("=", 1) for x in c[1:])}
    return d
for s in sys.argv[1:]:
    a, b = ler(A / f"fn_comparar_{s}_fd10782e.txt"), ler(A / f"fn_comparar_{s}.txt")
    print("##", s)
    for t in b:
        if a.get(t) != b.get(t):
            print(t, "| 03/12:", " ".join(f"{k}={v}" for k, v in (a.get(t) or {}).items()), "| hoje:", " ".join(f"{k}={v}" for k, v in b[t].items()))
