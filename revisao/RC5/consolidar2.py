"""RC5 etapa 2 (10/12/2026): CONCACAF (CC1-CC3) e África (AF1-AF2). Mesmo formato do consolidar.py.
Os achados novos continuam a numeração: RC5-055... (mapa acrescentado em revisao/RC5/mapa_ids.csv)."""
import csv, sys, collections
S = sys.argv[1]
ARQ = "docs/revisao/achados.csv"
CAB = "id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(",")
DONOS = ("coleta-brasil", "coleta-europa", "coleta-sulamerica", "coleta-concacaf", "coleta-asia", "coleta-oceania", "coleta-africa", "banco-painel")
GRUPOS = ["CC1", "CC2", "CC3", "AF1", "AF2"]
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
        assert r["situacao"] == "aberto" and "RECONF 10/12" not in r["o_que_a_fonte_diz"], u["id"]
        r["situacao"] = u["situacao_nova"]
        r["o_que_a_fonte_diz"] += " | RECONF 10/12: " + u["nota"].strip()
        mud[(g, u["situacao_nova"])] += 1
mapa = list(csv.reader(open("revisao/RC5/mapa_ids.csv", encoding="utf-8")))
n = max(int(m[0][4:]) for m in mapa[1:])
for g in GRUPOS:
    for r in csv.DictReader(open(f"{S}/RC5/novos_{g}.csv", encoding="utf-8-sig")):
        assert list(r.keys()) == CAB, (g, list(r.keys()))
        assert r["gravidade"] in ("alta", "media", "baixa") and r["situacao"] == "aberto", r["id"]
        assert r["quem_corrige"].split(";")[0].strip() in DONOS, (r["id"], r["quem_corrige"])
        n += 1
        prov = r["id"]; r["id"] = f"RC5-{n:03d}"
        assert r["id"] not in idx
        mapa.append([r["id"], prov, r["competicao"], r["gravidade"], r["quem_corrige"]])
        rs.append(r); idx[r["id"]] = r
        mud[(g, "novo")] += 1
with open("revisao/RC5/mapa_ids.csv", "w", encoding="utf-8", newline="") as fh:
    csv.writer(fh).writerows(mapa)
with open(ARQ, "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, CAB); w.writeheader(); w.writerows(rs)
for g in GRUPOS:
    print(g, {k[1]: v for k, v in mud.items() if k[0] == g})
print(len(rs), collections.Counter(r["situacao"] for r in rs))
