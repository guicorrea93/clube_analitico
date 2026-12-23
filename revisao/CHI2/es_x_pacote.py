"""Jogos das páginas da Wikipédia es de 1952 a 2011 (cache da coleta; nesses anos a coleta usou só a ficha, a base dos jogos
é a RSSSF) lidos com o leitor da própria coleta (coleta/chi-2/wikipedia_jogos.py, só importado) x jogos do pacote: placar e
data. Casa pelo par mandante x visitante na mesma temporada (havendo mais de um, a data mais próxima ou a mesma ordem).
Uso (na raiz): python -I revisao/CHI2/es_x_pacote.py > revisao/CHI2/es_x_pacote_saida.txt"""
import csv, sys, datetime
from collections import Counter, defaultdict
sys.path.insert(0, "coleta/chi-2"); sys.path.insert(0, "coleta/comum-sulamerica")
sys.stdout.reconfigure(encoding="utf-8")
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import wikipedia_jogos as wj
from clubes_chi2 import clube
P = "data/coleta/chi-2/pacote/"
pac = defaultdict(list)
for j in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")): pac[j["temporada"]].append(j)
TOT = Counter(); porano = {}
dif_out = []
for ano in list(range(1952, 1984)) + list(range(1996, 2012)):
    chaves = ["1997-A", "1997-C"] if ano == 1997 else [str(ano)]
    for ch in chaves:
        temp = {"1997-A": "1997 Apertura", "1997-C": "1997 Clausura"}.get(ch, ch)
        try:
            with contextlib.redirect_stdout(io.StringIO()): es = wj.jogos(ch)
        except Exception as ex: print(temp, "erro", ex); continue
        if not es: continue
        idx = defaultdict(list)
        for j in pac[temp]: idx[(j["mandante"], j["visitante"])].append(j)
        c = Counter()
        for g in es:
            if g.gm is None: continue
            m, v = clube(g.mandante, ano) or g.mandante, clube(g.visitante, ano) or g.visitante
            cand = idx.get((m, v))
            if not cand: c["sem par"] += 1; continue
            if g.data and any(x["data"] for x in cand):
                x = min(cand, key=lambda x: abs((datetime.date.fromisoformat(x["data"]) - datetime.date.fromisoformat(g.data)).days) if x["data"] else 9999)
            else: x = cand[0]
            if x["gols_mandante"] == "": c["pacote sem placar"] += 1; continue
            okp = (int(x["gols_mandante"]), int(x["gols_visitante"])) == (g.gm, g.gv)
            c["placar igual" if okp else "placar diferente"] += 1
            if g.data and x["data"]:
                dd = abs((datetime.date.fromisoformat(x["data"]) - datetime.date.fromisoformat(g.data)).days)
                c["data igual" if dd == 0 else "data ±1" if dd == 1 else "data diferente"] += 1
            if not okp: dif_out.append(f"{temp}\t{x['fase']}\t{x['data']}\t{m} {x['gols_mandante']}-{x['gols_visitante']} {v}\tes: {g.data} {g.gm}-{g.gv} ({g.secao[:40]})")
        porano[temp] = (len(es), len(pac[temp]), dict(c)); TOT.update(c)
for t, (a, b, c) in porano.items(): print(f"{t}: es {a} jogos lidos, pacote {b}; {c}")
print("TOTAL", dict(TOT))
print("\n".join(dif_out))
