"""Revisão UKR1: pacote (data/coleta/ukr-1/pacote) x banco local (db/futebol.db, só leitura). A ukr-1 não está no site
nem em painel/dados/. Compara edições (campeão, vice, oficial), jogos (data+clubes+placar), classificação, gols,
cartões, artilheiros e clubes. Uso (raiz): python -I revisao/UKR1/pacote_banco.py"""
import csv, sqlite3, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/ukr-1/pacote/'
ler = lambda n: list(csv.DictReader(open(P + n, encoding='utf-8')))
db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
cid = db.execute("select competicao_id from competicao where slug='ukr-1'").fetchone()[0]
nome = dict(db.execute('select clube_id, nome from clube'))
pais = dict(db.execute('select clube_id, pais_id from clube'))
eds = ler('edicoes.csv')
bed = {r[1]: r for r in db.execute('select edicao_id, temporada, campeao_id, vice_id, oficial, num_clubes from edicao where competicao_id=?', (cid,))}
print('edições: pacote', len(eds), 'banco', len(bed))
for e in eds:
    b = bed.get(e['temporada'])
    if not b:
        print('  falta no banco', e['temporada']); continue
    if (nome.get(b[2]), nome.get(b[3]) or '') != (e['campeao'], e['vice']) or (b[4] == 0) != (e['oficial'] == 'não'):   # banco: None = oficial, 0 = não oficial
        print('  DIF edição', e['temporada'], e['campeao'], e['vice'], e['oficial'], '| banco', nome.get(b[2]), nome.get(b[3]), b[4])
pj = ler('partidas.csv')
chave = lambda t, d, m, v, gm, gv: (t, d or '', m, v, str(gm if gm is not None else ''), str(gv if gv is not None else ''))
pk = Counter(chave(j['temporada'], j['data'], j['mandante'], j['visitante'], j['gols_mandante'], j['gols_visitante']) for j in pj)
bk = Counter(chave(t, d, nome[m], nome[v], gm, gv) for t, d, m, v, gm, gv in db.execute(
    'select e.temporada, p.data, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante from partida p join edicao e using(edicao_id) where e.competicao_id=?', (cid,)))
print('jogos: pacote', sum(pk.values()), 'banco', sum(bk.values()), '| só no pacote', sum((pk - bk).values()), '| só no banco', sum((bk - pk).values()))
for k in list((pk - bk))[:8]:
    print('   só pacote', k)
for k in list((bk - pk))[:8]:
    print('   só banco', k)
cf = ler('classificacao_final.csv')
pc = Counter((r['temporada'], r['posicao'], r['clube'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'], r['pontos'], r['ajuste_pontos'] or '0', r['situacao']) for r in cf)
bc = Counter((t, str(p), nome[c], str(j), str(v), str(em), str(d), str(gp), str(gc), str(pt), str(aj or 0), s or '') for t, p, c, j, v, em, d, gp, gc, pt, aj, s in db.execute(
    'select e.temporada, c.posicao, c.clube_id, c.jogos, c.vitorias, c.empates, c.derrotas, c.gols_pro, c.gols_contra, c.pontos, c.ajuste_pontos, c.situacao from classificacao_final c join edicao e using(edicao_id) where e.competicao_id=?', (cid,)))
print('classificação: pacote', len(cf), 'banco', sum(bc.values()), '| diferentes', sum((pc - bc).values()))
for k in list(pc - bc)[:6]:
    print('   pacote', k)
for k in list(bc - pc)[:6]:
    print('   banco ', k)
ng = db.execute('select count(*) from gol g join partida p using(partida_id) join edicao e using(edicao_id) where e.competicao_id=?', (cid,)).fetchone()[0]
nc = db.execute('select count(*) from cartao g join partida p using(partida_id) join edicao e using(edicao_id) where e.competicao_id=?', (cid,)).fetchone()[0]
na = db.execute('select count(*) from artilheiro a join edicao e using(edicao_id) where e.competicao_id=?', (cid,)).fetchone()[0]
print('gols com autor: pacote', (len(ler('gols.csv')) if __import__('os').path.exists(P+'gols.csv') else 0), 'banco', ng, '| cartões: pacote', (len(ler('cartoes.csv')) if __import__('os').path.exists(P+'cartoes.csv') else 0), 'banco', nc, '| artilheiros: pacote', len(ler('artilheiros.csv')), 'banco', na)
cl = {r['clube'] for r in ler('clubes.csv')}
usados = {nome[c] for (c,) in db.execute('select distinct mandante_id from partida p join edicao e using(edicao_id) where e.competicao_id=? union select distinct visitante_id from partida p join edicao e using(edicao_id) where e.competicao_id=? union select clube_id from classificacao_final c join edicao e using(edicao_id) where e.competicao_id=?', (cid, cid, cid))}
print('clubes: pacote', len(cl), 'banco (usados na ukr-1)', len(usados), '| só pacote', sorted(cl - usados)[:10], '| só banco', sorted(usados - cl)[:10])
idp = {nome[c]: pais[c] for c in nome}
print('países dos clubes da ukr-1 no banco:', Counter(idp[c] for c in usados))
