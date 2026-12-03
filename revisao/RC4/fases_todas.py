"""Jogos por edição e fase nas 20 competições: banco de 22/11 (cópia em SCRATCH/RC/futebol.db) x banco de hoje.
Lista as fases que perderam ou ganharam jogos e as que sumiram/apareceram. Uso: python -I revisao/RC4/fases_todas.py <banco_antigo>"""
import sqlite3, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
L = ["bra-serie-a", "bra-serie-b", "bra-serie-c", "bra-serie-d", "bra-copa-do-brasil", "bra-sp-1", "bra-sp-2", "arg-1", "uru-1", "par-1",
     "chi-1", "col-1", "per-1", "ecu-1", "eng-1", "esp-1", "ita-1", "ger-1", "fra-1", "por-1"]
def conta(db):
    c = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    q = """select co.slug, e.temporada || case when coalesce(e.chave,'') not in ('', e.temporada) then ' ('||e.chave||')' else '' end, f.nome, count(p.partida_id)
           from edicao e join competicao co using(competicao_id) join fase f on f.edicao_id=e.edicao_id left join partida p on p.fase_id=f.fase_id
           group by 1,2,3"""
    return {(s, t, f): n for s, t, f, n in c.execute(q) if s in L}
a, b = conta(sys.argv[1]), conta("db/futebol.db")
eds_a = {(s, t) for s, t, _ in a}
for s in L:
    print("==", s)
    for k in sorted(set(a) | set(b)):
        if k[0] != s or (k[0], k[1]) not in eds_a: continue
        x, y = a.get(k), b.get(k)
        if x != y: print(f"   {k[1]:28} {k[2]:40} {x if x is not None else '-':>5} -> {y if y is not None else '-':>5}")
