"""BR17: para cada edição em que o 3º mudou (6121ddd97 -> fa589a5a9), as fases que o 3º de antes e o de agora jogaram,
pontos, jogos e pontos por jogo. Uso: python revisao/RC6/BR17/terceiros.py <pasta>"""
import csv, sys, collections, os
sys.stdout.reconfigure(encoding="utf-8")
R = sys.argv[1]
def ler(rev, slug, f):
    return list(csv.DictReader(open(os.path.join(R, rev, slug, f), encoding="utf-8")))
for slug in ["bra-rn-1", "bra-pb-1", "bra-ma-1"]:
    c0 = collections.defaultdict(dict); c1 = collections.defaultdict(dict)
    for r in ler("6121ddd97", slug, "classificacao_final.csv"): c0[r["temporada"]][int(r["posicao"])] = r
    for r in ler("fa589a5a9", slug, "classificacao_final.csv"): c1[r["temporada"]][int(r["posicao"])] = r
    P = collections.defaultdict(list)
    for p in ler("fa589a5a9", slug, "partidas.csv"): P[p["temporada"]].append(p)
    for t in sorted(c1):
        a, b = c0[t].get(3), c1[t].get(3)
        if not a or not b or a["clube"] == b["clube"]:
            continue
        def fases(cl):
            fs = []
            for p in P[t]:
                if cl in (p["mandante"], p["visitante"]) and p["fase"] not in fs:
                    fs.append(p["fase"])
            return fs[-3:]
        def lin(r):
            j = int(r["jogos"]) or 1
            return f"{r['clube']} {r['jogos']}J {r['pontos']}pts ppj {int(r['pontos'])/j:.2f} fases {fases(r['clube'])}"
        print(f"{slug} {t}: 3º antes {lin(a)} || agora {lin(b)}")
