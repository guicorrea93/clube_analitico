"""D-02: a classificação segue a fase alcançada (ordem do fases.csv) e, dentro dela, pontos/vitórias/saldo/gols pró? Lista quebras."""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
for s in sys.argv[1:]:
    P = f"data/coleta/{s}/pacote/"
    ordem = defaultdict(dict)
    for f in csv.DictReader(open(P + "fases.csv", encoding="utf-8")): ordem[f["temporada"]][f["fase"]] = int(f["ordem"])
    alc = defaultdict(dict)
    for j in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")):
        o = ordem[j["temporada"]].get(j["fase"], 0)
        for c in (j["mandante"], j["visitante"]): alc[j["temporada"]][c] = max(alc[j["temporada"]].get(c, 0), o)
    cf = defaultdict(list)
    for r in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8")): cf[r["temporada"]].append(r)
    nq = 0
    for t, rs in cf.items():
        rs.sort(key=lambda r: int(r["posicao"]))
        for a, b in zip(rs[2:], rs[3:]):
            fa, fb = alc[t].get(a["clube"], 0), alc[t].get(b["clube"], 0)
            if fb > fa: nq += 1; print(f"  {s} {t}: {b['posicao']} {b['clube']} (fase {fb}) abaixo de {a['posicao']} {a['clube']} (fase {fa})")
            elif fa == fb:
                ka = (int(a["pontos"] or 0), int(a["vitorias"] or 0), int(a["gols_pro"] or 0) - int(a["gols_contra"] or 0), int(a["gols_pro"] or 0))
                kb = (int(b["pontos"] or 0), int(b["vitorias"] or 0), int(b["gols_pro"] or 0) - int(b["gols_contra"] or 0), int(b["gols_pro"] or 0))
                if kb > ka: nq += 1; print(f"  {s} {t}: {b['posicao']} {b['clube']} {kb} acima de {a['posicao']} {a['clube']} {ka} na mesma fase")
    print(s, "quebras:", nq)
