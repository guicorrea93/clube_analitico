"""BR34: nas edições em que a ordem vem da tabela da página (fonte PAG ou GER) no 518a58421, os clubes postos ACIMA de
outro que chegou a uma fase mais adiantada (a maior ordem de fases.csv entre as fases que jogou; sem as de rebaixamento,
repescagem e desempate, e sem as de turno). É a pista de tabela de fase tomada como final (D-02). Saída: inversoes.txt"""
import csv, io, re, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "revisao/RC6/BR34")
from fontes import show, UFS, BASE, curta  # noqa
NOVO = "518a58421"
FORA = re.compile(r"(?i)rebaix|descenso|repescagem|desempate|turno|relega|extra|classificat")
o = open("revisao/RC6/BR34/inversoes.txt", "w", encoding="utf-8")
tot = defaultdict(int)
for uf in UFS:
    s = f"bra-{uf}-1"
    cf, ps, fs = defaultdict(list), defaultdict(list), defaultdict(dict)
    for l in show(NOVO, f"data/coleta/{s}/pacote/classificacao_final.csv"):
        cf[l["temporada"]].append(l)
    for l in show(NOVO, f"data/coleta/{s}/pacote/partidas.csv"):
        ps[l["temporada"]].append(l)
    for l in show(NOVO, f"data/coleta/{s}/pacote/fases.csv"):
        fs[l["temporada"]][l["fase"]] = int(l["ordem"])
    for t, ls in cf.items():
        f = curta(ls[0]["fonte"])
        if f not in ("PAG", "GER"):
            continue
        tot[f"edições {f}"] += 1
        ls.sort(key=lambda l: int(l["posicao"]))
        alc = defaultdict(int)
        for p in ps[t]:
            if FORA.search(p["fase"]):
                continue
            k = fs[t].get(p["fase"], 0)
            for c in (p["mandante"], p["visitante"]):
                alc[c] = max(alc[c], k)
        top = {l["clube"] for l in ls if l["situacao"] in ("campeao", "vice", "co-campeao", "cocampeao")}
        resto = [l["clube"] for l in ls if l["clube"] not in top]
        inv = [(a, b) for i, a in enumerate(resto) for b in resto[i + 1:] if alc[b] > alc[a]]
        if inv:
            tot[f"com inversão {f}"] += 1
            nomes = {v: k for k, v in fs[t].items()}
            o.write(f"{uf.upper()} {t} ({f}): {len(inv)} pares; ex.: " + "; ".join(
                f"{a} ({nomes.get(alc[a], alc[a])}) acima de {b} ({nomes.get(alc[b], alc[b])})" for a, b in inv[:4]) + "\n")
o.write(f"TOTAL {dict(tot)}\n")
print(dict(tot))
