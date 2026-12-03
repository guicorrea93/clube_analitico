"""Contagens pacote x banco x painel (local) para as ligas da Oceania. Uso: python -I revisao/OCE/contagens.py"""
import csv, json, sqlite3, sys, os, hashlib
from collections import Counter, defaultdict

RAIZ = os.getcwd()
SLUGS = ['nzl-1', 'tah-1', 'ncl-1', 'fij-1', 'png-1', 'sol-1', 'van-1', 'cok-1', 'sam-1']
db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)


def lecsv(slug, nome):
    p = os.path.join('data', 'coleta', slug, 'pacote', nome)
    with open(p, encoding='utf-8') as f:
        return list(csv.DictReader(f))


def painel(slug):
    s = open(os.path.join('painel', 'dados', slug + '.js'), encoding='utf-8').read()
    return json.loads(s[s.index('=') + 1:].strip().rstrip(';'))


for slug in SLUGS:
    ed = lecsv(slug, 'edicoes.csv')
    pa = lecsv(slug, 'partidas.csv')
    cl = lecsv(slug, 'clubes.csv')
    cf = lecsv(slug, 'classificacao_final.csv')
    gl = lecsv(slug, 'gols.csv')
    cid = db.execute('select competicao_id from competicao where slug=?', (slug,)).fetchone()[0]
    b_ed = db.execute('select count(*) from edicao where competicao_id=?', (cid,)).fetchone()[0]
    b_pa = db.execute('select count(*) from partida p join edicao e using(edicao_id) where e.competicao_id=?', (cid,)).fetchone()[0]
    b_cf = db.execute('select count(*) from classificacao_final c join edicao e using(edicao_id) where e.competicao_id=?', (cid,)).fetchone()[0]
    b_gl = db.execute('select count(*) from gol g join partida p using(partida_id) join edicao e using(edicao_id) where e.competicao_id=?', (cid,)).fetchone()[0]
    b_cl = db.execute('''select count(distinct x) from (select mandante_id x from partida p join edicao e using(edicao_id) where competicao_id=?
                         union select visitante_id from partida p join edicao e using(edicao_id) where competicao_id=?
                         union select clube_id from classificacao_final c join edicao e using(edicao_id) where competicao_id=?
                         union select campeao_id from edicao where competicao_id=? and campeao_id is not null)''', (cid, cid, cid, cid)).fetchone()[0]
    d = painel(slug)
    p_ed = len(d['EDS'])
    p_j = sum(e['j'] for e in d['EDS'])
    print(f"{slug}: edicoes pac={len(ed)} banco={b_ed} painel={p_ed} | jogos pac={len(pa)} banco={b_pa} painel={p_j} | classif pac={len(cf)} banco={b_cf} | gols-autor pac={len(gl)} banco={b_gl} | clubes pac={len(cl)} banco(usados)={b_cl}")
    # campeoes pacote x banco x painel
    bch = {r[0]: (r[1], r[2], r[3]) for r in db.execute('''select e.temporada, c1.nome, c2.nome, e.oficial from edicao e left join clube c1 on c1.clube_id=e.campeao_id
                 left join clube c2 on c2.clube_id=e.vice_id where e.competicao_id=?''', (cid,))}
    pch = {}
    for x in d['ED']:
        pch[str(x['ano']) if not x.get('t') else x['t']] = x.get('campeao')
    dif = []
    for e in ed:
        t = e['temporada']
        b = bch.get(t)
        if not b or b[0] != e['campeao'] or (b[1] or '') != (e['vice'] or ''):
            dif.append((t, e['campeao'], e['vice'], b))
    if dif:
        print('   DIF campeao/vice pacote x banco:', dif[:10])
    print('   temporadas painel ED:', list(pch.items())[:3], '...')
