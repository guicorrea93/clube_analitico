"""RC6/CC17 (cópia de CC14): varreduras simples (jogo repetido no mesmo dia, clube 2x no dia) no pacote de a66277554 e no atual (e0e2d069), 20 ligas.
Uso: python -I revisao/RC6/CC17/varreduras.py > revisao/RC6/CC17/varreduras_saida.txt"""
import csv, io, subprocess, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
S = ["mex-1", "crc-1", "hon-1", "gua-1", "slv-1", "pan-1", "jam-1", "tri-1", "hai-1", "sur-1", "cuw-1", "dom-1", "cub-1",
     "guy-1", "pur-1", "lca-1", "atg-1", "vin-1", "usa-1", "can-1"]
def contar(L):
    v, d = Counter(), Counter()
    for j in L:
        if j["data"] and j["resultado_especial"] not in ("n/p", "abd"):
            v[(j["data"], j["mandante"], j["visitante"])] += 1
            d[(j["data"], j["mandante"])] += 1; d[(j["data"], j["visitante"])] += 1
    return {k for k, n in v.items() if n > 1}, {k for k, n in d.items() if n > 1}
for s in S:
    a = list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"a66277554:data/coleta/{s}/pacote/partidas.csv"], capture_output=True).stdout.decode())))
    n = list(csv.DictReader(open(f"data/coleta/{s}/pacote/partidas.csv", encoding="utf-8")))
    ra, da = contar(a); rn, dn = contar(n)
    print(f"{s}: repetidos {len(ra)} -> {len(rn)}; clube 2x no dia {len(da)} -> {len(dn)}")
    for k in sorted(rn - ra): print("   + repetido", k)
    for k in sorted(dn - da): print("   + 2x no dia", k)
