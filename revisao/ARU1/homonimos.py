"""Revisão do grupo de 24/12/2026: clubes de uma liga contra o banco (db/futebol.db, só leitura) e contra os clubes.csv dos
outros pacotes. Mostra: (1) nome igual (chave sem acento/caixa/pontuação, D-35) em outro país ou em outro pacote;
(2) nome igual sem o sufixo "(...)"; (3) mesma 1ª palavra em clube da CONCACAF de outro país; (4) clubes do pacote cujo
país não é o da liga. Uso (raiz): python -I revisao/ARU1/homonimos.py <slug>"""
import csv, glob, os, re, sqlite3, sys, unicodedata

sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1]


def k(s):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower())


def base(s):
    return re.sub(r'\s*\([^)]*\)\s*$', '', s or '')


comp = __import__('json').load(open(f'data/coleta/{SLUG}/pacote/competicao.json', encoding='utf-8'))
PAIS = comp['pais']
meus = list(csv.DictReader(open(f'data/coleta/{SLUG}/pacote/clubes.csv', encoding='utf-8')))
con = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
banco = con.execute('select c.nome, p.codigo, p.confederacao from clube c left join pais p on p.pais_id=c.pais_id').fetchall()
outros = []
for f in glob.glob('data/coleta/*/pacote/clubes.csv'):
    s = os.path.basename(os.path.dirname(os.path.dirname(f)))
    if s == SLUG:
        continue
    for r in csv.DictReader(open(f, encoding='utf-8')):
        outros.append((r['clube'], r.get('pais'), s))
print(f'{SLUG}: {len(meus)} clubes; país da liga {PAIS}')
for c in meus:
    n = c['clube']
    if c['pais'] != PAIS:
        print('PAÍS DIFERENTE DA LIGA:', n, c['pais'], '| nomes_fonte:', c['nomes_fonte'][:120])
    ig_b = [(a, p) for a, p, _ in banco if k(a) == k(n)]
    ig_o = [(a, p, s) for a, p, s in outros if k(a) == k(n)]
    bs_b = [(a, p) for a, p, _ in banco if k(base(a)) == k(base(n)) and k(a) != k(n)]
    bs_o = [(a, p, s) for a, p, s in outros if k(base(a)) == k(base(n)) and k(a) != k(n)]
    if ig_b or ig_o:
        print('NOME IGUAL:', n, f"({c['pais']})", '| banco:', ig_b[:6], '| pacotes:', ig_o[:8])
    if bs_b or bs_o:
        print('IGUAL SEM O SUFIXO:', n, f"({c['pais']})", '| banco:', bs_b[:6], '| pacotes:', bs_o[:8])
for c in meus:
    w = k(base(c['clube']).split()[0]) if base(c['clube']).split() else ''
    if len(w) < 4 or w in ('club', 'sport', 'sporting', 'united', 'real', 'atletico', 'deportivo', 'football', 'young'):
        continue
    par = sorted({(a, p) for a, p, cf in banco if cf == 'CONCACAF' and p != c['pais'] and k(base(a).split()[0] if base(a).split() else '') == w})
    par += sorted({(a, p) for a, p, s in outros if p != c['pais'] and k(base(a).split()[0] if base(a).split() else '') == w and (a, p) not in par})
    if par:
        print('1ª PALAVRA (CONCACAF, outro país):', c['clube'], '->', par[:10])
