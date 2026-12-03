"""Jogos por fase de uma edição: banco de 22/11 (SCRATCH/RC/futebol.db) x banco de hoje.
Uso: python -I revisao/RC4/fases_cmp.py <banco_antigo> slug temporada [chave]"""
import sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8")
old, slug, temp = sys.argv[1:4]; chave = sys.argv[4] if len(sys.argv) > 4 else None
def fases(db):
    c = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    q = """select coalesce(e.chave,''), f.ordem, f.nome, count(p.partida_id), min(p.data), max(p.data) from edicao e join competicao co using(competicao_id)
           join fase f on f.edicao_id=e.edicao_id left join partida p on p.fase_id=f.fase_id where co.slug=? and e.temporada=? group by 1,2,3 order by 1,2"""
    return [r for r in c.execute(q, (slug, temp)) if chave is None or r[0] == chave]
for rot, db in (("22/11", old), ("hoje", "db/futebol.db")):
    print(f"-- {rot}")
    for r in fases(db): print("   ", *r, sep=" | ")
