"""Clubes do pacote x outros pacotes (data/coleta/*/pacote/clubes.csv) e x banco: mesmo nome com UF/cidade diferente,
nomes sem UF que já existem em outro estado, e cidade vazia. Uso: python -I revisao/BRDF1/clubes.py <slug>"""
import csv, glob, sys, sqlite3, collections, os
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
meu = list(csv.DictReader(open(f'data/coleta/{slug}/pacote/clubes.csv', encoding='utf-8')))
outros = collections.defaultdict(list)
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    s = os.path.normpath(f).split(os.sep)[2]
    if s == slug:
        continue
    for c in csv.DictReader(open(f, encoding='utf-8')):
        outros[c['clube']].append((s, c.get('regiao', ''), c.get('cidade', ''), c.get('pais', '')))
con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
banco = {r[0]: r[1:] for r in con.execute('select nome, regiao, cidade from clube')}
uf = slug.split('-')[1].upper()
for c in meu:
    o = outros.get(c['clube'], [])
    dif = [x for x in o if (x[1], x[2]) != (c['regiao'], c['cidade'])]
    b = banco.get(c['clube'])
    marca = []
    if dif:
        marca.append('OUTROS PACOTES com UF/cidade diferente: %s' % sorted(set(dif))[:6])
    if b and (b[0], b[1]) != (c['regiao'], c['cidade']):
        marca.append('BANCO: %s/%s' % b)
    if c['regiao'] != uf:
        marca.append('UF %s' % c['regiao'])
    if not c['cidade']:
        marca.append('SEM CIDADE')
    usado = sorted({x[0] for x in o})
    print('%-32s %s/%-22s %s | em: %s' % (c['clube'], c['regiao'], c['cidade'], ' ; '.join(marca), ','.join(usado)[:120]))
