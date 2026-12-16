"""bol-2 x bol-1 (pacotes): o campeão de cada edição da bol-2 e o vencedor da promoção estão na bol-1 seguinte? Quem é novo
na bol-1 de um ano veio da bol-2 do ano anterior? Algum clube jogou as duas divisões no mesmo ano (fora da promoção)?
Uso (na raiz): python -I revisao/BOL2/acesso.py"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
L = lambda s, f: list(csv.DictReader(open(f"data/coleta/{s}/pacote/{f}", encoding="utf-8")))
ed2 = {r["temporada"]: r for r in L("bol-2", "edicoes.csv")}
j1 = defaultdict(set)
ano1 = {}
for r in L("bol-1", "partidas.csv"):
    t = r["temporada"]; a = int(t[:4]) if "/" not in t else int(t[:4])
    j1[a] |= {r["mandante"], r["visitante"]}
for r in L("bol-1", "classificacao_final.csv"):
    j1[int(r["temporada"][:4])].add(r["clube"])
j2 = defaultdict(list)
for r in L("bol-2", "partidas.csv"): j2[r["temporada"]].append(r)
cl2 = defaultdict(set)
for r in L("bol-2", "classificacao_final.csv"): cl2[r["temporada"]].add(r["clube"])

def proximo(t):   # ano da bol-1 seguinte
    a = int(t[:4])
    return a + 1

for t, e in ed2.items():
    a = proximo(t)
    if "/" in t: a = int(t[:4]) + 1   # 2011/12 -> bol-1 2012/13
    camp, vice = e["campeao"], e["vice"]
    prom = [j for j in j2[t] if j["fase"].startswith("Desempate da promo")]
    rival = {x for j in prom for x in (j["mandante"], j["visitante"])} - cl2[t]
    nxt = j1.get(a, set())
    linha = [t, f"campeão {camp}: {'na bol-1 ' + str(a) if camp in nxt else 'FORA da bol-1 ' + str(a)}"]
    linha.append(f"vice {vice}: {'na' if vice in nxt else 'fora'}")
    if rival: linha.append(f"rival da promoção {sorted(rival)}: {['na' if r in nxt else 'fora' for r in sorted(rival)]}")
    else: linha.append("sem promoção nos jogos")
    # novos na bol-1 seguinte
    novos = nxt - j1.get(a - 1, set())
    de2 = novos & cl2[t]
    linha.append(f"novos na bol-1 {a}: {sorted(novos)} (da bol-2: {sorted(de2)})")
    ambos = (cl2[t] & j1.get(int(t[:4]), set()))
    if ambos and "/" not in t: linha.append(f"nas duas no mesmo ano {t[:4]}: {sorted(ambos)}")
    print(" | ".join(linha))
