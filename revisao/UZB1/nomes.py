"""Revisão UZB1: algum dos 41 clubes da uzb-1 tem o mesmo nome (sem acento, caixa e pontuação; D-35) que um clube do
banco ou de outro pacote? Uso (raiz): python -I revisao/UZB1/nomes.py"""
import csv, glob, os, sqlite3, unicodedata, re, sys
sys.stdout.reconfigure(encoding='utf-8')


def k(s):
    s = unicodedata.normalize('NFKD', s)
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in s if not unicodedata.combining(c)).lower())


uz = {k(r['clube']): r['clube'] for r in csv.DictReader(open('data/coleta/uzb-1/pacote/clubes.csv', encoding='utf-8'))}
c = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
n = 0
for nome, p in c.execute('select c.nome, p.codigo from clube c left join pais p on p.pais_id=c.pais_id'):
    if k(nome) in uz:
        print('BANCO', nome, p, '<->', uz[k(nome)]); n += 1
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    slug = os.path.normpath(f).split(os.sep)[-3]
    if slug == 'uzb-1':
        continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        if k(r['clube']) in uz:
            print('PACOTE', slug, r['clube'], r.get('pais')); n += 1
print('colisões:', n, '| país UZB no banco:', c.execute("select count(*) from pais where codigo='UZB'").fetchone()[0])
