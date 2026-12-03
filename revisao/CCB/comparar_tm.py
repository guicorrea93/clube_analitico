"""Compara jogos do transfermarkt (gesamtspielplan) com o pacote: placar e data.
Casa os nomes pelo voto (mesma data ±3 dias e mesmo placar), depois procura cada jogo pelo par de clubes a até 45 dias.
Uso: python -I revisao/CCB/comparar_tm.py slug arquivo1.html [arquivo2.html ...]"""
import csv, sys
from datetime import date
from collections import Counter, defaultdict
sys.path.insert(0, "revisao/CCB")
from tm_jogos import ler
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]
P = [p for p in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")) if p["data"][:4].isdigit()]
def o(s):
    try: return date.fromisoformat(s).toordinal()
    except Exception: return None
for p in P: p["_o"] = o(p["data"])
P = [p for p in P if p["_o"]]
porpar = defaultdict(list)
for p in P: porpar[(p["mandante"], p["visitante"])].append(p)
tot = Counter(); difs = []
for arq in sys.argv[2:]:
    T = ler(arq)
    voto = defaultdict(Counter)
    for d, a, gm, gv, b, i in T:
        x = o(d)
        for p in P:
            if abs(p["_o"] - x) <= 3 and p["gols_mandante"] == str(gm) and p["gols_visitante"] == str(gv):
                voto[a][p["mandante"]] += 1; voto[b][p["visitante"]] += 1
    mapa = {k: v.most_common(1)[0][0] for k, v in voto.items()}
    for d, a, gm, gv, b, i in T:
        tot["tm"] += 1
        if a not in mapa or b not in mapa: tot["sem nome"] += 1; continue
        x = o(d)
        cands = [p for p in porpar.get((mapa[a], mapa[b]), []) if abs(p["_o"] - x) <= 45]
        if not cands:
            inv = [p for p in porpar.get((mapa[b], mapa[a]), []) if abs(p["_o"] - x) <= 45]
            tot["não achado"] += 1; difs.append((arq[-20:], "não achado", d, a, gm, gv, b, i, "invertido no pacote" if inv else "")); continue
        p = min(cands, key=lambda p: abs(p["_o"] - x))
        tot["casados"] += 1
        sp = (p["gols_mandante"], p["gols_visitante"])
        if sp != (str(gm), str(gv)):
            tot["placar diferente"] += 1; difs.append((arq[-20:], "placar", d, a, gm, gv, b, i, f"pacote {p['temporada']} {p['data']} {p['mandante']} {sp[0]}-{sp[1]} {p['visitante']} ({p['fonte_id']}) {p['observacao']}"))
        elif abs(p["_o"] - x) > 1:
            tot["data diferente"] += 1
            difs.append((arq[-20:], f"data {p['_o']-x:+d}", d, a, gm, gv, b, i, f"pacote {p['temporada']} {p['data']} ({p['fonte_id']})"))
        else: tot["iguais (data ±1)"] += 1
print(slug, dict(tot))
for x in difs: print("  ", *x, sep=" | ")
