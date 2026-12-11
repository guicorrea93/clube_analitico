"""RC5/T3: compara, por competição e temporada, os jogos com 'clube com 2+ jogos na mesma data' no banco atual
(mesma consulta do revisao/tela/datas_repetidas.py) com o pacote da coleta (data/coleta/<slug>/pacote/partidas.csv).
Se o pacote tem o mesmo número de jogos, o erro vem do pacote (coleta); se o banco tem mais, a carga criou.
Uso: python -I revisao/RC5/T3/datas_pacote.py > revisao/RC5/T3/datas_pacote.txt"""
import csv, os, sqlite3, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
linhas = [l.rstrip("\n").split("\t") for l in open("revisao/RC5/T3/datas_repetidas_atual.txt", encoding="utf-8", errors="replace")]
cache = {}
def pacote(slug):
    if slug in cache: return cache[slug]
    f = f"data/coleta/{slug}/pacote/partidas.csv"
    d = None
    if os.path.exists(f):
        d = defaultdict(list)
        for r in csv.DictReader(open(f, encoding="utf-8")):
            if r["data"]: d[r["temporada"]].append(r)
    cache[slug] = d
    return d
def conta(jogos, k_data, k_m, k_v, k_id):
    pares = defaultdict(set)
    for j in jogos:
        for cl in (j[k_m], j[k_v]):
            pares[(j[k_data], cl)].add(j[k_id])
    ids = set()
    for s in pares.values():
        if len(s) > 1: ids |= s
    return len(ids)
for p in linhas:
    slug, temp, n = p[0], p[1], int(p[2])
    d = pacote(slug)
    if d is None:
        print(f"{slug}\t{temp}\tbanco {n}\tpacote: (sem pacote de coleta)")
        continue
    js = d.get(temp)
    if js is None:
        print(f"{slug}\t{temp}\tbanco {n}\tpacote: temporada não achada")
        continue
    m = conta(js, "data", "mandante", "visitante", "id")
    print(f"{slug}\t{temp}\tbanco {n}\tpacote {m}\t{'IGUAL' if m == n else 'DIFERENTE'}")
