"""RC5 (10/12/2026): aplica as reconferências (reconf_<G>.csv) e os achados novos (novos_<G>.csv, achados_PAR2/HUN1)
no docs/revisao/achados.csv. A nota da reconferência vai para o fim de o_que_a_fonte_diz ("RECONF 10/12: ...").
Os ids provisórios <G>-Nxx viram RC5-001... (mapa em revisao/RC5/mapa_ids.csv)."""
import csv, sys, os, collections
S = sys.argv[1]
ARQ = "docs/revisao/achados.csv"
CAB = "id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(",")
DONOS = ("coleta-brasil", "coleta-europa", "coleta-sulamerica", "coleta-concacaf", "coleta-asia", "coleta-oceania", "coleta-africa", "banco-painel")
GRUPOS = ["BR1", "BR2", "BR3", "SA1", "SA2", "EU1", "EU2", "OC", "AS"]
rs = list(csv.DictReader(open(ARQ, encoding="utf-8")))
idx = {r["id"]: r for r in rs}
mud = collections.Counter()
for g in GRUPOS:
    ent = {r["id"] for r in csv.DictReader(open(f"{S}/RC5/abertos_{g}.csv", encoding="utf-8"))}
    rec = list(csv.DictReader(open(f"{S}/RC5/reconf_{g}.csv", encoding="utf-8-sig")))
    ids = [u["id"] for u in rec]
    assert set(ids) == ent and len(ids) == len(ent), (g, set(ids) ^ ent)
    for u in rec:
        assert u["situacao_nova"] in ("corrigido", "aberto", "nao-e-erro"), u
        r = idx[u["id"]]
        r["situacao"] = u["situacao_nova"]
        r["o_que_a_fonte_diz"] += " | RECONF 10/12: " + u["nota"].strip()
        mud[(g, u["situacao_nova"])] += 1
mapa = []
n = 0
def novo(r, origem):
    assert list(r.keys()) == CAB, (origem, list(r.keys()))
    assert r["gravidade"] in ("alta", "media", "baixa"), r["id"]
    assert r["situacao"] in ("aberto", "nao-e-erro"), r["id"]
    assert r["quem_corrige"].split(";")[0].strip() in DONOS, (r["id"], r["quem_corrige"])
    assert r["id"] not in idx, r["id"]
    rs.append(r); idx[r["id"]] = r
for g in GRUPOS:
    for r in csv.DictReader(open(f"{S}/RC5/novos_{g}.csv", encoding="utf-8-sig")):
        n += 1
        prov = r["id"]; r["id"] = f"RC5-{n:03d}"
        mapa.append((r["id"], prov, r["competicao"], r["gravidade"], r["quem_corrige"]))
        novo(r, g)
for p in ("PAR2", "HUN1"):
    for r in csv.DictReader(open(f"{S}/achados_{p}.csv", encoding="utf-8-sig")):
        novo(r, p)
with open("revisao/RC5/mapa_ids.csv", "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh); w.writerow(["id", "id_provisorio", "competicao", "gravidade", "quem_corrige"]); w.writerows(mapa)
with open(ARQ, "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, CAB); w.writeheader(); w.writerows(rs)
for g in GRUPOS:
    print(g, {k[1]: v for k, v in mud.items() if k[0] == g})
print("novos RC5:", n)
print(len(rs), collections.Counter(r["situacao"] for r in rs))
