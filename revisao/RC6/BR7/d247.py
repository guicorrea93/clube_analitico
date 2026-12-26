"""BR7: D-247 (26/12) — eliminados na mesma fase de grupos de tamanhos diferentes: a ordem do pacote (pontos crus) muda
com pontos por jogo? Só leitura; mostra as edições onde mudaria."""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
for s in ["bra-df-1", "bra-ms-1", "bra-rr-1", "bra-ro-1"]:
    P = list(csv.DictReader(open(f"data/coleta/{s}/pacote/partidas.csv", encoding="utf-8")))
    C = list(csv.DictReader(open(f"data/coleta/{s}/pacote/classificacao_final.csv", encoding="utf-8")))
    F = defaultdict(list)
    for r in csv.DictReader(open(f"data/coleta/{s}/pacote/fases.csv", encoding="utf-8")):
        F[r["temporada"]].append(r["fase"])
    grupos = defaultdict(lambda: defaultdict(set))
    ultima = defaultdict(dict)
    for r in P:
        t = r["temporada"]
        for c in (r["mandante"], r["visitante"]):
            fo = F[t].index(r["fase"]) if r["fase"] in F[t] else -1
            if fo >= ultima[t].get(c, (-1, ""))[0]:
                ultima[t][c] = (fo, r["fase"])
        if r["grupo"]:
            grupos[(t, r["fase"])][r["grupo"]] |= {r["mandante"], r["visitante"]}
    for (t, fase), gs in grupos.items():
        if len({len(v) for v in gs.values()}) < 2:
            continue
        elim = [c for c in C if c["temporada"] == t and ultima[t].get(c["clube"], (0, ""))[1] == fase]
        if len(elim) < 2:
            continue
        cru = [c["clube"] for c in sorted(elim, key=lambda c: int(c["posicao"]) if c["posicao"].isdigit() else 999)]
        ppj = [c["clube"] for c in sorted(elim, key=lambda c: (-(int(c["pontos"]) / max(1, int(c["jogos"]))), int(c["posicao"]) if c["posicao"].isdigit() else 999))]
        if cru != ppj:
            print(s, t, fase, {g: len(v) for g, v in gs.items()}, "\n   pacote:", [(c, next(x["pontos"] + "/" + x["jogos"] for x in elim if x["clube"] == c)) for c in cru],
                  "\n   ppj:   ", ppj)
