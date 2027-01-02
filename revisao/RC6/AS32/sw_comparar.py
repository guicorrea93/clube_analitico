"""AS32 (02/01/2027): jogos de uma página de resultados do Soccerway (cache da revisão) x partidas do pacote.
Uso: python -I revisao/RC6/AS32/sw_comparar.py <html> <slug> <commit> <temporada> <mapa nome_sw=clube;...>"""
import csv, io, re, subprocess, sys, datetime
from collections import Counter
html, slug, c, t, mapa = sys.argv[1:6]
M = dict(x.split("=", 1) for x in mapa.split(";") if x)
txt = open(html, encoding="utf-8", errors="replace").read()
jogos = []  # AE = mandante, AF = visitante, AG/AH = gols
for rec in txt.split("~AA\u00f7")[1:]:
    f = dict(re.findall(r"([A-Z]{2,3})\u00f7([^\u00ac]*)", rec))
    if "AE" in f and "AF" in f and "AG" in f:
        d = datetime.datetime.utcfromtimestamp(int(f["AD"])) + datetime.timedelta(hours=2)
        jogos.append((M.get(f["AE"], f["AE"]), M.get(f["AF"], f["AF"]), f["AG"], f["AH"], d.date().isoformat(), f.get("ER", "")))
jogos = list(dict.fromkeys(jogos))
R = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
P = [p for p in csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/partidas.csv"],
                                                          capture_output=True, cwd=R).stdout.decode())) if p["temporada"] == t]
idx = {(p["mandante"], p["visitante"]): p for p in P}
nomes = Counter()
ig = difp = difd = falta = 0
for (m, v, gm, gv, d, er) in jogos:
    p = idx.get((m, v))
    if not p:
        falta += 1; nomes[(m, v)] += 1; continue
    if (p["gols_mandante"], p["gols_visitante"]) != (gm, gv):
        difp += 1; print("placar", p["id"], m, v, p["gols_mandante"], p["gols_visitante"], "sw", gm, gv)
    elif p["data"] != d:
        difd += 1; print("data", p["id"], m, v, p["data"], "sw", d, er)
    else:
        ig += 1
print(f"soccerway {len(jogos)} jogos; pacote {len(P)}; iguais {ig}; placar dif {difp}; data dif {difd}; sem par {falta}")
for k in list(nomes)[:10]:
    print("  sem par:", k)
