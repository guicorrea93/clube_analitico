"""OC9: compara o pacote de fcad2ea4 com o atual (tah-1, tah-2, tah-copa, nzl-1), coluna a coluna."""
import csv, io, subprocess, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
BASE = "fcad2ea4"
def ant(slug, arq):
    try:
        b = subprocess.run(["git", "show", f"{BASE}:data/coleta/{slug}/pacote/{arq}"], capture_output=True, check=True).stdout
    except subprocess.CalledProcessError:
        return None
    return list(csv.reader(io.StringIO(b.decode("utf-8"))))
def atu(slug, arq):
    with open(f"data/coleta/{slug}/pacote/{arq}", encoding="utf-8", newline="") as f:
        return list(csv.reader(f))
ARQS = ["edicoes.csv","partidas.csv","classificacao_final.csv","clubes.csv","fases.csv","tabelas_publicadas.csv","artilheiros.csv","cartoes.csv","conferencia.csv","gols.csv"]
for slug in ["tah-1","tah-2","tah-copa","nzl-1"]:
    print("=====", slug)
    for arq in ARQS:
        a, b = ant(slug, arq), atu(slug, arq)
        if a is None: print(arq, "novo"); continue
        if a == b: print(arq, "igual"); continue
        print(arq, "DIFERENTE: linhas", len(a), "->", len(b), "cab igual" if a[0]==b[0] else "CAB MUDOU")
        if arq == "gols.csv":
            sa, sb = Counter(map(tuple, a[1:])), Counter(map(tuple, b[1:]))
            print("   sumiram", sum((sa - sb).values()), "novas", sum((sb - sa).values()))
            print("   fontes novas", Counter(r[-1] for r in (sb - sa).elements()))
            continue
        if len(a) != len(b):
            print("   tamanho mudou!"); continue
        cab = a[0]; cols = Counter()
        exemplos = {}
        for ra, rb in zip(a[1:], b[1:]):
            for i, (x, y) in enumerate(zip(ra, rb)):
                if x != y:
                    cols[cab[i]] += 1; exemplos.setdefault(cab[i], (ra[0], x, y))
        print("   colunas mudadas", dict(cols))
        for k, v in exemplos.items(): print("   ex", k, v)
        if arq == "partidas.csv":
            fi = cab.index("fonte_id"); ruins = 0
            for ra, rb in zip(a[1:], b[1:]):
                if ra[fi] != rb[fi] and not (rb[fi].startswith(ra[fi] + "|ftf:") and rb[fi].count("|ftf:") == 1 and rb[fi][len(ra[fi])+5:].isdigit()):
                    ruins += 1; print("   fonte_id estranho", ra[0], ra[fi], rb[fi])
            print("   fonte_id fora do padrão:", ruins)
