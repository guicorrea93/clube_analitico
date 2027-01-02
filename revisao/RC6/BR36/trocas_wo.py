"""BR36: nas edições em que a ordem mudou do 518a58421 para o dfaa0825b, os clubes que trocaram de lugar e os jogos sem
placar (awd/W.O.) deles; ajuda a achar desempates da D-321 decididos por um W.O. sem gols. Saída: trocas_wo.txt."""
import csv, io, subprocess, sys, re
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
out = open("revisao/RC6/BR36/trocas_wo.txt", "w", encoding="utf-8")
for uf in UFS:
    s = f"bra-{uf}-1"
    a = defaultdict(list); b = defaultdict(list)
    for l in show("518a58421", f"data/coleta/{s}/pacote/classificacao_final.csv"): a[l["temporada"]].append(l)
    for l in show("dfaa0825b", f"data/coleta/{s}/pacote/classificacao_final.csv"): b[l["temporada"]].append(l)
    ps = defaultdict(list)
    for p in show("dfaa0825b", f"data/coleta/{s}/pacote/partidas.csv"): ps[p["temporada"]].append(p)
    for t in sorted(b):
        la = [l["clube"] for l in sorted(a.get(t, []), key=lambda l: int(l["posicao"]))]
        lb = [l["clube"] for l in sorted(b[t], key=lambda l: int(l["posicao"]))]
        if la == lb: continue
        mov = [c for i, c in enumerate(lb) if i >= len(la) or la[i] != c]
        out.write(f"{s} {t}: trocam " + ", ".join(f"{c} {la.index(c)+1 if c in la else '-'}->{lb.index(c)+1}" for c in mov) + "\n")
        for c in mov:
            wo = [p for p in ps[t] if c in (p["mandante"], p["visitante"]) and (p["resultado_especial"] or p["gols_mandante"] == "")]
            for p in wo:
                out.write(f"    {c}: {p['id']} {p['fase']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} [{p['resultado_especial']}] {p['observacao'][:100]}\n")
out.close()
