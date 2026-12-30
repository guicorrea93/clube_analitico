"""BR28: nas 127 edições da fonte nova (RC5-490), conta as inversões de fase alcançada do 3º para baixo (um clube que
parou numa fase anterior acima de um que foi mais longe), no pacote 8e11eb4a8 e no site (base por liga). Fase alcançada =
a maior 'ordem' (fases.csv) das fases em que o clube jogou, sem torneio de rebaixamento/descenso. Saída: alcance.txt"""
import csv, io, re, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
BASE = {u: "f0a64d701" for u in UFS}
for u in "am ba ma mg pa rs sc se".split():
    BASE[u] = "6121ddd97"
BASE["rn"] = "dfd9b513"
F = "RSSSF (classificação final publicada, do 3º para baixo)"
FORA = re.compile(r"(?i)rebaix|descenso|morte|relegat|perman")
def show(r, c):
    x = subprocess.run(["git", "show", f"{r}:{c}"], capture_output=True).stdout.decode()
    return list(csv.DictReader(io.StringIO(x)))
out = open("revisao/RC6/BR28/alcance.txt", "w", encoding="utf-8")
for u in UFS:
    p = f"data/coleta/bra-{u}-1/pacote/"
    novo = defaultdict(list)
    for l in show("8e11eb4a8", p + "classificacao_final.csv"):
        novo[l["temporada"]].append(l)
    alvo = {t for t, ls in novo.items() if ls[0]["fonte"] == F}
    if not alvo:
        continue
    base = defaultdict(list)
    for l in show(BASE[u], p + "classificacao_final.csv"):
        base[l["temporada"]].append(l)
    ordem = {(l["temporada"], l["fase"]): int(l["ordem"]) for l in show("8e11eb4a8", p + "fases.csv")}
    alc = defaultdict(int)
    for l in show("8e11eb4a8", p + "partidas.csv"):
        t = l["temporada"]
        if t not in alvo or FORA.search(l["fase"]):
            continue
        o = ordem.get((t, l["fase"]), 0)
        for c in (l["mandante"], l["visitante"]):
            alc[(t, c)] = max(alc[(t, c)], o)
    for t in sorted(alvo):
        def inv(ls):
            ls = sorted(ls, key=lambda l: int(l["posicao"]))
            r = [l["clube"] for l in ls if l["situacao"] not in ("campeao", "vice")]
            pares = [(a, b) for i, a in enumerate(r) for b in r[i + 1:] if alc[(t, a)] < alc[(t, b)]]
            return pares
        a, b = inv(novo[t]), inv(base[t])
        if len(a) > len(b):
            ex = [f"{x} ({alc[(t, x)]}) acima de {y} ({alc[(t, y)]})" for x, y in a if (x, y) not in b][:4]
            out.write(f"{u.upper()} {t}: inversões de fase alcançada pacote {len(a)} x site {len(b)}; ex.: {ex}\n")
out.close()
