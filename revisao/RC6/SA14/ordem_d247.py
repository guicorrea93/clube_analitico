"""RC6 / SA14: para cada edição cuja ordem da classificação mudou entre c91955e24 e 95cd0159e, mostra os clubes que trocaram
de lugar com a fase mais alta jogada (pela ordem do fases.csv), o grupo e o tamanho do grupo na 1ª fase, J e pontos, e
pontos por jogo; diz se a troca cabe na D-247/D-263 (mesma fase alcançada e grupos de tamanhos diferentes) ou não.
Uso: python -I ordem_d247.py <dir_base> <dir_novo> <slug> [temporada...]. Só leitura."""
import csv, os, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
B, N, s = sys.argv[1:4]
so = set(sys.argv[4:])


def ler(d, a):
    p = os.path.join(d, s, a)
    return list(csv.DictReader(open(p, encoding="utf-8"))) if os.path.exists(p) else []


cb = defaultdict(list); cn = defaultdict(list)
for r in ler(B, "classificacao_final.csv"): cb[r["temporada"]].append(r)
for r in ler(N, "classificacao_final.csv"): cn[r["temporada"]].append(r)
pj = defaultdict(list)
for p in ler(N, "partidas.csv"): pj[p["temporada"]].append(p)
fo = defaultdict(dict)
for f in ler(N, "fases.csv"): fo[f["temporada"]][f["fase"]] = (int(f["ordem"] or 0), f["tipo"])
tp = defaultdict(list)
for t in ler(N, "tabelas_publicadas.csv"): tp[t["temporada"]].append(t)

for t in sorted(cn, key=lambda x: (x[:4], x)):
    if so and t not in so: continue
    oa = [r["clube"] for r in sorted(cb[t], key=lambda r: int(r["posicao"]))]
    on = sorted(cn[t], key=lambda r: int(r["posicao"]))
    if oa == [r["clube"] for r in on]: continue
    js = pj[t]
    fase_cl = defaultdict(set); grupo_cl = {}; tam = defaultdict(lambda: defaultdict(set))
    for p in js:
        for c in (p["mandante"], p["visitante"]):
            fase_cl[c].add(p["fase"])
        if p["grupo"]:
            tam[p["fase"]][p["grupo"]] |= {p["mandante"], p["visitante"]}
            grupo_cl.setdefault((p["fase"], p["mandante"]), p["grupo"]); grupo_cl.setdefault((p["fase"], p["visitante"]), p["grupo"])
    tams = {f: {g: len(cs) for g, cs in gs.items()} for f, gs in tam.items()}
    desig = {f: len(set(v.values())) > 1 for f, v in tams.items() if len(v) >= 2}
    print(f"\n[{s} {t}] fases: " + "; ".join(f"{f}({o},{tp_})" for f, (o, tp_) in sorted(fo[t].items(), key=lambda x: x[1][0])))
    print("   grupos (tamanho): " + "; ".join(f"{f}: {v}" for f, v in tams.items()) + f"  desiguais: {desig}")
    pa = {c: i + 1 for i, c in enumerate(oa)}
    for r in on:
        c = r["clube"]
        if pa.get(c) == int(r["posicao"]): continue
        fs = sorted(fase_cl[c], key=lambda f: fo[t].get(f, (0,))[0])
        alta = fs[-1] if fs else "-"
        g1 = [f"{f}:{grupo_cl.get((f, c))}" for f in fs if grupo_cl.get((f, c))]
        J = int(r["jogos"] or 0); P = int(r["pontos"] or 0)
        print(f"   {pa.get(c)}->{r['posicao']} {c}: J{J} P{P} ppj={P/J if J else 0:.3f} saldo {int(r['gols_pro'] or 0)-int(r['gols_contra'] or 0)} | "
              f"fase alta {alta!r} | grupos {g1} | sit {r['situacao']!r}")
