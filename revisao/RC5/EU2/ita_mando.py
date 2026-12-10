# RC4-005 (RC5): confere o mando do jogo de volta do ita-1 antigo (1898-1929) contra as linhas de calendário de dois lados
# da it.wikipedia ("| 4 ott. || 0-16 ||Acqui-Genoa|| 0-12 || 8 nov."): a ida é X a-b Y; a volta é Y d-c X.
# Sem depender de nomes: procura no pacote da temporada um jogo com placar a-b e outro entre os mesmos dois clubes com o
# mando invertido e placar d-c ("certo"), ou com o mesmo mando e placar c-d ("invertido").
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, re, collections
from pathlib import Path
P = collections.defaultdict(list)
for r in csv.DictReader(open("data/coleta/ita-1/pacote/partidas.csv", encoding="utf-8")):
    if r["temporada"] < "1929":
        P[r["temporada"][:4]].append((r["mandante"], r["visitante"], int(r["gols_mandante"] or -1), int(r["gols_visitante"] or -1), r["temporada"]))
LIN = re.compile(r"\|\|\s*(\d+)\s*[-–]\s*(\d+)\s*\|\|\s*([^|]+?[-–][^|]+?)\s*\|\|\s*(\d+)\s*[-–]\s*(\d+)\s*\|\|")
res = collections.Counter(); exs = collections.defaultdict(list)
for f in sorted(Path("data/coleta/ita-1/wikipedia-it-antigo").glob("*.wiki")):
    m = re.search(r"(\d{4})", f.name)
    if not m or "Albo" in f.name:
        continue
    ano = m.group(1)
    jogos = P.get(ano, [])
    for l in f.read_text(encoding="utf-8").split("\n"):
        for a, b, par, c, d in LIN.findall(l):
            a, b, c, d = int(a), int(b), int(c), int(d)
            if (a, b) == (b, a) and (c, d) == (d, c) and a == c:   # 1-1 e 1-1: não decide
                res["ambíguo"] += 1; continue
            achou = None
            for x in jogos:
                if (x[2], x[3]) != (a, b):
                    continue
                cert = [y for y in jogos if (y[0], y[1]) == (x[1], x[0]) and (y[2], y[3]) == (d, c)]
                inv = [y for y in jogos if y is not x and (y[0], y[1]) == (x[0], x[1]) and (y[2], y[3]) == (c, d)]
                if cert:
                    achou = "certo"; break
                if inv:
                    achou = "invertido"; exs["invertido"].append(f"{x[4]}: {par} ida {a}-{b}, volta {c}-{d} | pacote {x[0]} x {x[1]} {a}-{b} e {inv[0][0]} x {inv[0][1]} {c}-{d}")
            res[achou or "não achado"] += 1
            if not achou:
                exs["não achado"].append(f"{f.stem}: {par} {a}-{b} / {c}-{d}")
print(dict(res))
for e in exs["invertido"][:40]: print("INVERTIDO", e)
print("não achados (amostra):", exs["não achado"][:15])
