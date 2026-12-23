"""Revisão PER2/PER3: jogos "awd" (W.O., sem gols no pacote) e a classificação calculada. Para cada temporada com W.O.,
compara a linha da classificação final de cada clube envolvido com a soma dos jogos (com e sem os W.O.) e com a tabela
publicada da fase (quando a edição tem uma fase só de liga). Uso (na raiz): python -I revisao/PER2/wo_classif.py per-2"""
import csv, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1] if len(sys.argv) > 1 else "per-2"
P = f"data/coleta/{slug}/pacote/"
L = lambda f: list(csv.DictReader(open(P + f, encoding="utf-8")))
ed = {r["temporada"]: r for r in L("edicoes.csv")}
js = defaultdict(list)
for r in L("partidas.csv"): js[r["temporada"]].append(r)
cf = defaultdict(dict)
for r in L("classificacao_final.csv"): cf[r["temporada"]][r["clube"]] = r
tp = defaultdict(list)
for r in L("tabelas_publicadas.csv"): tp[r["temporada"]].append(r)
fases = defaultdict(list)
for r in L("fases.csv"): fases[r["temporada"]].append(r)
tot = Counter()
for t in ed:
    wo = [j for j in js[t] if j["resultado_especial"] in ("awd", "wo", "w.o.") or (j["gols_mandante"] == "" and j["observacao"])]
    if not wo: continue
    envolvidos = Counter(x for j in wo for x in (j["mandante"], j["visitante"]))
    n_com = Counter(); n_sem = Counter()
    for j in js[t]:
        if any(j["fase"].startswith(p) for p in ("Desempate",)): continue
        for x in (j["mandante"], j["visitante"]):
            n_com[x] += 1
            if j["gols_mandante"] != "": n_sem[x] += 1
    fora = []
    for x in envolvidos:
        r = cf[t].get(x)
        J = int(r["jogos"]) if r and r["jogos"] else None
        if J is not None and J == n_sem[x] and n_com[x] > n_sem[x]: fora.append(f"{x} J={J} (jogos com W.O. {n_com[x]})")
    tot["temporadas com W.O."] += 1
    tot["W.O."] += len(wo)
    if fora:
        tot["temporadas em que a classificação deixa o W.O. de fora"] += 1
        print(f"{t}: {len(wo)} W.O.; fonte da classificação: {next(iter(cf[t].values()))['fonte'][:40] if cf[t] else '-'}")
        print("    fora da classificação:", "; ".join(fora[:8]), "..." if len(fora) > 8 else "")
        # tabela publicada da fase única de liga
        fl = [f["fase"] for f in fases[t] if f["tipo"] == "liga"]
        if len(fl) == 1:
            pub = sorted((int(r["posicao"]), r["clube"], r["pontos"]) for r in tp[t] if r["fase"] == fl[0] and not r["grupo"])
            calc = sorted((int(r["posicao"]), c, r["pontos"]) for c, r in cf[t].items())
            print("    tabela publicada:", [(p, c, pt) for p, c, pt in pub[:5]])
            print("    classificação   :", [(p, c, pt) for p, c, pt in calc[:5]])
print(dict(tot))
