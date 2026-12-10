# ita-1 antigo: jogos que tinham data no pacote de 03/12 e estão sem data agora (casando par sem ordem de mando + placar)
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, io, subprocess, collections
old = list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", "fd10782e:data/coleta/ita-1/pacote/partidas.csv"], capture_output=True).stdout.decode("utf-8"))))
new = list(csv.DictReader(open("data/coleta/ita-1/pacote/partidas.csv", encoding="utf-8")))
def k(r):
    a = (r["mandante"], int(r["gols_mandante"] or -1)); b = (r["visitante"], int(r["gols_visitante"] or -1))
    return (r["temporada"],) + tuple(sorted([a, b]))
O = collections.defaultdict(list)
for r in old:
    if r["temporada"] < "1929": O[k(r)].append(r)
for t in sorted({r["temporada"] for r in new if r["temporada"] < "1929"}):
    perd = []
    for r in new:
        if r["temporada"] == t and not r["data"]:
            ds = [x["data"] for x in O.get(k(r), []) if x["data"]]
            if ds: perd.append(f"{r['mandante']} x {r['visitante']} {r['gols_mandante']}-{r['gols_visitante']} [{r['fase']}] antes: {ds}")
    vaz = sum(1 for r in new if r["temporada"] == t and not r["data"])
    if vaz:
        print(f"{t}: {vaz} sem data agora; {len(perd)} tinham data em 03/12")
        for p in perd: print("    ", p)
