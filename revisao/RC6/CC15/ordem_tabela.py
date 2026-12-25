"""RC6 / CC15: ordem da classificacao_final x ordem da tabela publicada (mesmo conjunto de clubes). Só leitura.

Uso: python -I revisao/RC6/CC15/ordem_tabela.py [ref]   (ref = commit para ler o pacote antigo, ex.: 78959d9d)
"""
import csv
import io
import subprocess
import sys
from collections import defaultdict

sys.stdout.reconfigure(encoding="utf-8")
REF = sys.argv[1] if len(sys.argv) > 1 else None


def ler(slug, arq):
    if REF:
        r = subprocess.run(["git", "show", f"{REF}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
    with open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


for slug in ("grn-1", "dma-1"):
    cls = defaultdict(list)
    for r in ler(slug, "classificacao_final"):
        cls[r["temporada"]].append(r)
    tabs = defaultdict(lambda: defaultdict(list))
    for r in ler(slug, "tabelas_publicadas"):
        tabs[r["temporada"]][(r["fase"], r["grupo"], r["fonte"])].append(r)
    for t, linhas in cls.items():
        ordem = [r["clube"] for r in sorted(linhas, key=lambda r: int(r["posicao"] or 0))]
        for k, tl in tabs.get(t, {}).items():
            o2 = [r["clube"] for r in sorted(tl, key=lambda r: int(r["posicao"] or 0))]
            if set(o2) == set(ordem) and o2 != ordem:
                dif = [(i + 1, a, b) for i, (a, b) in enumerate(zip(ordem, o2)) if a != b]
                print(f"{slug} {t} [{k[2]}]: pacote x página: {dif}")
