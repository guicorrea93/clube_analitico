"""Revisão SKN1 (24/12/2026): os clubes do país SKN no banco (db/futebol.db, só leitura): em que competições jogam, e
gols com autor x placar no pacote da skn-1. Só leitura. Uso (raiz): python -I revisao/SKN1/clubes_banco.py"""
import csv, sqlite3, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
q = """select c.nome, group_concat(distinct co.slug) from clube c join pais p on p.pais_id=c.pais_id
 left join partida pa on pa.mandante_id=c.clube_id or pa.visitante_id=c.clube_id left join edicao e on e.edicao_id=pa.edicao_id
 left join competicao co on co.competicao_id=e.competicao_id where p.codigo='SKN' group by c.nome"""
for n, s in con.execute(q):
    print(f'{n}: {s}')
outros = con.execute("""select distinct co.slug from partida pa join edicao e using(edicao_id) join competicao co using(competicao_id)
 join clube c on c.clube_id in (pa.mandante_id, pa.visitante_id) join pais p on p.pais_id=c.pais_id where p.codigo='SKN' and co.slug<>'skn-1'""").fetchall()
print('outras competições com clube SKN:', outros)
P = 'data/coleta/skn-1/pacote/'
J = {j['id']: j for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8'))}
g = Counter((r['partida_id'], r['clube']) for r in csv.DictReader(open(P + 'gols.csv', encoding='utf-8')))
mais = [(k, v) for k, v in g.items() if J[k[0]]['gols_mandante'] != '' and v > int(J[k[0]]['gols_mandante' if k[1] == J[k[0]]['mandante'] else 'gols_visitante'])]
print('gols com autor:', sum(g.values()), '| lados com mais autores que gols:', len(mais), mais[:5])
