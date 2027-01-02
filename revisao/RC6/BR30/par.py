"""BR30: dois clubes de uma edição (596e7d9d7): posição no pacote, e a campanha de cada um por fase/grupo, com os jogos de
mata-mata. Uso: python par.py <uf> <ano> <clube1> <clube2>"""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
uf, ano, a, b = sys.argv[1:5]
s = f"bra-{uf}-1"
def show(c):
    r = subprocess.run(["git", "show", f"596e7d9d7:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
cl = {l["clube"]: l for l in show(f"data/coleta/{s}/pacote/classificacao_final.csv") if l["temporada"] == ano}
pv = next((int(e["pontos_vitoria"] or 2) for e in show(f"data/coleta/{s}/pacote/edicoes.csv") if e["temporada"] == ano), 2)
for c in (a, b):
    l = cl.get(c)
    print(f"{c}: {l['posicao']}º {l['jogos']} J {l['pontos']} p" if l else f"{c}: fora")
ps = [p for p in show(f"data/coleta/{s}/pacote/partidas.csv") if p["temporada"] == ano]
fases = defaultdict(lambda: {c: [0, 0, 0, 0, 0] for c in (a, b)})
ordem = []
for p in ps:
    k = (p["fase"], p["grupo"])
    if k not in ordem: ordem.append(k)
    for c in (a, b):
        if c not in (p["mandante"], p["visitante"]): continue
        x = fases[k][c]
        if p["gols_mandante"] == "":
            x[0] += 1; continue
        gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
        if p["visitante"] == c: gm, gv = gv, gm
        x[0] += 1; x[1] += gm > gv; x[2] += gm == gv; x[3] += gm; x[4] += gv
    if {a, b} & {p["mandante"], p["visitante"]} and ("final" in p["fase"].lower() or "lugar" in p["fase"].lower() or
                                                      "Quartas" in p["fase"] or "Quarta" in p["fase"]):
        print(f"   jogo {p['fase']}: {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} {p['penaltis_mandante']}{'-' if p['penaltis_mandante'] else ''}{p['penaltis_visitante']} {p['observacao'][:60]}")
for k in ordem:
    if k not in fases: continue
    print(f"  {k[0]}{'/' + k[1] if k[1] else ''}: " + " | ".join(
        f"{c}: {x[0]}J {x[1]}V {x[2]}E {x[3]}-{x[4]} = {pv * x[1] + x[2]}p" for c, x in fases[k].items() if x[0]))
