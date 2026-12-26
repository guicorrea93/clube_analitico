"""Revisão GEO1 (cópia de revisao/KAZ1): nomes dos clubes do pacote contra os outros pacotes e o banco (D-35: sem acento, caixa e
pontuação) e continuidade com a urs-1. Só leitura. Uso (raiz): python -I revisao/GEO1/identidade.py geo-1"""
import csv, glob, os, re, sqlite3, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1]
PAIS = {'kaz-1': 'KAZ', 'geo-1': 'GEO'}[SLUG]


def norm(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]', '', s.lower())


outros = defaultdict(list)
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    slug = f.split(os.sep)[-3] if os.sep in f else f.split('/')[-3]
    slug = os.path.basename(os.path.dirname(os.path.dirname(f)))
    if slug == SLUG:
        continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        outros[norm(r['clube'])].append((slug, r['clube'], r.get('pais', ''), r.get('cidade', '')))
c = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
banco = defaultdict(list)
for nome, pais, cid in c.execute('select c.nome, p.codigo, c.cidade from clube c left join pais p on p.pais_id=c.pais_id'):
    banco[norm(nome)].append((nome, pais, cid))
meus = list(csv.DictReader(open(f'data/coleta/{SLUG}/pacote/clubes.csv', encoding='utf-8')))
print(f'== {SLUG}: {len(meus)} clubes')
for r in meus:
    k = norm(r['clube'])
    o = outros.get(k, [])
    b = banco.get(k, [])
    if o or b:
        print(f"{r['clube']} ({r['cidade']}, {r['pais']}): pacotes={[(s, n, p, ci) for s, n, p, ci in o]} banco={b}")
print('\n== urs-1: clubes do país', PAIS)
urs = [r for r in csv.DictReader(open('data/coleta/urs-1/pacote/clubes.csv', encoding='utf-8')) if r['pais'] == PAIS]
chaves = {r['clube'] for r in meus}
for r in urs:
    print(f"{r['clube']} ({r['cidade']}): {'MESMA CHAVE' if r['clube'] in chaves else 'só na urs-1'} | {r['nomes_fonte'][:200]}")
