"""BR30: fases com jogos sem grupo e com grupo na mesma fase (596e7d9d7), nas edições cuja ordem mudou contra o site.
Um clube que jogou só a parte 'sem grupo' parece ter 'pulado o grupo' (isento falso, D-295)."""
import csv, io, subprocess, sys, re
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
SITE = {u: "f0a64d701" for u in UFS}
for u in "am ba ma mg pa rs sc se".split(): SITE[u] = "6121ddd97"
SITE["rn"] = "dfd9b513"
def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
mud = set()
for l in open("revisao/RC6/BR30/regressao.txt", encoding="utf-8"):
    m = re.match(r"\[SITE[^\]]*\] (bra-\w+-1) (\d{4}) (ORDEM|3º|REBAIX)", l)
    if m: mud.add((m.group(1), m.group(2)))
out = open("revisao/RC6/BR30/grupo_misto.txt", "w", encoding="utf-8")
for uf in UFS:
    s = f"bra-{uf}-1"
    g = defaultdict(lambda: defaultdict(set))
    for p in show("596e7d9d7", f"data/coleta/{s}/pacote/partidas.csv"):
        g[(p["temporada"], p["fase"])][p["grupo"]].update((p["mandante"], p["visitante"]))
    for (t, f), gs in sorted(g.items()):
        if "" in gs and len(gs) > 1:
            out.write(f"{'MUDOU ' if (s, t) in mud else '      '}{s} {t} '{f}': grupos {sorted(k or '(sem)' for k in gs)}; sem grupo {len(gs[''])} clubes\n")
out.close()
