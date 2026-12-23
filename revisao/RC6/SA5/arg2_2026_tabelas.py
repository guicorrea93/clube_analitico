"""RC6/SA5 (ARG2-013): tabelas das zonas de 2026 calculadas pelos jogos do pacote x tabelas_publicadas (Wikipédia es),
e a final/reducido. Só leitura."""
import csv
from collections import defaultdict
P = "data/coleta/arg-2/pacote/"
pub = [r for r in csv.DictReader(open(P + "tabelas_publicadas.csv", encoding="utf-8")) if r["temporada"] == "2026"]
grupo = {r["clube"]: r["grupo"] for r in pub}
t = defaultdict(lambda: [0] * 7)
for p in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")):
    if p["temporada"] != "2026":
        continue
    if p["fase"] != "Primeira fase":
        print(p["data"], p["fase"], p["mandante"], p["gols_mandante"], p["gols_visitante"], p["visitante"],
              p["penaltis_mandante"], p["penaltis_visitante"])
        continue
    gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
    for c, a, b in ((p["mandante"], gm, gv), (p["visitante"], gv, gm)):
        x = t[c]
        x[0] += 1; x[4] += a; x[5] += b
        if a > b: x[1] += 1; x[6] += 3
        elif a == b: x[2] += 1; x[6] += 1
        else: x[3] += 1
dif = 0
for r in pub:
    x = t[r["clube"]]
    y = [int(r[k]) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos")]
    if x != y:
        dif += 1
        print("DIF", r["grupo"], r["posicao"], r["clube"], "jogos", x, "tabela", y)
print(f"tabelas publicadas 2026: {len(pub)} linhas, {dif} diferentes dos jogos")
