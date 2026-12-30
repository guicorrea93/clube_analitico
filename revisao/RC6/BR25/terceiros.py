"""BR25 (30/12): os 3º lugares do f0a64d701 contra o site (6121ddd97; SP e TO fa589a5a9; RN e RO dfd9b513) e contra o
fa589a5a9 (parte C). Para cada mudança: os dois clubes no pacote novo, a fonte da linha e as tabelas publicadas da edição
em que aparecem os dois. Saída: terceiros.txt."""
import csv, io, subprocess, re
from collections import defaultdict
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
BASE = {"sp": "fa589a5a9", "to": "fa589a5a9", "rn": "dfd9b513", "ro": "dfd9b513"}
NOVO = "f0a64d701"
def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
def cf(rev, s):
    d = defaultdict(list)
    for l in show(rev, f"data/coleta/{s}/pacote/classificacao_final.csv"):
        d[l["temporada"]].append(l)
    for k in d: d[k].sort(key=lambda l: int(l["posicao"]))
    return d
def resumo(l):
    if not l: return "-"
    return f"{l['posicao']}º {l['clube']} ({l['jogos']} J {l['pontos']} p {l['vitorias']} V {int(l['gols_pro'])-int(l['gols_contra']):+d})"
out = open("revisao/RC6/BR25/terceiros.txt", "w", encoding="utf-8")
tot = 0; tot_c = 0; voltou = 0; n_c = 0; lista = []
for uf in UFS:
    s = f"bra-{uf}-1"
    base, c6, nv = cf(BASE.get(uf, "6121ddd97"), s), cf("fa589a5a9", s), cf(NOVO, s)
    tp = defaultdict(list)
    for l in show(NOVO, f"data/coleta/{s}/pacote/tabelas_publicadas.csv"):
        tp[l["temporada"]].append(l)
    for t in sorted(nv):
        if len(nv[t]) < 3 or len(base.get(t, [])) < 3: continue
        o, n = base[t][2], nv[t][2]
        c3 = c6[t][2] if len(c6.get(t, [])) >= 3 else None
        if c3 and c3["clube"] != o["clube"]:
            n_c += 1
            if n["clube"] == o["clube"]: voltou += 1
            else: out.write(f"  (parte C não voltou) {s} {t}: site {o['clube']}, parte C {c3['clube']}, agora {n['clube']}\n")
        if o["clube"] == n["clube"]: continue
        tot += 1
        lista.append(f"{uf.upper()} {t} {o['clube']} -> {n['clube']}")
        no = next((l for l in nv[t] if l["clube"] == o["clube"]), None)
        out.write(f"{s} {t}: site 3º {o['clube']} -> agora {n['clube']} | parte C 3º {c3['clube'] if c3 else '-'} | fonte: {n['fonte'][:40]}\n")
        out.write(f"   agora: 1 {nv[t][0]['clube']}, 2 {nv[t][1]['clube']}; {resumo(n)}; {resumo(no)}\n")
        out.write(f"   site: 1 {base[t][0]['clube']}, 2 {base[t][1]['clube']}; {resumo(o)}\n")
        tabs = defaultdict(dict)
        for l in tp[t]:
            tabs[(l["fase"], l["grupo"])][l["clube"]] = l["posicao"]
        for k, v in tabs.items():
            if n["clube"] in v or o["clube"] in v:
                out.write(f"   tabela '{k[0]}'{'/'+k[1] if k[1] else ''} ({len(v)} clubes): {n['clube']} {v.get(n['clube'],'-')}, {o['clube']} {v.get(o['clube'],'-')}\n")
out.write(f"TOTAL mudados contra o site: {tot}\n")
out.write(f"parte C: {n_c} terceiros diferentes do site no fa589a5a9; voltaram ao do site: {voltou}\n")
out.write("LISTA: " + "; ".join(lista) + "\n")
out.close()
