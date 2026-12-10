"""RC5 BR2: edições em que o 2º ou o 3º da classificacao_final mudou desde 03/12: top 5 antes e agora (com pontos),
e as tabelas publicadas (top 4 por fase). Só leitura. Uso: python -I revisao/RC5/BR2/terceiros.py [slug ...]"""
import sys, os, collections
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q import ler
SL = sys.argv[1:] or ["bra-ba-1", "bra-ce-1", "bra-al-1", "bra-am-1", "bra-pe-1", "bra-mt-1", "bra-pa-1"]
for slug in SL:
    a = collections.defaultdict(list); b = collections.defaultdict(list); tp = collections.defaultdict(list)
    for r in ler(slug, "classificacao_final.csv", "fd10782e"): a[r["temporada"]].append(r)
    for r in ler(slug, "classificacao_final.csv"): b[r["temporada"]].append(r)
    for r in ler(slug, "tabelas_publicadas.csv"): tp[r["temporada"]].append(r)
    fases = collections.defaultdict(list)
    for r in ler(slug, "fases.csv"): fases[r["temporada"]].append(r["fase"])
    for t in sorted(b):
        x = [r["clube"] for r in a[t][:3]]; y = [r["clube"] for r in b[t][:3]]
        if x[1:3] == y[1:3] or not a[t]:
            continue
        f = lambda rs: ", ".join(f"{r['posicao']}.{r['clube']} {r['pontos']}p {r['jogos']}j {r['situacao']}" for r in rs[:5])
        print(f"== {slug} {t}  fases: {fases[t]}")
        print("   antes:", f(a[t])); print("   agora:", f(b[t]))
        por = collections.defaultdict(list)
        for r in tp[t]: por[(r["fase"], r["grupo"])].append(r)
        for k, rs in por.items():
            print("   publ", k, ", ".join(f"{r['posicao']}.{r['clube']} {r['pontos']}p" for r in rs[:4]))
