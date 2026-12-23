"""Revisão CHI3/BOL3 (D-02): a classificação final segue a fase alcançada? Para cada clube, a fase mais adiantada (ordem do
fases.csv) em que ele tem jogo ou linha de tabela publicada; fases de rebaixamento/desempate ficam fora. Mostra as edições em
que um clube de fase menor está acima de um de fase maior, e as edições sem fases.csv. Uso: python -I revisao/CHI3/d02.py chi-3"""
import csv, sys, re
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
P = f"data/coleta/{sys.argv[1]}/pacote/"
L = lambda f: list(csv.DictReader(open(P + f, encoding="utf-8")))
fases = defaultdict(dict)
for r in L("fases.csv"): fases[r["temporada"]][r["fase"]] = int(r["ordem"])
FORA = re.compile(r"rebaix|desempate|perman|3º lugar", re.I)
alc = defaultdict(lambda: defaultdict(int))
for r in L("partidas.csv") + [dict(x, mandante=x["clube"], visitante=x["clube"]) for x in L("tabelas_publicadas.csv")]:
    t, f = r["temporada"], r["fase"]
    o = fases[t].get(f)
    if o is None or FORA.search(f): continue
    for c in (r["mandante"], r["visitante"]):
        alc[t][c] = max(alc[t][c], o)
cf = defaultdict(list)
for r in L("classificacao_final.csv"): cf[r["temporada"]].append(r)
for t, rs in cf.items():
    if not fases[t]:
        print(f"{t}\tsem fases.csv"); continue
    rs = sorted(rs, key=lambda r: int(r["posicao"]))
    inv = []
    for i, a in enumerate(rs):
        for b in rs[i + 1:]:
            if alc[t][b["clube"]] > alc[t][a["clube"]] and a["situacao"] not in ("campeao", "vice"):
                inv.append(f"{a['posicao']}º {a['clube']} (fase {alc[t][a['clube']]}) acima de {b['posicao']}º {b['clube']} (fase {alc[t][b['clube']]})")
    if inv: print(f"{t}\t{len(inv)} inversões; ex.: " + " | ".join(inv[:3]))
