"""Revisão ARM1/AZE1/MDA1 (25/12/2026): nome único (D-35) dos clubes das 3 ligas contra o banco (db/futebol.db, só
leitura) e contra os clubes.csv de todos os pacotes. Compara sem acento, caixa e pontuação. Uso: python -I revisao/ARM1/nome_unico.py"""
import csv, glob, re, sqlite3, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
norm = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s.lower().replace('ı', 'i').replace('ə', 'e')).encode('ascii', 'ignore').decode())
con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
banco = defaultdict(set)
for n, p in con.execute('select c.nome, p.nome from clube c left join pais p using(pais_id)'):
    banco[norm(n)].add(f'{n} [{p}]')
outros = defaultdict(set)
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    slug = f.replace(chr(92), '/').split('/')[-3]
    for r in csv.DictReader(open(f, encoding='utf-8')):
        outros[norm(r['clube'])].add(f"{r['clube']} [{r['pais']}, {slug}]")
for slug in ['arm-1', 'aze-1', 'mda-1']:
    for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/clubes.csv', encoding='utf-8')):
        k = norm(r['clube'])
        b = {x for x in banco.get(k, set())}
        o = {x for x in outros.get(k, set()) if f', {slug}]' not in x}
        if b or o:
            print(f"{slug}\t{r['clube']} [{r['pais']}]\tbanco: {sorted(b)}\toutros pacotes: {sorted(o)}")
