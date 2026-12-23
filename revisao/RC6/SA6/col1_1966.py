"""RC6/SA6: confere a col-1 de 1966 (CO-004): os jogos do pacote x a tabela de confrontos da Wikipédia es (independente
do leitor da coleta), por par ordenado mandante x visitante (multiconjunto de placares).
Uso: python -I revisao/RC6/SA6/col1_1966.py (da raiz)"""
import csv, re
from collections import Counter, defaultdict
ls = open("data/coleta/col-1/wikipedia/es_1966.txt", encoding="utf-8").read().splitlines()
ini = next(i for i, l in enumerate(ls) if l.strip() == "|'''1966'''")
siglas, mat, mand, col = [], defaultdict(list), None, -1
for l in ls[ini + 1:]:
    s = l.strip()
    if s.startswith("|}"):
        break
    if s.startswith("!"):
        siglas.append(re.search(r"\[\[([^\]|]+)", s).group(1)); continue
    if s.startswith("|-"):
        mand, col = None, -1; continue
    if s.startswith("|") and mand is None and "[[" in s:
        mand = re.search(r"\[\[([^\]|]+)", s).group(1); continue
    if s.startswith("|") and mand:
        col += 1; cel = s[1:]
    elif mand and s:
        cel = s
    else:
        continue
    for m in re.finditer(r"(\d+)\s*:\s*(\d+)", cel):
        mat[(mand, siglas[col])].append((int(m.group(1)), int(m.group(2))))
norm = {"Millonarios Fútbol Club": "Millonarios"}
n = lambda x: norm.get(x, x)
wk = defaultdict(Counter)
for (m, v), ps in mat.items():
    for p in ps:
        wk[(n(m), n(v))][p] += 1
pc = defaultdict(Counter)
for r in csv.DictReader(open("data/coleta/col-1/pacote/partidas.csv", encoding="utf-8")):
    if r["temporada"] == "1966":
        pc[(r["mandante"], r["visitante"])][(int(r["gols_mandante"]), int(r["gols_visitante"]))] += 1
print("células na matriz:", len(mat), "placares:", sum(len(v) for v in mat.values()))
dif = 0
for k in sorted(set(wk) | set(pc)):
    if wk[k] != pc[k]:
        dif += 1
        print("DIFERE", k, "wiki", dict(wk[k]), "pacote", dict(pc[k]))
print("pares ordenados diferentes:", dif)
