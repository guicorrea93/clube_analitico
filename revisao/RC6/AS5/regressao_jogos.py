"""RC6/AS5: jogos chn-1, eaf5088ad x atual, casados por temporada + par de clubes sem mando (não pelo id)."""
import csv, io, subprocess, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
def rows(txt): return list(csv.DictReader(io.StringIO(txt)))
a = rows(subprocess.run(["git", "show", "eaf5088ad:data/coleta/chn-1/pacote/partidas.csv"], capture_output=True).stdout.decode("utf-8"))
b = rows(open("data/coleta/chn-1/pacote/partidas.csv", encoding="utf-8").read())
def grp(l):
    g = collections.defaultdict(list)
    for j in l:
        if j["temporada"] >= "1994":
            g[(j["temporada"], j["fase"], frozenset((j["mandante"], j["visitante"])))].append(j)
    return g
ga, gb = grp(a), grp(b)
def sig(j): return (j["data"], j["mandante"], j["gols_mandante"], j["gols_visitante"])
cont = collections.Counter(); linhas = []
for k in sorted(set(ga) | set(gb), key=str):
    x, y = ga.get(k, []), gb.get(k, [])
    if len(x) != len(y):
        cont["nº de jogos do par mudou"] += 1; linhas.append(f"NUM {k[0]} {sorted(k[2])}: {[sig(j) for j in x]} -> {[sig(j) for j in y]}"); continue
    sx, sy = sorted(map(sig, x)), sorted(map(sig, y))
    if sx == sy: continue
    # classificar: mesmo placar/mando com data diferente, mando trocado, placar
    rx, ry = set(sx) - set(sy), set(sy) - set(sx)
    for o in sorted(rx):
        n = min(ry, key=lambda r: (r[0] != o[0]) + (r[1] != o[1]) * 2 + (r[2:] != o[2:]) * 4) if ry else None
        tipo = []
        if n is None: tipo = ["sumiu"]
        else:
            if n[0] != o[0]: tipo.append("data")
            if n[1] != o[1]: tipo.append("mando")
            if (n[1] == o[1] and n[2:] != o[2:]) or (n[1] != o[1] and n[2:] != o[2:][::-1]): tipo.append("placar")
            ry.discard(n)
        cont["+".join(tipo)] += 1
        linhas.append(f"{'+'.join(tipo)} {k[0]}: {o} -> {n}")
print(dict(cont))
for l in linhas: print(" ", l)
print("1951-1993 no atual:", sum(1 for j in b if j["temporada"] < "1994"), "jogos")
