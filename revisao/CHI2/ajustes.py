"""Pontos fora de pv*V+E nas tabelas publicadas (RSSSF) do pacote chi-2 (bônus do Apertura 1969-1983 e punições) contra o
ajuste_pontos da classificação final. Uso (na raiz): python -I revisao/CHI2/ajustes.py > revisao/CHI2/ajustes_saida.txt"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/chi-2/pacote/"
ed = {r["temporada"]: r for r in csv.DictReader(open(P + "edicoes.csv", encoding="utf-8"))}
cf = {(r["temporada"], r["clube"]): r for r in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8"))}
n = 0; por = defaultdict(list)
for r in csv.DictReader(open(P + "tabelas_publicadas.csv", encoding="utf-8")):
    if not r["vitorias"] or not r["pontos"]: continue
    pv = int(ed[r["temporada"]]["pontos_vitoria"])
    d = int(r["pontos"]) - (pv * int(r["vitorias"]) + int(r["empates"]))
    if d:
        c = cf.get((r["temporada"], r["clube"]), {})
        por[r["temporada"]].append(f"{r['clube']} {d:+d} ({r['fase']}{'/' + r['grupo'] if r['grupo'] else ''}) -> classif. ajuste {c.get('ajuste_pontos', 'fora')}")
for t, xs in por.items():
    print(t, "|", "; ".join(xs))
