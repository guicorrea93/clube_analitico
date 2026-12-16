"""Revisão SEN1 (cópia de revisao/SEN1/pacote_x_banco.py) (cópia de revisao/LBY1/pacote_x_banco.py, que copia revisao/SEN1/pacote_x_banco.py): pacote sen-1 x banco local (db/futebol.db, só leitura): edições (campeão, vice), classificação final
(posição, clube, números, situação) e jogos (temporada + data + mandante + visitante + placar).
Uso (raiz): python -I revisao/SEN1/pacote_x_banco.py"""
import csv, sqlite3, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/sen-1/pacote/'
db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
db.row_factory = sqlite3.Row
cid = db.execute("select competicao_id from competicao where slug='sen-1'").fetchone()[0]
nome = {r['clube_id']: r['nome'] for r in db.execute('select clube_id, nome from clube')}
ecols = [c[1] for c in db.execute('pragma table_info(edicao)')]
pcols = [c[1] for c in db.execute('pragma table_info(partida)')]
ccols = [c[1] for c in db.execute('pragma table_info(classificacao_final)')]
print('edicao:', ecols); print('partida:', pcols); print('classificacao_final:', ccols)
eds = {r['temporada']: r for r in db.execute('select * from edicao where competicao_id=?', (cid,))}
dif = Counter()
for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8')):
    b = eds.get(e['temporada'])
    if not b:
        print('edição falta no banco', e['temporada']); dif['edição'] += 1; continue
    bc = nome.get(b['campeao_id']) if 'campeao_id' in ecols else None
    bv = nome.get(b['vice_id']) if 'vice_id' in ecols else None
    if (bc or '', bv or '') != (e['campeao'], e['vice']):
        print('pódio', e['temporada'], (e['campeao'], e['vice']), (bc, bv)); dif['pódio'] += 1
ed_id = {r['edicao_id']: r['temporada'] for r in eds.values()}
cfb = {}
for r in db.execute('select * from classificacao_final where edicao_id in (%s)' % ','.join(map(str, ed_id))):
    cfb[(ed_id[r['edicao_id']], r['posicao'])] = r
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    b = cfb.get((r['temporada'], int(r['posicao'])))
    if not b or nome.get(b['clube_id']) != r['clube'] or str(b['pontos'] if b['pontos'] is not None else '') != r['pontos']:
        print('classificação', r['temporada'], r['posicao'], r['clube'], r['pontos'], '| banco', dict(b) if b else None); dif['classificação'] += 1
jb = Counter()
for r in db.execute('select * from partida where edicao_id in (%s)' % ','.join(map(str, ed_id))):
    jb[(ed_id[r['edicao_id']], r['data'] or '', nome.get(r['mandante_id']), nome.get(r['visitante_id']),
        '' if r['gols_mandante'] is None else str(r['gols_mandante']), '' if r['gols_visitante'] is None else str(r['gols_visitante']))] += 1
jp = Counter((j['temporada'], j['data'], j['mandante'], j['visitante'], j['gols_mandante'], j['gols_visitante'])
             for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
print('jogos só no pacote:', sum((jp - jb).values()), list((jp - jb).items())[:5])
print('jogos só no banco:', sum((jb - jp).values()), list((jb - jp).items())[:5])
print(dict(dif))
