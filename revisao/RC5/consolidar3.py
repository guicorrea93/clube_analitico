"""RC5 etapas 2 (agente 1) e 3 (banco e site), 11/12/2026.
P1, P2: achados abertos do agente 1. T1: os 484 "corrigido ... banco/site: falta recarga" (pacote x banco x painel).
T3: varredura de tela e telas dos altos (só achados novos). A nota vai para o fim de o_que_a_fonte_diz ("RECONF 11/12: ...").
Novos: RC5-088... (mapa em revisao/RC5/mapa_ids.csv). A parte de tela de ids corrigidos nos dados fica com os ids novos
(T3-N04 BRARS1-012, T3-N05 SDN1-003, T3-N07 TL-001/CB-014/SLV1-008): os antigos recebem só a nota."""
import csv, sys, collections
S = sys.argv[1]
ARQ = "docs/revisao/achados.csv"
CAB = "id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(",")
DONOS = ("coleta-brasil", "coleta-europa", "coleta-sulamerica", "coleta-concacaf", "coleta-asia", "coleta-oceania", "coleta-africa", "banco-painel")
rs = list(csv.DictReader(open(ARQ, encoding="utf-8")))
idx = {r["id"]: r for r in rs}
mud = collections.Counter()
for g, ent_arq, antes in (("P1", "abertos_P1", "aberto"), ("P2", "abertos_P2", "aberto"), ("T1", "corrigidos_T1", "corrigido")):
    ent = {r["id"] for r in csv.DictReader(open(f"{S}/RC5/{ent_arq}.csv", encoding="utf-8"))}
    rec = list(csv.DictReader(open(f"{S}/RC5/reconf_{g}.csv", encoding="utf-8-sig")))
    ids = [u["id"] for u in rec]
    assert set(ids) == ent and len(ids) == len(ent), (g, set(ids) ^ ent)
    for u in rec:
        assert u["situacao_nova"] in ("corrigido", "aberto", "nao-e-erro"), u
        r = idx[u["id"]]
        assert r["situacao"] == antes and "RECONF 11/12" not in r["o_que_a_fonte_diz"], u["id"]
        r["situacao"] = u["situacao_nova"]
        r["o_que_a_fonte_diz"] += " | RECONF 11/12: " + u["nota"].strip()
        mud[(g, u["situacao_nova"])] += 1
mapa = list(csv.reader(open("revisao/RC5/mapa_ids.csv", encoding="utf-8")))
n = max(int(m[0][4:]) for m in mapa[1:])
prov = {}
for g in ("P1", "P2", "T1", "T3"):
    for r in csv.DictReader(open(f"{S}/RC5/novos_{g}.csv", encoding="utf-8-sig")):
        assert list(r.keys()) == CAB, (g, list(r.keys()))
        assert r["gravidade"] in ("alta", "media", "baixa") and r["situacao"] == "aberto", r["id"]
        assert r["quem_corrige"].split(";")[0].strip() in DONOS, (r["id"], r["quem_corrige"])
        n += 1
        p = r["id"]; r["id"] = f"RC5-{n:03d}"; prov[p] = r["id"]
        assert r["id"] not in idx
        mapa.append([r["id"], p, r["competicao"], r["gravidade"], r["quem_corrige"]])
        rs.append(r); idx[r["id"]] = r
        mud[(g, "novo")] += 1
for old, p, txt in (("BRARS1-012", "T3-N04", "dados certos no pacote e no banco, mas a tela de 1918 mostra só o Brasil de Pelotas"),
                    ("SDN1-003", "T3-N05", "aviso da D-44 no pacote e no banco, mas nenhuma tela o mostra"),
                    ("TL-001", "T3-N07", "o site ainda mostra 'GRUPO GRUPO A' (0x08 no lugar de \b na regex do painel)"),
                    ("CB-014", "T3-N07", "o site ainda mostra 'GRUPO GRUPO A' (0x08 no lugar de \b na regex do painel)"),
                    ("SLV1-008", "T3-N07", "o site ainda mostra 'GRUPO GRUPO A' (0x08 no lugar de \b na regex do painel)")):
    idx[old]["o_que_a_fonte_diz"] += f" | TELA 11/12: {txt}; a parte de tela segue no {prov[p]}."
with open("revisao/RC5/mapa_ids.csv", "w", encoding="utf-8", newline="") as fh:
    csv.writer(fh).writerows(mapa)
with open(ARQ, "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, CAB); w.writeheader(); w.writerows(rs)
for g in ("P1", "P2", "T1", "T3"):
    print(g, {k[1]: v for k, v in mud.items() if k[0] == g})
print(prov)
a = [r for r in rs if r["situacao"] == "aberto"]
print(len(rs), collections.Counter(r["situacao"] for r in rs), collections.Counter(r["gravidade"] for r in a))
print(collections.Counter(r["quem_corrige"].split(";")[0].strip() for r in a))
