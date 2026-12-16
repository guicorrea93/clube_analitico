"""Revisão VEN2: pacote ven-2 x banco local (db/futebol.db, só leitura). A ven-2 não está no site nem em painel/dados.
Uso (raiz): python -I revisao/VEN2/pacote_banco.py"""
import csv, sqlite3, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/ven-2/pacote/'
L = lambda f: list(csv.DictReader(open(P + f, encoding='utf-8')))
eds = {e['temporada']: e for e in L('edicoes.csv')}
pj = L('partidas.csv'); cf = L('classificacao_final.csv'); art = L('artilheiros.csv'); gl = L('gols.csv')
db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
cid = db.execute("select competicao_id from competicao where slug='ven-2'").fetchone()[0]
nome = dict(db.execute('select clube_id, nome from clube'))
bed = {r[1]: r for r in db.execute('select edicao_id, temporada, campeao_id, vice_id, num_clubes from edicao where competicao_id=?', (cid,))}
print('edições: pacote', len(eds), 'banco', len(bed))
dif = 0
for t, e in eds.items():
    b = bed.get(t)
    if not b: print('  falta no banco', t); dif += 1; continue
    if (nome.get(b[2]), nome.get(b[3])) != (e['campeao'] or None, e['vice'] or None):
        print('  campeão/vice', t, (e['campeao'], e['vice']), (nome.get(b[2]), nome.get(b[3]))); dif += 1
k = lambda t, d, m, v, gm, gv: (t, d or '', m, v, '' if gm is None else str(gm), '' if gv is None else str(gv))
pk = Counter(k(j['temporada'], j['data'], j['mandante'], j['visitante'], j['gols_mandante'], j['gols_visitante']) for j in pj)
bk = Counter()
eid2t = {b[0]: t for t, b in bed.items()}
for r in db.execute('select edicao_id, data, mandante_id, visitante_id, gols_mandante, gols_visitante from partida where edicao_id in (%s)' % ','.join(str(b[0]) for b in bed.values())):
    bk[k(eid2t[r[0]], r[1], nome[r[2]], nome[r[3]], r[4], r[5])] += 1
print('jogos: pacote', sum(pk.values()), 'banco', sum(bk.values()), '| só no pacote', sum((pk - bk).values()), '| só no banco', sum((bk - pk).values()))
for x in list((pk - bk))[:10]: print('   P', x)
for x in list((bk - pk))[:10]: print('   B', x)
pc = Counter((r['temporada'], int(r['posicao']), r['clube'], r['jogos'], r['pontos'], r['situacao']) for r in cf)
bc = Counter()
for r in db.execute('select edicao_id, posicao, clube_id, jogos, pontos, situacao from classificacao_final where edicao_id in (%s)' % ','.join(str(b[0]) for b in bed.values())):
    bc[(eid2t[r[0]], r[1], nome[r[2]], '' if r[3] is None else str(r[3]), '' if r[4] is None else str(r[4]), r[5] or '')] += 1
print('classificação: pacote', sum(pc.values()), 'banco', sum(bc.values()), '| só pacote', sum((pc - bc).values()), '| só banco', sum((bc - pc).values()))
for x in sorted(pc - bc)[:15]: print('   P', x)
for x in sorted(bc - pc)[:15]: print('   B', x)
ng = db.execute('select count(*) from gol g join partida p using(partida_id) where p.edicao_id in (%s)' % ','.join(str(b[0]) for b in bed.values())).fetchone()[0]
na = db.execute('select count(*) from artilheiro where edicao_id in (%s)' % ','.join(str(b[0]) for b in bed.values())).fetchone()[0]
print('gols com autor: pacote', len(gl), 'banco', ng, '| artilheiros: pacote', len(art), 'banco', na)
print('diferenças de edição:', dif)
