"""Revisão VEN2: acesso e queda pela presença dos clubes nas temporadas seguintes (pacotes ven-2 e ven-1).
Para cada edição da ven-2: quem sobe (está na ven-1 seguinte), quem some (nem na ven-2 nem na ven-1 seguintes: caiu ou
saiu) e quem caiu da ven-1 (está na ven-1 da temporada e na ven-2 seguinte). Uso: python -I revisao/VEN2/acesso_queda.py"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
L = lambda s, f: list(csv.DictReader(open(f"data/coleta/{s}/pacote/{f}", encoding="utf-8")))
part = {"ven-1": defaultdict(set), "ven-2": defaultdict(set)}
for s in part:
    for r in L(s, "classificacao_final.csv"): part[s][r["temporada"]].add(r["clube"])
    for r in L(s, "partidas.csv"):
        if "Desempate" not in r["fase"] and "promo" not in r["fase"].lower(): part[s][r["temporada"]] |= {r["mandante"], r["visitante"]}
ed2 = {r["temporada"]: r for r in L("ven-2", "edicoes.csv")}
sit = {(r["temporada"], r["clube"]): r["situacao"] for r in L("ven-2", "classificacao_final.csv")}
t1 = sorted(part["ven-1"]); t2 = sorted(ed2)
def prox(lista, t):
    i = lista.index(t) if t in lista else None
    if i is None:
        k = [x for x in lista if x > t]; return k[0] if k else None
    return lista[i + 1] if i + 1 < len(lista) else None
def mesma1(t):  # temporada da ven-1 que corresponde à da ven-2
    return t if t in part["ven-1"] else None
for t in t2:
    if int(t[:4]) < 2000: continue
    n2 = prox(t2, t); n1 = prox(t1, t) if mesma1(t) else min([x for x in t1 if x > t], default=None)
    c = part["ven-2"][t]
    if not c: continue
    sobe = sorted(x for x in c if n1 and x in part["ven-1"][n1])
    some = sorted(x for x in c if n2 and x not in part["ven-2"][n2] and not (n1 and x in part["ven-1"][n1]))
    caiu1 = sorted(x for x in part["ven-1"].get(mesma1(t) or "", set()) if n2 and x in part["ven-2"][n2])
    marc = sorted(x for x in c if sit.get((t, x)) == "rebaixado")
    print(f"{t} (próx. ven-2 {n2}, ven-1 {n1}) campeão {ed2[t]['campeao']}, vice {ed2[t]['vice']}")
    print(f"   sobem: {sobe}")
    print(f"   somem (caíram ou saíram): {some}; marcados rebaixado: {marc}")
    print(f"   da ven-1 {mesma1(t)} para a ven-2 {n2}: {caiu1}")
