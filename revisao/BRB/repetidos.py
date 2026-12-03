"""Jogos repetidos (mesmos clubes e data) no pacote dos 5 estaduais, com fase e placar. Uso: python -I revisao/BRB/repetidos.py"""
import sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comum
out = []
for slug in comum.SLUGS:
    d = defaultdict(list)
    for p in comum.pacote(slug, "partidas"):
        if p["data"]:
            d[(p["temporada"], p["data"], frozenset((p["mandante"], p["visitante"])))].append(p)
    for k, v in sorted(d.items(), key=lambda x: x[0][:2]):
        if len(v) > 1:
            out.append("%s %s %s: %s" % (slug, k[0], k[1], " || ".join("%s %s %s-%s %s [%s] %s" % (
                p["fase"], p["mandante"], p["gols_mandante"], p["gols_visitante"], p["visitante"], p["fonte"], p["observacao"][:60]) for p in v)))
Path(__file__).with_name("saida_repetidos.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
