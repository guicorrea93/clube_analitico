"""Compara jogos e classificação pacote x banco (por temporada+data+clubes+placar). python -I revisao/OCE/pacote_x_banco.py"""
import csv, sqlite3, os
from collections import Counter

SLUGS = ['nzl-1', 'tah-1', 'ncl-1', 'fij-1', 'png-1', 'sol-1', 'van-1', 'cok-1', 'sam-1']
db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)


def lecsv(slug, nome):
    with open(os.path.join('data', 'coleta', slug, 'pacote', nome), encoding='utf-8') as f:
        return list(csv.DictReader(f))


for slug in SLUGS:
    cid = db.execute('select competicao_id from competicao where slug=?', (slug,)).fetchone()[0]
    pac = Counter()
    for p in lecsv(slug, 'partidas.csv'):
        pac[(p['temporada'], p['data'], p['mandante'], p['visitante'], p['gols_mandante'], p['gols_visitante'], p['fase'])] += 1
    ban = Counter()
    for r in db.execute('''select e.temporada, coalesce(p.data,''), m.nome, v.nome, coalesce(p.gols_mandante,''), coalesce(p.gols_visitante,''), f.nome
        from partida p join edicao e using(edicao_id) join fase f using(fase_id) join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id
        where e.competicao_id=?''', (cid,)):
        ban[tuple(str(x) for x in r)] += 1
    so_p = pac - ban
    so_b = ban - pac
    print(slug, 'jogos so no pacote', sum(so_p.values()), 'so no banco', sum(so_b.values()))
    for k in list(so_p)[:3]:
        print('   P', k)
    for k in list(so_b)[:3]:
        print('   B', k)
    pc = Counter()
    for c in lecsv(slug, 'classificacao_final.csv'):
        pc[(c['temporada'], c['posicao'], c['clube'], c['jogos'], c['pontos'])] += 1
    bc = Counter()
    for r in db.execute('''select e.temporada, coalesce(c.posicao,''), k.nome, coalesce(c.jogos,''), coalesce(c.pontos,'') from classificacao_final c join edicao e using(edicao_id)
        join clube k using(clube_id) where e.competicao_id=?''', (cid,)):
        bc[tuple(str(x) for x in r)] += 1
    print('   classif so pacote', sum((pc - bc).values()), 'so banco', sum((bc - pc).values()), list(pc - bc)[:3], list(bc - pc)[:3])
