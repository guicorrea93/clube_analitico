"""RC6 / CC20: as edições em que o 3º mudou entre e0e2d069f (site) e origin/main (430c1fe4, D-247): números e nota dos dois.
Uso: python -I revisao/RC6/CC20/d247_podio.py > revisao/RC6/CC20/d247_podio_saida.txt"""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
SL = [s + "-1" for s in "aia aru atg bah ber blz bon brb can cay crc cub cuw dma dom glp grn gua guf guy hai hon jam lca mex msr mtq nca pan pur skn slv smn sur sxm tca tri usa vgb vin vir".split()]
def ler(s, a, ref):
    t = subprocess.run(["git", "show", f"{ref}:data/coleta/{s}/pacote/{a}.csv"], capture_output=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(t)))
n3 = 0; nmud = 0
for s in SL:
    A, N = defaultdict(list), defaultdict(list)
    for r in ler(s, "classificacao_final", "e0e2d069f"): A[r["temporada"]].append(r)
    for r in ler(s, "classificacao_final", "origin/main"): N[r["temporada"]].append(r)
    fases = defaultdict(set)
    for j in ler(s, "partidas", "origin/main"):
        fases[j["temporada"]].add(j["fase"])
    for t in N:
        pa = {r["clube"]: r for r in A[t]}; pn = {r["clube"]: r for r in N[t]}
        mud = [c for c in pn if c in pa and pa[c]["posicao"] != pn[c]["posicao"]]
        if not mud: continue
        nmud += 1
        t3a = [r["clube"] for r in A[t] if r["posicao"] == "3"]; t3n = [r["clube"] for r in N[t] if r["posicao"] == "3"]
        flag = "PÓDIO(3º)" if t3a != t3n else "faixa"
        if t3a != t3n: n3 += 1
        print(f"{s} {t} [{flag}] fases: {sorted(fases[t])}")
        for c in sorted(mud, key=lambda c: int(pn[c]["posicao"] or 99)):
            a, n = pa[c], pn[c]
            pj = int(n["pontos"]) / int(n["jogos"]) if n["jogos"] and n["pontos"] else 0
            print(f"    {c}: {a['posicao']} -> {n['posicao']} | {n['jogos']}j {n['vitorias']}-{n['empates']}-{n['derrotas']} {n['gols_pro']}:{n['gols_contra']} {n['pontos']}pts ({pj:.3f}/j) | obs: {n['observacao'][:110]}")
print("edições com ordem mudada:", nmud, "| 3º mudado:", n3)
