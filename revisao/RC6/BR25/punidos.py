"""BR25: pares vizinhos da classificação calculada (f0a64d701 x site) em que o de cima tem punição (ajuste_pontos < 0) e
menos pontos que o de baixo: a punição pode não estar na chave da ordem (BA 1997). Saída: punidos.txt."""
import csv, io, subprocess
from collections import defaultdict
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
BASE = {"sp": "fa589a5a9", "to": "fa589a5a9", "rn": "dfd9b513", "ro": "dfd9b513"}
def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
def pares(rev, s):
    d = defaultdict(list)
    for l in show(rev, f"data/coleta/{s}/pacote/classificacao_final.csv"): d[l["temporada"]].append(l)
    out = set()
    for t, ls in d.items():
        ls.sort(key=lambda l: int(l["posicao"]))
        for a, b in zip(ls, ls[1:]):
            if a["situacao"] or not a["fonte"].startswith("calculada"): continue
            if int(a["ajuste_pontos"] or 0) < 0 and int(a["pontos"]) < int(b["pontos"]):
                out.add(f"{t} {a['posicao']}º {a['clube']} ({a['jogos']} J {a['pontos']} p, ajuste {a['ajuste_pontos']}) antes de {b['clube']} ({b['jogos']} J {b['pontos']} p)")
    return out
with open("revisao/RC6/BR25/punidos.txt", "w", encoding="utf-8") as f:
    for uf in UFS:
        s = f"bra-{uf}-1"
        a, b = pares(BASE.get(uf, "6121ddd97"), s), pares("f0a64d701", s)
        for x in sorted(b): f.write(f"{s} {'NOVO ' if x not in a else ''}{x}\n")
