"""BR30: uma edição de um estadual: classificação no site, no f0a64d701 e no 596e7d9d7; fases (596e7d9d7) com a campanha de
cada clube por fase; tabelas publicadas. Uso: python ver.py <uf> <ano> [n_linhas] [clubes separados por ;]"""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
uf, ano = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 12
filtro = sys.argv[4].split(";") if len(sys.argv) > 4 else None
SITE = "6121ddd97" if uf in "am ba ma mg pa rs sc se".split() else ("dfd9b513" if uf == "rn" else "f0a64d701")
s = f"bra-{uf}-1"
def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
def cf(rev):
    return sorted([l for l in show(rev, f"data/coleta/{s}/pacote/classificacao_final.csv") if l["temporada"] == ano], key=lambda l: int(l["posicao"]))
revs = [("site " + SITE, SITE)] + ([("f0", "f0a64d701")] if SITE != "f0a64d701" else []) + [("8e11", "8e11eb4a8"), ("596", "596e7d9d7")]
cls = {k: cf(r) for k, r in revs}
print(f"== {s} {ano}")
for i in range(min(n, max(len(v) for v in cls.values()))):
    row = []
    for k, _ in revs:
        v = cls[k]
        if i < len(v):
            l = v[i]
            row.append(f"{l['clube'][:20]:20} {l['jogos']:>2}J {l['pontos']:>3}p {l['vitorias']:>2}V {int(l['gols_pro'])-int(l['gols_contra']):+3d}{' aj'+l['ajuste_pontos'] if l['ajuste_pontos'] not in ('0','') else ''}{' R' if l['situacao']=='rebaixado' else ''}")
        else: row.append(" " * 20)
    print(f"{i+1:>2} | " + " | ".join(row))
nv = cls["596"]
if nv:
    print("fonte 596:", nv[min(2, len(nv)-1)]["fonte"])
    obs = [f"{l['posicao']} {l['clube']}: {l['observacao']}" for l in nv if l["observacao"]]
    for o in obs[:8]: print("  obs", o[:300])
ps = [p for p in show("596e7d9d7", f"data/coleta/{s}/pacote/partidas.csv") if p["temporada"] == ano]
fases = {}
for p in ps:
    k = (p["fase"], p["grupo"])
    f = fases.setdefault(k, {"d": p["data"] or "9999", "cl": defaultdict(lambda: [0, 0, 0, 0, 0, 0]), "j": 0})
    f["d"] = min(f["d"], p["data"] or "9999"); f["j"] += 1
    for c in (p["mandante"], p["visitante"]): f["cl"][c]
    if p["gols_mandante"] == "" or p["gols_visitante"] == "": continue
    a, b = int(p["gols_mandante"]), int(p["gols_visitante"])
    for c, x, y in ((p["mandante"], a, b), (p["visitante"], b, a)):
        t = f["cl"][c]; t[0] += 1; t[1] += x > y; t[2] += x == y; t[4] += x; t[5] += y
fs = {l["fase"]: l for l in show("596e7d9d7", f"data/coleta/{s}/pacote/fases.csv") if l.get("temporada") == ano}
for k, f in sorted(fases.items(), key=lambda x: x[1]["d"]):
    meta = fs.get(k[0], {})
    print(f"  {f['d']} {k[0]}{'/' + k[1] if k[1] else ''}: {len(f['cl'])} clubes, {f['j']} jogos {('['+meta.get('tipo','')+' ordem '+meta.get('ordem','')+']') if meta else ''}")
    alvo = filtro or [l["clube"] for l in nv[:max(4, n)]]
    for c in alvo:
        if c in f["cl"]:
            j, v, e, _, gp, gc = f["cl"][c]
            print(f"      {c[:22]:22} {j}J {v}V {e}E {gp}-{gc} = {2*v+e if int(ano)<1995 else 3*v+e} p")
tp = defaultdict(list)
for l in show("596e7d9d7", f"data/coleta/{s}/pacote/tabelas_publicadas.csv"):
    if l["temporada"] == ano: tp[(l["fase"], l["grupo"])].append(l)
for k, v in tp.items():
    v.sort(key=lambda l: int(l["posicao"]) if l["posicao"].isdigit() else 99)
    print(f"  TABELA {k[0]}/{k[1]}: " + ", ".join(f"{l['posicao']}.{l['clube']} {l['pontos']}" for l in v[:14]))
