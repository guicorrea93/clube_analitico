"""Revisão ARG3: para cada edição com jogos, campeão e vice do pacote x 2º/3º da classificação, finalistas da "Final" e
do "Reducido: final", e o vice/3º da Wikipédia es (lista "Tercera categoría del fútbol argentino").
Uso (na raiz): python -I revisao/ARG3/podio.py > revisao/ARG3/podio_saida.txt"""
import csv, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/arg-3/pacote/"
L = lambda f: list(csv.DictReader(open(P + f, encoding="utf-8")))
ed = L("edicoes.csv")
js = defaultdict(list)
for j in L("partidas.csv"):
    js[j["temporada"]].append(j)
cf = defaultdict(list)
for r in L("classificacao_final.csv"):
    cf[r["temporada"]].append(r)
es = {}
for ln in open("revisao/ARG3/es_tercera_saida.txt", encoding="utf-8"):
    p = ln.rstrip("\n").split("\t")
    if len(p) == 3 and p[1].startswith("es:"):
        es[p[0]] = p[1]


def serie(jogos):
    """vencedor e perdedor de uma série (soma dos gols; pênaltis no último jogo)."""
    if not jogos:
        return None
    g = defaultdict(int)
    for j in jogos:
        if j["gols_mandante"] == "":
            continue
        g[j["mandante"]] += int(j["gols_mandante"]); g[j["visitante"]] += int(j["gols_visitante"])
    cl = list(g)
    if len(cl) != 2:
        return ("?", cl)
    a, b = cl
    if g[a] == g[b]:
        u = jogos[-1]
        if u["penaltis_mandante"]:
            pm, pv = int(u["penaltis_mandante"]), int(u["penaltis_visitante"])
            w = u["mandante"] if pm > pv else u["visitante"]
            return (w, b if w == a else a, f"{g[a]}-{g[b]} pên {pm}-{pv}")
        return ("empate", cl, f"{g[a]}-{g[b]}")
    w = a if g[a] > g[b] else b
    return (w, b if w == a else a, f"{g[a]}-{g[b]}")


for e in ed:
    t = e["temporada"]
    if not js[t]:
        continue
    fs = defaultdict(list)
    for j in js[t]:
        fs[j["fase"]].append(j)
    c = cf[t]
    seg = c[1]["clube"] if len(c) > 1 else ""
    ter = c[2]["clube"] if len(c) > 2 else ""
    fin = serie(fs.get("Final", []))
    red = serie(fs.get("Reducido: final", []))
    prom = [f for f in fs if f.startswith("Desempate da promoção")]
    pr = serie(fs[prom[0]]) if prom else None
    print(f"{t}\tcampeão {e['campeao']} | vice {e['vice']} | 2º tab {seg} | 3º tab {ter}\tFinal: {fin}\tRed. final: {red}\tPromoção: {pr}\t{es.get(t, '')}")
