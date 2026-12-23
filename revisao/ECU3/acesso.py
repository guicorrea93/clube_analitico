"""Acessos: campeão e vice (e os promovidos) do pacote ecu-3 x clubes da ecu-2 do ano seguinte no banco; clubes nas duas
divisões no mesmo ano. Uso: python -I revisao/ECU3/acesso.py"""
import csv, sqlite3, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/ecu-3/pacote/"
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
def clubes(slug):
    d = defaultdict(set); campeao = {}
    for t, n in db.execute("""select e.temporada, c.nome from edicao e join competicao k using(competicao_id)
        join classificacao_final f using(edicao_id) join clube c using(clube_id) where k.slug=?""", (slug,)): d[t].add(n)
    for t, a, b in db.execute("""select e.temporada, m.nome, v.nome from edicao e join competicao k using(competicao_id)
        join partida p using(edicao_id) join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id where k.slug=?""", (slug,)):
        d[t] |= {a, b}
    for t, c1, c2 in db.execute("""select e.temporada, c.nome, v.nome from edicao e join competicao k using(competicao_id)
        left join clube c on c.clube_id=e.campeao_id left join clube v on v.clube_id=e.vice_id where k.slug=?""", (slug,)): campeao[t] = (c1, c2)
    return d, campeao
e2, camp2 = clubes("ecu-2"); e1, _ = clubes("ecu-1")
ano = lambda t: int(t[:4])
por_ano2 = defaultdict(set)
for t, s in e2.items(): por_ano2[ano(t)] |= s
por_ano1 = defaultdict(set)
for t, s in e1.items(): por_ano1[ano(t)] |= s
print("temporadas ecu-2 no banco:", ", ".join(sorted(e2)))
ed = list(csv.DictReader(open(P + "edicoes.csv", encoding="utf-8")))
cf = defaultdict(list)
for r in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8")): cf[r["temporada"]].append(r)
for e in ed:
    a = int(e["temporada"]); prox = por_ano2.get(a + 1, set()); prox1 = por_ano1.get(a + 1, set())
    linha = []
    for papel in ("campeao", "vice"):
        c = e[papel]
        if not c: linha.append(f"{papel}: -"); continue
        st = "na ecu-2 seguinte" if c in prox else ("na ecu-1 seguinte" if c in prox1 else ("SEM ecu-2 no banco" if not prox else "FORA da ecu-2 seguinte"))
        linha.append(f"{papel} {c}: {st}")
    prom = [r["clube"] for r in cf[e["temporada"]] if "promov" in (r["situacao"] or "") or r["situacao"] in ("acesso",)]
    mesmo = sorted(set(r["clube"] for r in cf[e["temporada"]]) & por_ano2.get(a, set()))
    mesmo1 = sorted(set(r["clube"] for r in cf[e["temporada"]]) & por_ano1.get(a, set()))
    print(a, " | ".join(linha), "| situações:", sorted(set(r["situacao"] for r in cf[e["temporada"]])), "| também na ecu-2 do mesmo ano:", mesmo, "| na ecu-1:", mesmo1)
