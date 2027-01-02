"""BR30: para cada edição em que o 3º do 596e7d9d7 difere do site OU do 8e11eb4a8: 3º no site, no 8e11 e no 596, e a fonte."""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
SITE = {u: "f0a64d701" for u in UFS}
for u in "am ba ma mg pa rs sc se".split(): SITE[u] = "6121ddd97"
SITE["rn"] = "dfd9b513"
def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
def cf(rev, s):
    d = defaultdict(list)
    for l in show(rev, f"data/coleta/{s}/pacote/classificacao_final.csv"): d[l["temporada"]].append(l)
    for k in d: d[k].sort(key=lambda l: int(l["posicao"]))
    return d
out = open("revisao/RC6/BR30/tres.txt", "w", encoding="utf-8")
for uf in UFS:
    s = f"bra-{uf}-1"
    a, b, c = cf(SITE[uf], s), cf("8e11eb4a8", s), cf("596e7d9d7", s)
    for t in sorted(c):
        g = lambda d: d[t][2]["clube"] if len(d.get(t, [])) > 2 else "-"
        x, y, z = g(a), g(b), g(c)
        if z != x or z != y:
            tipo = "PAG" if "RSSSF" in c[t][2]["fonte"] else "CALC"
            marca = ("SITE!=" if z != x else "      ") + ("8E11!=" if z != y else "      ")
            out.write(f"{marca} {tipo} {uf.upper()} {t}: site {x} | 8e11 {y} | 596 {z} | {c[t][2]['fonte'][:50]}\n")
out.close()
