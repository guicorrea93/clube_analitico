import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import SLUGS, pacote
sys.stdout.reconfigure(encoding="utf-8")
for s in SLUGS:
    ed, porj, porc = pacote(s)
    print("==", s)
    for e in ed:
        t = e["temporada"]
        cl = {x["clube"] for x in porc[t]}
        fora = {}
        for p in porj.get(t, []):
            for c in (p["mandante"], p["visitante"]):
                if c not in cl:
                    fora.setdefault(c, set()).add(p["fase"])
        if fora:
            print(" ", t, {k: sorted(v) for k, v in fora.items()})
        # fases nao-Desempate com clube de fora
