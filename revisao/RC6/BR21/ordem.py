"""BR21: edições cuja ordem da classificação mudou contra o site (só posição), e rebaixado acima de não rebaixado."""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
L = "bra-sc-1 bra-sp-1 bra-pa-1 bra-al-1 bra-am-1 bra-ba-1 bra-go-1 bra-mg-1 bra-pe-1 bra-pr-1 bra-rs-1 bra-rj-1 bra-ce-1 bra-mt-1 bra-sp-2 bra-serie-c bra-serie-d bra-copa-do-brasil".split()
def show(c, s):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{s}/pacote/classificacao_final.csv"], capture_output=True)
    d = defaultdict(dict)
    for p in csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))): d[p["temporada"]][p["clube"]] = p
    return d
for s in L:
    base = "fa589a5a9" if s == "bra-sp-1" else "6121ddd97"
    a, b = show(base, s), show("f0a64d701", s)
    mud = []; inv = []
    for t in b:
        if t in a and {c: r["posicao"] for c, r in a[t].items()} != {c: r["posicao"] for c, r in b[t].items()}:
            n = sum(1 for c in b[t] if c in a[t] and a[t][c]["posicao"] != b[t][c]["posicao"]); mud.append(f"{t}({n})")
        rs = sorted(b[t].values(), key=lambda r: int(r["posicao"] or 999))
        for i, r in enumerate(rs):
            if "rebaix" in r["situacao"] and any("rebaix" not in x["situacao"] for x in rs[i+1:]):
                inv.append(f"{t}: {r['clube']} {r['posicao']}º rebaixado acima de " + ", ".join(f"{x['clube']} {x['posicao']}º" for x in rs[i+1:] if "rebaix" not in x["situacao"])[:120])
    print(f"{s}: {len(mud)} edições com ordem mudada contra o site: {' '.join(sorted(mud))[:1500]}")
    for x in inv: print("   REB:", x)
