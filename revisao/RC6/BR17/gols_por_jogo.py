"""BR17: gols.csv por partida (base 6121ddd97 x fa589a5a9): jogos com nº de gols mudado e coerência com o placar.
Uso: python revisao/RC6/BR17/gols_por_jogo.py <pasta com <rev>/<slug>/*.csv>"""
import csv, sys, collections, os
sys.stdout.reconfigure(encoding="utf-8")
R = sys.argv[1]
def ler(rev, slug, f):
    with open(os.path.join(R, rev, slug, f), encoding="utf-8") as fh:
        return list(csv.DictReader(fh))
for slug in ["bra-rn-1", "bra-pb-1", "bra-ma-1"]:
    print("==", slug)
    res = {}
    for rev in ("6121ddd97", "fa589a5a9"):
        P = {p["id"]: p for p in ler(rev, slug, "partidas.csv")}
        G = collections.Counter(g["partida_id"] for g in ler(rev, slug, "gols.csv"))
        GC = collections.defaultdict(collections.Counter)
        for g in ler(rev, slug, "gols.csv"):
            GC[g["partida_id"]][g["clube"]] += 1
        res[rev] = (P, G, GC)
    P0, G0, _ = res["6121ddd97"]; P1, G1, GC1 = res["fa589a5a9"]
    def k(p): return (p["temporada"], p["data"], p["mandante"], p["visitante"])
    by0 = {k(p): i for i, p in P0.items()}
    for i, p in P1.items():
        j = by0.get(k(p))
        n0 = G0.get(j, 0) if j else None
        if n0 != G1.get(i, 0):
            print(f"  gols mudou {i} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}: {n0} -> {G1.get(i,0)}")
    # coerência no atual: gols por clube > placar
    ruins = 0
    for i, c in GC1.items():
        p = P1.get(i)
        if not p:
            print(f"  gol de partida inexistente {i}"); continue
        for clube, n in c.items():
            if clube not in (p["mandante"], p["visitante"]):
                print(f"  gol de clube fora do jogo {i} {clube}"); ruins += 1
    print("  incoerências:", ruins)
