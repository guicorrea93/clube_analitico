"""RC6: acrescenta ao docs/revisao/achados.csv os achados das primeiras revisões (SCRATCH/RC6/achados_<P>.csv, ids <P>-001...).
Uso: python -I revisao/RC6/consolidar_novas.py <SCRATCH> <P1> [<P2> ...]"""
import csv, sys, collections
S, PREF = sys.argv[1], sys.argv[2:]
ARQ = "docs/revisao/achados.csv"
CAB = "id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(",")
DONOS = ("coleta-brasil", "coleta-europa", "coleta-sulamerica", "coleta-concacaf", "coleta-asia", "coleta-oceania", "coleta-africa", "banco-painel", "inventario")
rs = list(csv.DictReader(open(ARQ, encoding="utf-8")))
ids = {r["id"] for r in rs}
for p in PREF:
    c = collections.Counter()
    for r in csv.DictReader(open(f"{S}/RC6/achados_{p}.csv", encoding="utf-8-sig")):
        assert list(r.keys()) == CAB, (p, list(r.keys()))
        assert r["id"].startswith(p + "-") and r["id"] not in ids, r["id"]
        assert r["gravidade"] in ("alta", "media", "baixa") and r["situacao"] in ("aberto", "nao-e-erro"), r["id"]
        assert r["quem_corrige"].split(";")[0].strip() in DONOS, (r["id"], r["quem_corrige"])
        rs.append(r); ids.add(r["id"]); c[(r["situacao"], r["gravidade"])] += 1
    print(p, dict(c))
with open(ARQ, "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, CAB); w.writeheader(); w.writerows(rs)
a = [r for r in rs if r["situacao"] == "aberto"]
print(len(rs), collections.Counter(r["situacao"] for r in rs), collections.Counter(r["gravidade"] for r in a))
