"""Revisão SEN1 (cópia de revisao/SEN1/clubes_colisao.py): clubes da sen-1 no banco (país, cidade) e nomes que colidem (sem acento, caixa e pontuação, D-35) com
clubes de outras competições ou outros pacotes. Só leitura. Uso (raiz): python -I revisao/SEN1/clubes_colisao.py"""
import csv, glob, re, sqlite3, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')


def chave(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]', '', s)


db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
print([c[1] for c in db.execute('pragma table_info(clube)')])
cid = db.execute("select competicao_id from competicao where slug='sen-1'").fetchone()[0]
ids = {r[0] for r in db.execute('select distinct mandante_id from partida p join edicao e using(edicao_id) where e.competicao_id=? union select distinct clube_id from classificacao_final c join edicao e using(edicao_id) where e.competicao_id=?', (cid, cid))}
print('clubes da sen-1 no banco:', len(ids))
todos = db.execute('select clube_id, nome, pais_id from clube').fetchall()
zam = {r[0]: r for r in todos if r[0] in ids}
print('países dos clubes da sen-1:', sorted({r[2] for r in zam.values()}))
k = {}
for r in todos:
    k.setdefault(chave(r[1]), []).append(r)
for r in zam.values():
    outros = [x for x in k[chave(r[1])] if x[0] != r[0]]
    if outros:
        print('COLIDE no banco:', r, outros)
pk = csv.DictReader(open('data/coleta/sen-1/pacote/clubes.csv', encoding='utf-8'))
nz = {chave(x['clube']): x['clube'] for x in pk}
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    if 'sen-1' in f:
        continue
    for x in csv.DictReader(open(f, encoding='utf-8')):
        if chave(x['clube']) in nz:
            print('COLIDE com pacote', f.split('/')[2] if '/' in f else f, x['clube'], x.get('pais'))
