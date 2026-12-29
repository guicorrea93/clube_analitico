"""AS11: nomes de autores que só diferem por apóstrofo/aspas/parênteses (mesmo clube), no pacote dado.
uso: python -I apostrofo.py <pasta_pacote>"""
import csv, sys, collections, re
sys.stdout.reconfigure(encoding="utf-8")
P = sys.argv[1]
js = {j["id"]: j["temporada"] for j in csv.DictReader(open(P + "/partidas.csv", encoding="utf-8"))}
c = collections.defaultdict(lambda: collections.defaultdict(set))
n = collections.Counter()
for g in csv.DictReader(open(P + "/gols.csv", encoding="utf-8")):
    k = re.sub(r"['\"()’“”]", "", g["jogador"]).replace("  ", " ").strip().lower()
    c[(g["clube"], k)][g["jogador"]].add(js[g["partida_id"]]); n[(g["clube"], g["jogador"])] += 1
tot = 0
for (cl, k), d in sorted(c.items()):
    if len(d) > 1:
        tot += 1
        print(cl, "|", " ~ ".join(f"{x!r} ({n[(cl, x)]}; {','.join(sorted(t))})" for x, t in d.items()))
print("grupos:", tot)
