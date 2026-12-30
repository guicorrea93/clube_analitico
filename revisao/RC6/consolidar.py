"""RC6 (15/12/2026 em diante): reconferência dos consertos do recado de 10-11/12, por coleta.
Uso: python -I revisao/RC6/consolidar.py <SCRATCH> <dd/mm> <G1> [<G2> ...]
Lê SCRATCH/RC6/abertos_<G>.csv, reconf_<G>.csv e novos_<G>.csv. A nota vai para o fim de o_que_a_fonte_diz
("RECONF dd/mm: ..."). Os ids provisórios <G>-Nxx continuam a numeração RC5-xxx (mapa em revisao/RC5/mapa_ids.csv)."""
import csv, sys, collections
S, DATA, GRUPOS = sys.argv[1], sys.argv[2], sys.argv[3:]
ARQ = "docs/revisao/achados.csv"
CAB = "id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(",")
DONOS = ("coleta-brasil", "coleta-europa", "coleta-sulamerica", "coleta-concacaf", "coleta-asia", "coleta-oceania", "coleta-africa", "banco-painel", "inventario")
rs = list(csv.DictReader(open(ARQ, encoding="utf-8")))
idx = {r["id"]: r for r in rs}
mud = collections.Counter()
for g in GRUPOS:
    ent = {r["id"] for r in csv.DictReader(open(f"{S}/RC6/abertos_{g}.csv", encoding="utf-8"))}
    rec = list(csv.DictReader(open(f"{S}/RC6/reconf_{g}.csv", encoding="utf-8-sig")))
    ids = [u["id"] for u in rec]
    assert set(ids) == ent and len(ids) == len(ent), (g, set(ids) ^ ent)
    for u in rec:
        assert u["situacao_nova"] in ("corrigido", "aberto", "nao-e-erro", "sem-prova"), u
        r = idx[u["id"]]
        assert r["situacao"] == "aberto" and f"RECONF {DATA}" not in r["o_que_a_fonte_diz"], u["id"]
        r["situacao"] = u["situacao_nova"]
        r["o_que_a_fonte_diz"] += f" | RECONF {DATA}: " + u["nota"].strip()
        mud[(g, u["situacao_nova"])] += 1
mapa = list(csv.reader(open("revisao/RC5/mapa_ids.csv", encoding="utf-8")))
n = max(int(m[0][4:]) for m in mapa[1:])
for g in GRUPOS:
    for r in csv.DictReader(open(f"{S}/RC6/novos_{g}.csv", encoding="utf-8-sig")):
        assert list(r.keys()) == CAB, (g, list(r.keys()))
        assert r["gravidade"] in ("alta", "media", "baixa") and r["situacao"] == "aberto", r["id"]
        assert r["quem_corrige"].split(";")[0].strip() in DONOS, (r["id"], r["quem_corrige"])
        n += 1
        p = r["id"]; r["id"] = f"RC5-{n:03d}"
        assert r["id"] not in idx
        mapa.append([r["id"], p, r["competicao"], r["gravidade"], r["quem_corrige"]])
        rs.append(r); idx[r["id"]] = r
        mud[(g, "novo")] += 1
        print(r["id"], p, r["competicao"], r["gravidade"], r["item"][:60])
with open("revisao/RC5/mapa_ids.csv", "w", encoding="utf-8", newline="") as fh:
    csv.writer(fh).writerows(mapa)
with open(ARQ, "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, CAB); w.writeheader(); w.writerows(rs)
for g in GRUPOS:
    print(g, {k[1]: v for k, v in mud.items() if k[0] == g})
a = [r for r in rs if r["situacao"] == "aberto"]
print(len(rs), collections.Counter(r["situacao"] for r in rs), collections.Counter(r["gravidade"] for r in a))
print(collections.Counter(r["quem_corrige"].split(";")[0].strip() for r in a))
