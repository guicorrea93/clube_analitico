"""BR36: por edição, a classificação do pacote (dfaa0825b) contra as tabelas publicadas (tabelas_publicadas.csv) da
fase única/geral: J, V, E, D, GP, GC, Pts por clube; e a conferência (conferencia.csv). Uso: tab_fecha.py <uf> <ed> [<ed>...]"""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
REV = "dfaa0825b"
def show(c, rev=REV):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
uf = sys.argv[1]; s = f"bra-{uf}-1"
cf = show(f"data/coleta/{s}/pacote/classificacao_final.csv"); tp = show(f"data/coleta/{s}/pacote/tabelas_publicadas.csv")
co = show(f"data/coleta/{s}/pacote/conferencia.csv"); co5 = show(f"data/coleta/{s}/pacote/conferencia.csv", "518a58421")
for t in sys.argv[2:]:
    c = {l["clube"]: l for l in cf if l["temporada"] == t}
    tabs = defaultdict(list)
    for l in tp:
        if l["temporada"] == t: tabs[(l["fase"], l["grupo"])].append(l)
    print(f"== {s} {t}: {len(c)} clubes")
    for k, ls in tabs.items():
        dif = []
        for l in ls:
            x = c.get(l["clube"])
            if not x: dif.append(f"{l['clube']}: fora da classificação"); continue
            a = (l["jogos"], l["vitorias"], l["empates"], l["derrotas"], l["gols_pro"], l["gols_contra"], l["pontos"])
            b = (x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"])
            if a != b: dif.append(f"{l['clube']} pág {'/'.join(a)} pacote {'/'.join(b)}")
        print(f"  tabela {k}: {len(ls)} linhas; diferem da classificação final: {len(dif)}")
        for d in dif[:12]: print("     ", d)
    for nome, cc in (("518", co5), ("dfa", co)):
        for l in cc:
            if l.get("temporada") == t: print(f"  conferência {nome}:", {k: v for k, v in l.items() if v}.__repr__()[:300])
