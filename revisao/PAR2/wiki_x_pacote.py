"""Revisão PAR2: jogos da Wikipédia es (páginas da coleta, lidas pelo leitor da coleta, só leitura) x pacote (RSSSF) em 2002,
2003, 2009 e 2010, anos em que o pacote tomou os jogos da RSSSF. Compara placar e data por par (mandante, visitante) e turno."""
import csv, sys
from collections import defaultdict
sys.path.insert(0, "coleta/par-2"); sys.path.insert(0, "coleta/comum-sulamerica")
sys.stdout.reconfigure(encoding="utf-8")
import wikipedia_jogos
from clubes_par2 import clube
P = defaultdict(list)
for r in csv.DictReader(open("data/coleta/par-2/pacote/partidas.csv", encoding="utf-8")):
    P[r["temporada"]].append(r)
tot = iguais = datas_ok = datas_n = 0
for ano in sys.argv[1:]:
    ws = wikipedia_jogos.jogos(ano)
    pk = defaultdict(list)
    for r in P[ano]: pk[(r["mandante"], r["visitante"])].append(r)
    for j in ws:
        A = {"Club Sportivo 2 de Mayo": "2 de Mayo", "Silvio Pettirosi": "Silvio Pettirossi"}
        m, v = A.get(j.mandante) or clube(j.mandante, int(ano)), A.get(j.visitante) or clube(j.visitante, int(ano))
        cand = pk.get((m, v)) or []
        if not cand:
            inv = pk.get((v, m)) or []
            print(ano, "SEM PAR no pacote", j.mandante, j.visitante, j.gm, j.gv, j.data, "(invertido existe)" if inv else ""); continue
        r = min(cand, key=lambda r: (r["data"] != (j.data or ""), abs(int(r["rodada"] or 0) - (j.rodada or 0))))
        tot += 1
        gp = (int(r["gols_mandante"]) if r["gols_mandante"] else None, int(r["gols_visitante"]) if r["gols_visitante"] else None)
        if gp == (j.gm, j.gv): iguais += 1
        else: print(ano, "PLACAR", m, "x", v, "pacote", gp, r["data"], "| wiki", (j.gm, j.gv), j.data, j.texto)
        if j.data and r["data"]:
            datas_n += 1
            if j.data == r["data"]: datas_ok += 1
            else: print(ano, "DATA", m, "x", v, "pacote", r["data"], "| wiki", j.data)
print(f"comparados {tot}; placar igual {iguais}; datas comparadas {datas_n}, iguais {datas_ok}")
