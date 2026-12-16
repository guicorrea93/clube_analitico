"""Revisão CRO1: pacote x banco local (db/futebol.db, só leitura) x painel/dados/cro-1.js (local; a cro-1 não está no site).
Uso (raiz): python -I revisao/CRO1/pacote_banco_painel.py"""
import csv, json, sqlite3, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/cro-1/pacote/'
eds = list(csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8')))
pj = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
cid = db.execute("select competicao_id from competicao where slug='cro-1'").fetchone()[0]
ecols = [r[1] for r in db.execute('pragma table_info(edicao)')]
print('edicao cols', ecols)
bed = [dict(zip(ecols, r)) for r in db.execute('select * from edicao where competicao_id=?', (cid,))]
print('edições: pacote', len(eds), 'banco', len(bed))
nj = db.execute('select count(*), sum(gols_mandante+gols_visitante) from partida p join edicao e using(edicao_id) where e.competicao_id=?', (cid,)).fetchone()
print('jogos/gols: pacote', len(pj), sum(int(j['gols_mandante'] or 0) + int(j['gols_visitante'] or 0) for j in pj), 'banco', nj)
d = json.loads(open('painel/dados/cro-1.js', encoding='utf-8').read().split('=', 1)[1].strip().rstrip(';'))
print('painel chaves', list(d)[:30])
ed = d['ED']
print('painel ED', len(ed))
for e, p in zip(ed, eds):
    if (e['campeao'], e['vice']) != (p['campeao'], p['vice']):
        print('  DIF', e, p['temporada'], p['campeao'], p['vice'])
print([(e['ano'], e['t']) for e in ed[:3]])
