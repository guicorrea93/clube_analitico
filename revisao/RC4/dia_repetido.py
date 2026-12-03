"""Lista os jogos de clube com 2+ jogos no mesmo dia numa edição (banco de hoje ou RC4_DB). Uso: python -I revisao/RC4/dia_repetido.py slug temporada [max]"""
import os, sqlite3, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect(f"file:{os.environ.get('RC4_DB', 'db/futebol.db')}?mode=ro", uri=True)
slug, temp = sys.argv[1:3]; mx = int(sys.argv[3]) if len(sys.argv) > 3 else 12
q = """select p.data, f.nome, coalesce(p.grupo,''), m.nome, v.nome, p.gols_mandante, p.gols_visitante, p.mandante_id, p.visitante_id, coalesce(e.chave,'')
       from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join fase f on f.fase_id=p.fase_id
       join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id where co.slug=? and e.temporada=? and p.data is not null"""
por = defaultdict(list)
for r in c.execute(q, (slug, temp)):
    por[(r[0], r[7])].append(r); por[(r[0], r[8])].append(r)
n = 0
for k, js in sorted(por.items()):
    if len(js) > 1:
        n += 1
        if n <= mx: print(" ;; ".join(f"{j[0]} [{j[9]}|{j[1]}|{j[2]}] {j[3]} {j[5]}x{j[6]} {j[4]}" for j in js))
print("casos:", n)
