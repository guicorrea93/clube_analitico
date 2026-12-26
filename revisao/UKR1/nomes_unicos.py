"""Revisão UKR1/BLR1: nome único (D-35: sem acento, caixa e pontuação) dos clubes da ukr-1 e da blr-1 contra o banco e os
outros pacotes; e as chaves que a ukr-1/blr-1 dividem com outros pacotes do mesmo país (urs-1...). Só leitura.
Uso (raiz): python -I revisao/UKR1/nomes_unicos.py"""
import csv, glob, os, re, sqlite3, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')


def k(s):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())


db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
dbn = {}
for n, p in db.execute('select c.nome, p.codigo from clube c join pais p using(pais_id)'):
    dbn.setdefault(k(n), set()).add((n, p))
pk = {}
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    slug = os.path.normpath(f).split(os.sep)[2]
    for r in csv.DictReader(open(f, encoding='utf-8')):
        pk.setdefault(k(r['clube']), set()).add((r['clube'], r['pais'], slug))
for s, pais in (('ukr-1', 'UKR'), ('blr-1', 'BLR')):
    print('==', s)
    for r in csv.DictReader(open(f'data/coleta/{s}/pacote/clubes.csv', encoding='utf-8')):
        kk = k(r['clube'])
        o = sorted(x for x in dbn.get(kk, set()) if x[1] != pais)
        o2 = sorted(x for x in pk.get(kk, set()) if x[1] != pais)
        o3 = sorted({x[2] for x in pk.get(kk, set()) if x[1] == pais and x[2] != s})
        o4 = sorted(x for x in pk.get(kk, set()) if x[0] != r['clube'])
        if o or o2 or o4:
            print(r['clube'], '| banco, outro país:', o, '| pacotes, outro país:', o2, '| grafia diferente:', o4)
        if o3:
            print('   ', r['clube'], 'também em', o3)
