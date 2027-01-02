# -*- coding: utf-8 -*-
"""RC6/AS29: por edição, quem sai da liga (não está na seguinte) e a marca; e os 2 últimos sem a marca que jogam a seguinte.
Serve para achar readmitidos (D-319) e saídas sem marca. Uso: python revisao/RC6/AS29/saidas.py <slug> <commit>"""
import csv, io, subprocess, sys
from collections import defaultdict
slug, commit = sys.argv[1:3]
r = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/classificacao_final.csv"], capture_output=True)
rows = list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
por = defaultdict(list)
for x in rows: por[x["temporada"]].append(x)
ts = sorted(por)
def num(p):
    try: return int(p)
    except: return 999
for i, t in enumerate(ts[:-1]):
    nxt = {x["clube"] for x in por[ts[i + 1]]}
    ls = sorted(por[t], key=lambda x: num(x["posicao"]))
    n = len(ls)
    saem = [x for x in ls if x["clube"] not in nxt]
    fica_ult = [x for x in ls[-2:] if x["clube"] in nxt and x["situacao"] != "rebaixado"]
    marca_fica = [x for x in ls if x["clube"] in nxt and x["situacao"] == "rebaixado"]
    linhas = []
    for x in saem:
        linhas.append(f"   sai  {x['posicao']:>3}/{n} {x['clube']} [{x['situacao']}] {x['observacao'][-110:]}")
    for x in marca_fica:
        linhas.append(f"   MARCA e fica {x['posicao']}/{n} {x['clube']} | {x['observacao'][-110:]}")
    for x in fica_ult:
        linhas.append(f"   último sem marca fica {x['posicao']}/{n} {x['clube']} | {x['observacao'][-110:]}")
    novos = nxt - {x['clube'] for x in ls}
    if linhas or novos:
        print(f"{t} -> {ts[i+1]}: saem {len(saem)}, entram {len(novos)} {sorted(novos)}")
        print("\n".join(linhas))
