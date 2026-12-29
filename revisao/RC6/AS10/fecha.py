# AS10 (29/12): tabelas publicadas x jogos do pacote, por temporada e grupo (1951-1993). Uso: python -I fecha.py <dir>
import csv, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
D = sys.argv[1]
P = [p for p in csv.DictReader(open(f"{D}/partidas.csv", encoding="utf-8", newline="")) if p["temporada"][:4] <= "1993"]
T = [t for t in csv.DictReader(open(f"{D}/tabelas_publicadas.csv", encoding="utf-8", newline="")) if t["temporada"][:4] <= "1993"]
cols = list(T[0].keys()); print(cols)
calc = collections.defaultdict(lambda: [0, 0, 0, 0, 0, 0])
for p in P:
    if p["gols_mandante"] == "": continue
    gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
    for c, a, b in ((p["mandante"], gm, gv), (p["visitante"], gv, gm)):
        x = calc[(p["temporada"], p["grupo"], c)]; x[0] += 1; x[1 + (0 if a > b else 1 if a == b else 2)] += 1; x[4] += a; x[5] += b
grupos = collections.defaultdict(list)
for t in T: grupos[(t["temporada"], t["grupo"])].append(t)
nao = 0
for (tp, g), linhas in sorted(grupos.items()):
    ruins = []
    for t in linhas:
        c = t[cols[5]]
        pub = [t[k] for k in cols[6:12]]
        cc = calc.get((tp, g, c))
        if cc is None:
            if any(p["temporada"] == tp and p["grupo"] == g for p in P): ruins.append(f"{c}: sem jogos")
            continue
        if [str(v) for v in cc] != pub: ruins.append(f"{c}: pub {pub} jogos {cc}")
    if ruins: nao += 1; print(tp, g, "|", "; ".join(ruins))
print("grupos que não fecham:", nao)
