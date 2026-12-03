"""Revisão SAB (arg-2): jogos do pacote ligados a um jogo da ESPN de OUTROS clubes.

Para cada jogo com "espn:<id>" no fonte_id, compara os nomes da ESPN com o nome ESPN principal de cada clube (o o clube do pacote que mais vezes recebeu aquele código ESPN). Lista os casos em que um dos lados não bate. Uso: python -I revisao/SAB/espn_trocado.py
"""
import csv, glob, json, re, sys, collections
sys.stdout.reconfigure(encoding="utf-8")

esp = {}
for f in glob.glob("data/coleta/arg-2/espn/arg.2_*.json"):
    for g in json.load(open(f, encoding="utf-8")):
        esp[g["id"]] = g
jogos = [r for r in csv.DictReader(open("data/coleta/arg-2/pacote/partidas.csv", encoding="utf-8"))]
votos = collections.defaultdict(collections.Counter)   # id ESPN do clube -> clube do pacote
lig = []
for r in jogos:
    m = re.search(r"espn:(\d+)", r["fonte_id"])
    if m and m.group(1) in esp:
        g = esp[m.group(1)]
        votos[g["mandante_id"]][r["mandante"]] += 1
        votos[g["visitante_id"]][r["visitante"]] += 1
        lig.append((r, g))
dono = {i: c.most_common(1)[0][0] for i, c in votos.items()}
ruins = []
for r, g in lig:
    if dono[g["mandante_id"]] != r["mandante"] or dono[g["visitante_id"]] != r["visitante"]:
        ruins.append((r["temporada"], r["data"], r["mandante"], r["gols_mandante"], r["gols_visitante"], r["visitante"],
                      g["data_hora"][:10], g["mandante"], g["gols_mandante"], g["gols_visitante"], g["visitante"], g["id"]))
for x in ruins:
    print("{} {} {} {}-{} {}  <- ESPN {} {} {}-{} {} (id {})".format(*x))
print(f"total: {len(lig)} jogos ligados à ESPN; {len(ruins)} com clube que não bate")
