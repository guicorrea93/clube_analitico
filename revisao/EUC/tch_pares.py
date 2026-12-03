"""tch-1: linhas da tabela da RSSSF casadas com o clube errado (casamento pela posição com a Wikipédia)."""
import csv
from collections import defaultdict
T = defaultdict(list)
for r in csv.DictReader(open("data/coleta/" + (__import__("sys").argv[1] if len(__import__("sys").argv)>1 else "tch-1") + "/pacote/tabelas_publicadas.csv", encoding="utf-8")):
    T[r["temporada"]].append(r)
num = lambda r: tuple(r[k] for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos"))
n = 0
for t, rs in T.items():
    wiki = {r["clube"]: num(r) for r in rs if "wikipedia" in r["fonte"]}
    porn = defaultdict(list)
    for r in rs:
        if "wikipedia" in r["fonte"]: porn[num(r)].append(r["clube"])
    for r in rs:
        if "rsssf" in r["fonte"] and r["clube"] in wiki and wiki[r["clube"]] != num(r):
            outros = porn.get(num(r), [])
            if outros and r["clube"] not in outros:
                n += 1
                print(t, f"RSSSF '{r['nome_fonte']}' (pos {r['posicao']}) casado com {r['clube']}; os números são de {outros}")
print("casamentos trocados:", n)
