"""BR30: edições com clube rebaixado acima de clube não rebaixado na classificação final, no 596e7d9d7, no f0a64d701 e no
site (f0a64d701 para as 22 recarregadas; 6121ddd97 para am ba ma mg pa rs sc se; dfd9b513 para rn). Saída: rebaixado_acima.txt."""
import csv, io, subprocess
from collections import defaultdict
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
SITE = {u: "f0a64d701" for u in UFS}
for u in "am ba ma mg pa rs sc se".split(): SITE[u] = "6121ddd97"
SITE["rn"] = "dfd9b513"
def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
def casos(rev, s):
    d = defaultdict(list)
    for l in show(rev, f"data/coleta/{s}/pacote/classificacao_final.csv"): d[l["temporada"]].append(l)
    res = {}
    for t, ls in d.items():
        ls.sort(key=lambda l: int(l["posicao"]))
        reb = [l for l in ls if l["situacao"] == "rebaixado"]
        if not reb: continue
        p = min(int(l["posicao"]) for l in reb)
        abaixo = [l["clube"] for l in ls if int(l["posicao"]) > p and l["situacao"] != "rebaixado"]
        if abaixo: res[t] = (reb[0]["clube"], p, abaixo)
    return res
out = open("revisao/RC6/BR30/rebaixado_acima.txt", "w", encoding="utf-8")
for uf in UFS:
    s = f"bra-{uf}-1"
    n, f0, st = casos("596e7d9d7", s), casos("8e11eb4a8", s), casos(SITE[uf], s)
    for t in sorted(set(n) | set(st)):
        marca = "NOVO contra o site" if t in n and t not in st else ("SAIU" if t not in n else "igual ao site")
        x = n.get(t) or st.get(t)
        out.write(f"{s} {t} [{marca}{'; 8e11 também' if t in f0 else ''}]: {x[0]} {x[1]}º rebaixado acima de {', '.join(x[2][:5])}\n")
out.close()
