"""BR7: tabelas publicadas repetidas (mesma temporada, fase, grupo, posição e clube) antes (cbd8bd23) e agora."""
import csv, io, subprocess, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
for slug in ["bra-df-1", "bra-ms-1", "bra-rr-1", "bra-ro-1"]:
    for nome, txt in (("antes", subprocess.run(["git", "show", f"cbd8bd23:data/coleta/{slug}/pacote/tabelas_publicadas.csv"], capture_output=True).stdout.decode("utf-8")),
                      ("agora", open(f"data/coleta/{slug}/pacote/tabelas_publicadas.csv", encoding="utf-8").read())):
        rows = list(csv.DictReader(io.StringIO(txt)))
        c = Counter((r["temporada"], r["fase"], r["grupo"], r["posicao"], r["clube"]) for r in rows)
        rep = defaultdict(int)
        for k, v in c.items():
            if v > 1:
                rep[k[0]] += 1
        # linha inteira igual (todos os números)
        c2 = Counter(tuple(r[k] for k in ("temporada", "fase", "grupo", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos")) for r in rows)
        rep2 = sorted({k[0] for k, v in c2.items() if v > 1})
        print(slug, nome, "temporadas com (fase,grupo,pos,clube) repetidos:", len(rep), sorted(rep), "| linha inteira repetida:", rep2)
