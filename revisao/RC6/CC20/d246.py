"""RC6 / CC20: D-245, D-246 e "clube 2 vezes no dia" nas 41 ligas (e0e2d069f x origin/main).
Uso: python -I revisao/RC6/CC20/d246.py > revisao/RC6/CC20/d246_saida.txt"""
import csv, io, subprocess, sys, re
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
SL = [s + "-1" for s in "aia aru atg bah ber blz bon brb can cay crc cub cuw dma dom glp grn gua guf guy hai hon jam lca mex msr mtq nca pan pur skn slv smn sur sxm tca tri usa vgb vin vir".split()]
def ler(s, a, ref):
    t = subprocess.run(["git", "show", f"{ref}:data/coleta/{s}/pacote/{a}.csv"], capture_output=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(t)))
def dois(js):
    d = defaultdict(list)
    for j in js:
        if j["data"] and j["resultado_especial"] != "anulado":
            d[(j["data"], j["mandante"])].append(j); d[(j["data"], j["visitante"])].append(j)
    return {k: v for k, v in d.items() if len(v) > 1}
T = Counter()
for s in SL:
    A, N = ler(s, "partidas", "e0e2d069f"), ler(s, "partidas", "origin/main")
    inc = [j for j in N if "data incerta" in j["observacao"]]
    prov = [j for j in N if "data provável" in j["observacao"]]
    ogol = [j for j in N if "dia do ogol" in j["observacao"] or "dia da ESPN" in j["observacao"]]
    T["incerta"] += len(inc); T["provavel"] += len(prov); T["ogol"] += len(ogol)
    ruim = []
    for j in inc:
        m = re.search(r"data incerta \(a página: (\d\d)/(\d\d)\?\)", j["observacao"])
        if not m or not j["data"] or j["data"][8:10] != m.group(1) or j["data"][5:7] != m.group(2):
            ruim.append(j)
    dA, dN = dois(A), dois(N)
    novos = {k: v for k, v in dN.items() if k not in dA}
    print(f"{s}: data incerta {len(inc)} (nota x data diferente: {len(ruim)}); 'data provável' {len(prov)}; dia do ogol/ESPN {len(ogol)}; "
          f"clube 2x no dia {len(dA)} -> {len(dN)}")
    for j in ruim[:5]:
        print(f"   !! {j['temporada']} {j['data']} {j['mandante']} x {j['visitante']} | {j['observacao'][:160]}")
    for k, v in novos.items():
        print(f"   NOVO 2x no dia {k}: " + " / ".join(f"{j['mandante']} x {j['visitante']} ({j['fonte_id']}; {j['observacao'][:90]})" for j in v))
    for j in prov:
        T["prov_" + s] += 1
    if prov and s in ("aru-1",):
        for j in prov[:30]:
            print(f"   aru prov: {j['temporada']} {j['data'] or '-'} {j['mandante']} x {j['visitante']} {j['fonte_id']} | {j['observacao'][:170]}")
print(dict(T))
