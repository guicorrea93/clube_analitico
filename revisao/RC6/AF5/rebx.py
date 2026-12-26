"""Rebaixado que joga a edição seguinte; e quem some da edição seguinte sem marca (só lista)."""
import sys, collections
from pac import ler
slug = sys.argv[1]
E = ler(slug, "edicoes"); C = ler(slug, "classificacao_final")
ordem = [e["temporada"] for e in sorted(E, key=lambda e: (int(e["ano_inicio"]), int(e["ano_fim"])))]
cl = collections.defaultdict(dict)
for r in C: cl[r["temporada"]][r["clube"]] = r
for a, b in zip(ordem, ordem[1:]):
    if len(cl[b]) <= 1 or len(cl[a]) <= 1: continue
    for c, r in cl[a].items():
        if r["situacao"] == "rebaixado" and c in cl[b]:
            print(f"REBAIXADO E JOGA {a}->{b}: {c} | {r['observacao'][:100]}")
        if r["situacao"] not in ("rebaixado",) and c not in cl[b] and "desist" not in r["observacao"].lower():
            print(f"   some sem marca {a}->{b}: {r['posicao']} {c} {r['situacao']} | {r['observacao'][:90]}")
