"""BR34: por edição dos 27 estaduais (e das nacionais), a ordem da classificação no 596e7d9d7 (o que a revisão viu) contra
a do 518a58421 e contra o site: fonte antes/depois e as posições que mudam. Saída: ordem_596_518.txt"""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "revisao/RC6/BR34")
from fontes import show, UFS, NAC, BASE, curta  # noqa  (fontes.py roda ao importar; é rápido)
VIU, NOVO = "596e7d9d7", "518a58421"
o = open("revisao/RC6/BR34/ordem_596_518.txt", "w", encoding="utf-8")
tot = defaultdict(int)
for uf in UFS + NAC:
    s = uf if uf in NAC else f"bra-{uf}-1"
    c = f"data/coleta/{s}/pacote/classificacao_final.csv"
    ed = {}
    for rev in (BASE[uf], VIU, NOVO):
        d = defaultdict(list)
        for l in show(rev, c):
            d[l["temporada"]].append(l)
        ed[rev] = {t: sorted(ls, key=lambda l: int(l["posicao"])) for t, ls in d.items()}
    for t in sorted(ed[NOVO]):
        v, n, b = ed[VIU].get(t, []), ed[NOVO][t], ed[BASE[uf]].get(t, [])
        ov, on, ob = [l["clube"] for l in v], [l["clube"] for l in n], [l["clube"] for l in b]
        if ov == on and [l["situacao"] for l in v] == [l["situacao"] for l in n]:
            continue
        tot["ordem muda 596e->518a"] += 1
        fv, fn = curta(v[0]["fonte"]) if v else "-", curta(n[0]["fonte"])
        tot[f"{fv}->{fn}"] += 1
        muda = [f"{i+1}º {a}->{bb}" for i, (a, bb) in enumerate(zip(ov, on)) if a != bb]
        o.write(f"{uf.upper()} {t}: fonte {fv}->{fn}; igual ao site: {on == ob}; {len(muda)} posições: {'; '.join(muda)}\n")
        sv = {l['clube']: l['situacao'] for l in v}
        sn = {l['clube']: l['situacao'] for l in n}
        ds = [f"{c}:{sv.get(c)}->{sn.get(c)}" for c in set(sv) | set(sn) if sv.get(c) != sn.get(c)]
        if ds:
            o.write(f"   situação muda: {ds}\n")
o.write(f"TOTAL {dict(tot)}\n")
print(dict(tot))
