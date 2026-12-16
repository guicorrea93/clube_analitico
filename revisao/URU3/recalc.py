"""uru-3: classificação do pacote x a soma dos jogos (com e sem as fases "Desempate"); conta os W.O. sem placar
("pontos para X", placar em campo na observação) como jogo. Mostra só as linhas que diferem. Uso: python -I revisao/URU3/recalc.py"""
import csv, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/uru-3/pacote/"
L = lambda f: list(csv.DictReader(open(P + f, encoding="utf-8")))
cf = defaultdict(list)
for r in L("classificacao_final.csv"): cf[r["temporada"]].append(r)
js = defaultdict(list)
for r in L("partidas.csv"): js[r["temporada"]].append(r)
def soma(jogos):
    s = defaultdict(lambda: [0] * 6)
    for j in jogos:
        m, v = j["mandante"], j["visitante"]
        if j["gols_mandante"] != "":
            gm, gv = int(j["gols_mandante"]), int(j["gols_visitante"])
            res = None
        else:
            o = re.search(r"pontos para o (.+?) \(decis", j["observacao"]); c = re.search(r"placar em campo (\d+)-(\d+)", j["observacao"])
            if not o: continue
            gm, gv = (int(c.group(1)), int(c.group(2))) if c else (0, 0)
            res = "m" if o.group(1) == m else "v"
        for a, ga, gb, lado in ((m, gm, gv, "m"), (v, gv, gm, "v")):
            x = s[a]; x[0] += 1
            if res: x[1 if res == lado else 3] += 1
            else: x[1] += ga > gb; x[2] += ga == gb; x[3] += ga < gb
            x[4] += ga; x[5] += gb
    return s
for t, rs in cf.items():
    if not js[t]: continue
    sem = soma([j for j in js[t] if not j["fase"].startswith("Desempate")]); com = soma(js[t])
    for r in rs:
        got = [int(r[k] or 0) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra")]
        a, b = sem.get(r["clube"], [0]*6), com.get(r["clube"], [0]*6)
        if got != a:
            print(f"{t}\t{r['posicao']}\t{r['clube']}\tpacote {got}\tsem desempates {a}\t{'= com desempates (RC5-137)' if got == b else ''}")
