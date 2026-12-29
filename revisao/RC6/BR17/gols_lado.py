"""BR17: gols por clube contra o placar (gols contra contam para o adversário). Lista jogos em que um lado tem mais gols
registrados do que marcou, no 6121ddd97 e no fa589a5a9. Uso: python revisao/RC6/BR17/gols_lado.py <pasta>"""
import csv, sys, collections, os
sys.stdout.reconfigure(encoding="utf-8")
R = sys.argv[1]
for slug in ["bra-rn-1", "bra-pb-1", "bra-ma-1"]:
    for rev in ("6121ddd97", "fa589a5a9"):
        P = {p["id"]: p for p in csv.DictReader(open(os.path.join(R, rev, slug, "partidas.csv"), encoding="utf-8"))}
        C = collections.defaultdict(collections.Counter)
        for g in csv.DictReader(open(os.path.join(R, rev, slug, "gols.csv"), encoding="utf-8")):
            p = P[g["partida_id"]]
            lado = g["clube"]
            if g["tipo"] == "contra":
                lado = p["visitante"] if lado == p["mandante"] else p["mandante"]
            C[g["partida_id"]][lado] += 1
        ruins = []
        for i, c in C.items():
            p = P[i]
            try:
                gm, gv = int(p["gols_mandante"] or 0), int(p["gols_visitante"] or 0)
            except ValueError:
                continue
            if c[p["mandante"]] > gm or c[p["visitante"]] > gv:
                ruins.append(f"{i} {p['mandante']} {gm}-{gv} {p['visitante']} gols {c[p['mandante']]}-{c[p['visitante']]}")
        print(f"== {slug} {rev}: {len(ruins)}")
        if rev == "fa589a5a9":
            for r in ruins: print("   ", r)
